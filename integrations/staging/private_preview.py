"""Start a single transient preview from an immutable, prebuilt Linux release.

Install an isolated export under /opt/cfs-hml-31/releases/<commit> with web/dist
and .venv ready. Use a root-only environment file outside the release containing
only JWT_SECRET and STUDIO_QUEUE_TOKEN (independent random URL-safe strings).
Keep the same preview token in the local queue bridge. Never use production keys.
Run as root: python3 -I integrations/staging/private_preview.py /etc/cfs-hml-31.env
Stop early: systemctl stop cfs-hml-31.service
To revert, start the previous export after stopping this one. Per-release state
remains on disk. The original Studio, proxy and n8n schedules stay unchanged.
"""
import argparse
import http.client
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import time

UNIT = "cfs-hml-31.service"
BASE = Path("/opt/cfs-hml-31/releases")


def run(args):
    subprocess.run(args, check=True)


def validate_env(data, bridge_data=None):
    values = {}
    for line in data.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        match = re.fullmatch(r"(JWT_SECRET|STUDIO_QUEUE_TOKEN)=([a-zA-Z0-9_=-]{32,256})", line)
        if not match or match[1] in values:
            raise ValueError("Invalid private preview environment")
        values[match[1]] = match[2]
    if set(values) != {"JWT_SECRET", "STUDIO_QUEUE_TOKEN"} or len(set(values.values())) != 2:
        raise ValueError("Two independent private secrets required")
    if bridge_data is not None:
        bridge_token = None
        for line in bridge_data.splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            if line.startswith("STUDIO_QUEUE_TOKEN="):
                if bridge_token is not None:
                    raise ValueError("Duplicate queue bridge token")
                bridge_token = line.split("=", 1)[1]
        if bridge_token != values["STUDIO_QUEUE_TOKEN"]:
            raise ValueError("Preview and queue bridge tokens must match")
    return values


def command(root, env, revision):
    state = "cfs-hml-31-" + revision
    properties = [
        "DynamicUser=yes", "StateDirectory=" + state, "StateDirectoryMode=0700",
        "WorkingDirectory=/var/lib/" + state, "UMask=0077",
        "EnvironmentFile=" + str(env), "CPUQuota=45%", "MemoryMax=420M",
        "RuntimeMaxSec=7200", "NoNewPrivileges=yes", "PrivateTmp=yes",
        "ProtectSystem=strict", "ProtectHome=yes", "RestrictAddressFamilies=AF_INET",
        "IPAddressDeny=any", "IPAddressAllow=localhost",
    ]
    return [
        "systemd-run", "--collect", "--unit=" + UNIT,
        "--setenv=STUDIO_JOBS=1", "--setenv=STUDIO_PREVIEW_STATE=/var/lib/" + state,
        *("--property=" + prop for prop in properties),
        str(root / ".venv/bin/python"), "-I", "-B", str(root / "integrations/staging/preview.py"),
    ]


def ready():
    deadline = time.monotonic() + 25
    while time.monotonic() < deadline:
        connection = http.client.HTTPConnection("127.0.0.1", 18031, timeout=2)
        try:
            connection.request("GET", "/api/health")
            res = connection.getresponse()
            if res.status != 200 or json.loads(res.read(1024)).get("status") != "ok":
                raise RuntimeError("Preview API health failed")
            connection.request("GET", "/")
            res = connection.getresponse()
            if res.status != 200 or b'id="root"' not in res.read(65536):
                raise RuntimeError("Preview frontend unavailable")
            run(["systemctl", "is-active", "--quiet", UNIT])
            return
        except ConnectionRefusedError:
            time.sleep(0.4)
        finally:
            connection.close()
    raise TimeoutError("Preview startup timed out")


def launch(cmd):
    run(cmd)
    try:
        ready()
    except BaseException:
        run(["systemctl", "stop", UNIT])
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("env", type=Path)
    env = parser.parse_args().env.resolve(strict=True)
    root = Path(__file__).resolve().parents[2]
    if root.parent != BASE or not re.fullmatch("[a-f0-9]{7,40}", root.name):
        raise ValueError("Use an isolated versioned export")
    if os.geteuid() or not Path("/run/systemd/system").is_dir():
        raise RuntimeError("Requires a Linux systemd host and root")
    if (not env.is_file() or env.stat().st_uid or env.stat().st_mode & 0o077
            or env.is_relative_to(root) or not re.fullmatch(r"/etc/[a-zA-Z0-9_./-]+", str(env))):
        raise ValueError("Use a root-only private file in /etc")
    bridge = Path("/opt/cfs-hml-31/control/preview.env").resolve(strict=True)
    if (not bridge.is_file() or bridge.stat().st_uid or bridge.stat().st_mode & 0o077
            or bridge.is_relative_to(root)):
        raise ValueError("Use a root-only private queue bridge file")
    validate_env(env.read_text(), bridge.read_text())
    if not (root / "web/dist/index.html").is_file() or not os.access(root / ".venv/bin/python", os.X_OK):
        raise RuntimeError("Missing build or private virtual environment")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 18031))
    launch(command(root, env, root.name))
    print("Private preview ready on 127.0.0.1:18031 for up to two hours")


if __name__ == "__main__":
    main()
