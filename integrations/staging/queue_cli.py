"""Private staging only. Tokens and leases stay on the VPS, outside n8n logs."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import secrets
import sys
import time
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:18031/api"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def request(path, data=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(
        BASE + path,
        headers=headers,
        data=None if data is None else json.dumps(data).encode(),
    )
    with opener.open(req, timeout=6) as res:
        return json.load(res)


def run(action, directory, key, answer):
    token_file = directory / "synthetic.session"
    pending = directory / "reservation.json"
    if action in ("seed", "status"):
        if not token_file.exists() and action == "seed":
            user = request(
                "/auth/signup",
                {
                    "email": secrets.token_hex(12) + "@example.invalid",
                    "password": secrets.token_hex(28),
                },
            )
            token_file.write_text(user["token"])
        if action == "seed":
            return request(
                "/studio/jobs",
                {"count": 3, "edges": [[0, 1], [1, 2]]},
                token_file.read_text(),
            )
        return request("/studio/jobs/latest", token=token_file.read_text())
    if action == "claim":
        if pending.exists() and time.time() - pending.stat().st_mtime < 60:
            return {"idle": True}
        task = request("/studio/claim", {}, key)
        if not task:
            return {"idle": True}
        pending.write_text(json.dumps({"id": task["id"], "lease": task["lease"]}))
        return {k: task[k] for k in ("id", "task", "canvas")}
    if not re.fullmatch("[a-f0-9]{32}:[01](?::[A-Za-z0-9_-]{10,128})?", answer):
        raise ValueError("Malformed response")
    job, result, *receipt = answer.split(":")
    prev = json.loads(pending.read_text())
    if prev["id"] != job:
        raise ValueError("Job mismatch")
    report = {"acyclic": result == "1", "lease": prev["lease"]}
    if receipt:
        report["receipt"] = receipt[0]
    state = request("/studio/jobs/" + job + "/result", report, key)
    pending.unlink()
    return state


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["seed", "status", "claim", "finish"])
    parser.add_argument("answer", nargs="?", default="")
    args = parser.parse_args()
    directory = Path(os.environ["STUDIO_PREVIEW_CONTROL"])
    os.umask(0o077)
    with (directory / "queue.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            print(
                json.dumps(
                    run(
                        args.action,
                        directory,
                        os.environ["STUDIO_QUEUE_TOKEN"],
                        args.answer,
                    )
                )
            )
        except (OSError, ValueError, KeyError) as exc:
            print(
                json.dumps(
                    {"error": type(exc).__name__, "code": getattr(exc, "code", None)}
                )
            )
            sys.exit(1)
