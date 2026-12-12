"""Run on loopback in the test workspace, never against production."""

import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time
import urllib.request

here = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    env = dict(
        os.environ,
        STUDIO_PREVIEW_STATE=tmp,
        STUDIO_PREVIEW_CONTROL=tmp,
        STUDIO_JOBS="1",
        STUDIO_QUEUE_TOKEN=secrets.token_hex(32),
        JWT_SECRET=secrets.token_hex(32),
    )
    server = subprocess.Popen(
        [sys.executable, str(here / "preview.py")], cwd=tmp, env=env
    )

    def call(*args):
        return json.loads(
            subprocess.check_output(
                [sys.executable, str(here / "queue_cli.py"), *args], env=env, cwd=tmp
            )
        )

    try:
        time.sleep(1.4)
        assert server.poll() is None
        assert b'id="root"' in urllib.request.urlopen("http://127.0.0.1:18031/").read()
        job = call("seed")
        task = call("claim")
        assert set(task) == {"id", "task", "canvas"} and job["id"] == task["id"]
        assert call("claim") == {"idle": True}
        assert call("finish", job["id"] + ":1")["state"] == "valid"
        assert call("status") == {"id": job["id"], "state": "valid"}
        assert call("claim") == {"idle": True}
        print("PASS preview")
    finally:
        server.terminate()
        server.wait()
