"""Security checks on disposable databases only."""

import runpy
import secrets
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("module", ["api/index.py", "backend/main.py"])
def test_requires_signing_key(module, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("JWT_SECRET", raising=False)
    monkeypatch.setenv("DATABASE_URL", "sqlite:///test.db")
    with pytest.raises(RuntimeError, match="JWT_SECRET"):
        runpy.run_path(str(ROOT / module))


def test_serverless_providers_blocked(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("JWT_SECRET", secrets.token_hex(32))
    monkeypatch.setenv("DATABASE_URL", "sqlite:///test.db")
    app = runpy.run_path(str(ROOT / "api/index.py"))["app"]
    with TestClient(app) as client:
        user = {
            "email": "studio@example.invalid",
            "username": "test",
            "password": secrets.token_hex(),
        }
        token = client.post("/api/auth/signup", json=user).json()["token"]
        headers = {"Authorization": "Bearer " + token}
        for route, body in [
            ("generate", {"model": "test", "inputs": {}}),
            ("scene-builder", {"story": "test"}),
        ]:
            response = client.post("/api/" + route, headers=headers, json=body)
            assert response.status_code == 403
        response = client.options(
            "/api/assets",
            headers={
                "Origin": "https://other.invalid",
                "Access-Control-Request-Method": "GET",
            },
        )
        assert "access-control-allow-origin" not in response.headers


def test_signup_is_one_time_bootstrap(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("JWT_SECRET", secrets.token_hex(32))
    monkeypatch.delenv("STUDIO_JOBS", raising=False)
    monkeypatch.setenv("STUDIO_SIGNUP_MODE", "first_user_only")
    app = runpy.run_path(str(ROOT / "backend/main.py"))["app"]
    with TestClient(app) as client:
        first = client.post(
            "/auth/signup",
            json={"email": "owner@example.invalid", "password": secrets.token_hex(24)},
        )
        assert first.status_code == 200
        assert first.json().get("token")
        second = client.post(
            "/auth/signup",
            json={"email": "another@example.invalid", "password": secrets.token_hex(24)},
        )
        assert second.status_code == 403
