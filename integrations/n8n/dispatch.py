"""Process one queued validation from a trusted host. No listener or scheduler."""

import argparse
import time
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

    def send(payload):
        return (
            client.post(
                webhook,
                json=payload,
                headers={"Authorization": "Bearer " + webhook_key},
            )
            .raise_for_status()
            .json()
        )

    return process_one(client, api, worker_key, send)


def process_one(client, api, worker_key, send):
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
    if canvas.get("saveReceipt") is True:
        payload["saveReceipt"] = True
    result = send(payload)
    if (
        not isinstance(result, dict)
        or result.get("id") != job["id"]
        or type(result.get("acyclic")) is not bool
    ):
        raise ValueError("Unmatched validation result")
    report = {"lease": job["lease"], "acyclic": result["acyclic"]}
    if payload.get("saveReceipt"):
        if not re.fullmatch("[A-Za-z0-9_-]{10,128}", str(result.get("receipt", ""))):
            raise ValueError("Missing receipt")
        report["receipt"] = result["receipt"]
    return (
        client.post(
            api + "/studio/jobs/" + job["id"] + "/result",
            headers=auth,
            json=report,
        )
        .raise_for_status()
        .json()["state"]
    )


def consume(run, stop, wait=time.sleep):
    """Bounded backoff, no local job copies. Expired leases are reclaimed by the API."""
    delay = 2
    while not stop():
        try:
            state = run()
        except (httpx.HTTPError, ValueError, KeyError):
            print(
                "Falha no processamento. A reserva expira automaticamente.", flush=True
            )
            wait(delay)
            delay = min(30, delay * 2)
        else:
            delay = 2
            if state == "idle":
                wait(delay)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--watch", action="store_true")
    args = parser.parse_args()
    with httpx.Client(timeout=10, follow_redirects=False, trust_env=False) as client:

        def run():
            return dispatch(
                client,
                "http://127.0.0.1:8000",
                os.environ["STUDIO_N8N_URL"],
                os.environ["STUDIO_QUEUE_TOKEN"],
                os.environ["STUDIO_N8N_TOKEN"],
            )

        if args.watch:
            consume(run, lambda: False)
        else:
            print(run())
