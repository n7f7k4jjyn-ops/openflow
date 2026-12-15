"""Run with pytest. Each test gets a private SQLite directory."""

import importlib.util
import secrets
from pathlib import Path

import pytest
from fastapi.testclient import TestClient


def start():
    spec = importlib.util.spec_from_file_location(
        "studio_test_main", Path(__file__).with_name("main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return TestClient(module.app)


@pytest.fixture
def setup(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).parent))
    monkeypatch.chdir(tmp_path)
    key = secrets.token_hex(32)
    monkeypatch.setenv("STUDIO_JOBS", "1")
    monkeypatch.setenv("JWT_SECRET", secrets.token_hex(32))
    monkeypatch.setenv("STUDIO_QUEUE_TOKEN", key)
    client = start()

    def signup(name):
        token = client.post(
            "/auth/signup", json={"username": f"test-{name}", "password": secrets.token_hex(24)}
        ).json()["token"]
        return {"Authorization": "Bearer " + token}

    return client, signup("one"), signup("two"), {"Authorization": "Bearer " + key}


@pytest.mark.parametrize("edge,expected", [([0, 1], "valid"), ([0, 0], "cycle")])
def test_round_trip(setup, edge, expected):
    client, user, other, worker = setup
    data = {"count": 2, "edges": [edge]}
    response = client.post("/studio/jobs", json=data, headers=user)
    assert response.status_code == 202
    job = response.json()
    assert client.post("/studio/jobs", json=data, headers=user).status_code == 409
    client = start()
    assert client.get("/studio/jobs/latest", headers=other).json() is None
    assert client.get("/studio/jobs/latest", headers=user).json() == job
    task = client.post("/studio/claim", headers=worker).json()
    assert task["canvas"] == data and task["id"] == job["id"]
    assert client.post("/studio/claim", headers=worker).json() is None
    url = "/studio/jobs/" + task["id"] + "/result"
    report = {"lease": task["lease"], "acyclic": expected != "valid"}
    assert client.post(url, json=report, headers=worker).status_code == 422
    report["acyclic"] = not report["acyclic"]
    assert client.post(url, json=report, headers=worker).status_code == 200
    assert client.post(url, json=report, headers=worker).status_code == 409
    assert client.get("/studio/jobs/latest", headers=user).json()["state"] == expected


def test_boundaries(setup):
    client, user, _, _ = setup
    assert client.get("/studio/jobs/latest").status_code == 401
    assert client.post("/studio/claim", headers=user).status_code == 403
    for extra in ({"prompt": "private"}, {"count": 501}, {"edges": [[0, 2]]}):
        data = {"count": 1, "edges": [], **extra}
        assert client.post("/studio/jobs", headers=user, json=data).status_code == 422


def test_expiry(setup, monkeypatch):
    import time

    client, user, _, worker = setup
    client.post("/studio/jobs", json={"count": 1, "edges": []}, headers=user)
    old = client.post("/studio/claim", headers=worker).json()
    future = time.time() + 61
    monkeypatch.setattr(time, "time", lambda: future)
    new = client.post("/studio/claim", headers=worker).json()
    assert old["id"] == new["id"] and old["lease"] != new["lease"]
    url = "/studio/jobs/" + old["id"] + "/result"
    report = {"lease": old["lease"], "acyclic": True}
    assert client.post(url, json=report, headers=worker).status_code == 409


def test_receipt_is_opt_in_and_private(setup):
    client, user, other, worker = setup
    job = client.post(
        "/studio/jobs",
        headers=user,
        json={"count": 1, "edges": [], "saveReceipt": True},
    ).json()
    task = client.post("/studio/claim", headers=worker).json()
    url = "/studio/jobs/" + job["id"] + "/result"
    result = {"lease": task["lease"], "acyclic": True}
    for extra in ({}, {"receipt": "https://invalid.example/"}):
        assert (
            client.post(url, headers=worker, json={**result, **extra}).status_code
            == 422
        )
    result["receipt"] = "test_receipt_id_123"
    assert client.post(url, headers=worker, json=result).status_code == 200
    client = start()
    assert (
        client.get("/studio/jobs/latest", headers=user).json()["receipt"]
        == result["receipt"]
    )
    assert client.get("/studio/jobs/latest", headers=other).json() is None


def test_parallel_requests_cannot_duplicate_job_or_lease(setup):
    from concurrent.futures import ThreadPoolExecutor

    client, user, _, worker = setup

    def submit(_):
        return client.post(
            "/studio/jobs", headers=user, json={"count": 2, "edges": [[0, 1]]}
        ).status_code

    def claim(_):
        return client.post("/studio/claim", headers=worker).json()

    with ThreadPoolExecutor(max_workers=8) as pool:
        codes = list(pool.map(submit, range(16)))
        assert codes.count(202) == 1 and codes.count(409) == 15
        reservations = [r for r in pool.map(claim, range(16)) if r]
        assert len(reservations) == 1
        task = reservations[0]

        def finish(_):
            return client.post(
                "/studio/jobs/" + task["id"] + "/result",
                headers=worker,
                json={"lease": task["lease"], "acyclic": True},
            ).status_code

        completions = list(pool.map(finish, range(16)))
        assert completions.count(200) == 1 and completions.count(409) == 15
    assert client.get("/studio/jobs/latest", headers=user).json()["state"] == "valid"


def test_online_snapshot_restores_pending_job_without_changing_source(
    setup, tmp_path, monkeypatch
):
    """Exercise SQLite's online backup, never copy or replace an open database."""
    import sqlite3

    client, user, other, worker = setup
    job = client.post(
        "/studio/jobs", headers=user, json={"count": 2, "edges": [[0, 1], [1, 0]]}
    ).json()
    restore = tmp_path / "restore"
    restore.mkdir()
    with sqlite3.connect(f"file:{tmp_path}/openflow.db?mode=ro", uri=True) as source:
        with sqlite3.connect(restore / "openflow.db") as snapshot:
            source.backup(snapshot)
            assert snapshot.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    monkeypatch.chdir(restore)
    copy = start()
    assert copy.get("/studio/jobs/latest", headers=user).json() == job
    assert copy.get("/studio/jobs/latest", headers=other).json() is None
    pending = copy.post("/studio/claim", headers=worker).json()
    assert pending["id"] == job["id"]
    report = {"lease": pending["lease"], "acyclic": False}
    state = copy.post(
        "/studio/jobs/" + job["id"] + "/result", headers=worker, json=report
    )
    assert state.json()["state"] == "cycle"
    assert client.get("/studio/jobs/latest", headers=user).json() == job
