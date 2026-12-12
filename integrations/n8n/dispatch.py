"""Process one queued validation from a trusted host. No listener or scheduler."""

import os
import re
from urllib.parse import urlsplit

import httpx


def dispatch(client, api, webhook, worker_key, webhook_key):
    target = urlsplit(webhook)
    if (
        target.scheme != "https"
        or not target.hostname
        or target.username is not None
        or target.query
        or target.fragment
        or not target.path.endswith("/novo-studio-dev-validate-canvas-v1")
    ):
        raise ValueError("Expected private HTTPS validation webhook")
    if api not in ("http://127.0.0.1:8000", "http://localhost:8000"):
        raise ValueError("Use the local Studio API")
    if min(len(worker_key), len(webhook_key)) < 32 or worker_key == webhook_key:
        raise ValueError("Separate worker and webhook credentials required")
    auth = {"Authorization": "Bearer " + worker_key}
    job = client.post(api + "/studio/claim", headers=auth).raise_for_status().json()
    if job is None:
        return "idle"
    if job["task"] != "validate_canvas_v1" or not re.fullmatch(
        "[0-9a-f]{32}", job["id"]
    ):
        raise ValueError("Invalid job")
    canvas = job["canvas"]
    payload = {
        "id": job["id"],
        "task": job["task"],
        "canvas": {"count": canvas["count"], "edges": canvas["edges"]},
    }
    result = (
        client.post(
            webhook, json=payload, headers={"Authorization": "Bearer " + webhook_key}
        )
        .raise_for_status()
        .json()
    )
    if (
        not isinstance(result, dict)
        or result.get("id") != job["id"]
        or type(result.get("acyclic")) is not bool
    ):
        raise ValueError("Unmatched validation result")
    return (
        client.post(
            api + "/studio/jobs/" + job["id"] + "/result",
            headers=auth,
            json={"lease": job["lease"], "acyclic": result["acyclic"]},
        )
        .raise_for_status()
        .json()["state"]
    )


if __name__ == "__main__":
    with httpx.Client(timeout=10, follow_redirects=False, trust_env=False) as client:
        print(
            dispatch(
                client,
                "http://127.0.0.1:8000",
                os.environ["STUDIO_N8N_URL"],
                os.environ["STUDIO_QUEUE_TOKEN"],
                os.environ["STUDIO_N8N_TOKEN"],
            )
        )
