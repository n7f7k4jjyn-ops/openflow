import json
import httpx
import pytest
from dispatch import dispatch

API = "http://127.0.0.1:8000"
HOOK = "https://private.invalid/webhook-test/novo-studio-dev-validate-canvas-v1"


@pytest.mark.parametrize("case", ["idle", "ok", "wrong", "redirect", "bad_type"])
def test_contract(case):
    seen = []
    job = {
        "id": "a" * 32,
        "lease": "b" * 32,
        "task": "validate_canvas_v1",
        "canvas": {"count": 1, "edges": []},
    }

    def handle(req):
        seen.append(req.url.path)
        if req.url.host == "private.invalid":
            assert req.headers["authorization"] == "Bearer " + "w" * 32
            assert json.loads(req.content) == {
                k: v for k, v in job.items() if k != "lease"
            }
            if case == "redirect":
                return httpx.Response(
                    307, headers={"Location": "https://other.invalid"}
                )
            return httpx.Response(
                200,
                json={
                    "id": "other" if case == "wrong" else job["id"],
                    "acyclic": 1 if case == "bad_type" else True,
                },
            )
        assert req.headers["authorization"] == "Bearer " + "q" * 32
        if req.url.path == "/studio/claim":
            return (
                httpx.Response(200, content=b"null")
                if case == "idle"
                else httpx.Response(200, json=job)
            )
        assert req.url.path == "/studio/jobs/" + job["id"] + "/result"
        assert json.loads(req.content) == {"lease": job["lease"], "acyclic": True}
        return httpx.Response(200, json={"state": "valid"})

    with httpx.Client(transport=httpx.MockTransport(handle)) as c:
        if case in ("idle", "ok"):
            assert dispatch(c, API, HOOK, "q" * 32, "w" * 32) == (
                "idle" if case == "idle" else "valid"
            )
            assert len(seen) == (1 if case == "idle" else 3)
        else:
            with pytest.raises((ValueError, httpx.HTTPStatusError)):
                dispatch(c, API, HOOK, "q" * 32, "w" * 32)
            assert len(seen) == 2


def test_watch_recovers():
    from dispatch import consume

    events = ["idle", "fail", "fail", "valid", "idle"]
    waits = []

    def run():
        state = events.pop(0)
        if state == "fail":
            raise httpx.ReadTimeout("timeout")
        return state

    consume(run, lambda: not events, waits.append)
    assert waits == [2, 2, 4, 2]
