#!/usr/bin/env python3
"""Root-only registrar for a one-time Connect Flow Studio first-access token.

The caller supplies a cryptographically random token on stdin so it never
appears in argv or shell history. Only its SHA-256 hash is stored in SQLite.
"""
from __future__ import annotations

import hashlib
import os
import pwd
import re
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

DB_PATH = Path("/var/lib/private/connect-flow-studio/openflow.db")
ENV_PATH = Path("/etc/connect-flow-studio/backend.env")
TOKEN_PATTERN = re.compile(r"^[A-Za-z0-9_-]{43,128}$")
TOKEN_TTL_SECONDS = 900
JOB_TABLES = ("studio_canvas_jobs", "studio_job_receipts", "studio_jobs")


def read_env_value(path: Path, key: str) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        name, value = stripped.split("=", 1)
        if name.strip() == key:
            return value.strip().strip('"').strip("'")
    return ""


def register_bootstrap_token(
    db: sqlite3.Connection,
    token: str,
    *,
    now: int | None = None,
    ttl_seconds: int = TOKEN_TTL_SECONDS,
) -> int:
    """Validate the untouched first-install state and store only the token hash."""
    if not isinstance(token, str) or not TOKEN_PATTERN.fullmatch(token):
        raise ValueError("Token format rejected")
    if ttl_seconds != TOKEN_TTL_SECONDS:
        raise ValueError("Unexpected token lifetime")

    issued_at = int(time.time()) if now is None else int(now)
    expires_at = issued_at + TOKEN_TTL_SECONDS
    db.execute("BEGIN IMMEDIATE")
    try:
        tables = {
            row[0]
            for row in db.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        required = {"users", "projects", "assets", "studio_bootstrap_tokens"}
        if not required.issubset(tables):
            raise RuntimeError("Required database schema is incomplete")

        token_columns = {
            row[1] for row in db.execute("PRAGMA table_info(studio_bootstrap_tokens)")
        }
        if not {"token_hash", "expires_at", "used_at"}.issubset(token_columns):
            raise RuntimeError("Bootstrap token schema is incompatible")

        users = db.execute("SELECT username FROM users ORDER BY id").fetchall()
        if users != [("cflow",)]:
            raise RuntimeError("Initial account state changed")

        for table in ("projects", "assets", *JOB_TABLES):
            if table in tables:
                count = db.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
                if count:
                    raise RuntimeError("Studio data already exists")

        active_tokens = db.execute(
            "SELECT COUNT(*) FROM studio_bootstrap_tokens "
            "WHERE used_at IS NULL AND expires_at >= ?",
            (issued_at,),
        ).fetchone()[0]
        if active_tokens:
            raise RuntimeError("An active setup link already exists")

        token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
        db.execute(
            "INSERT INTO studio_bootstrap_tokens (token_hash, expires_at, used_at) "
            "VALUES (?, ?, NULL)",
            (token_hash, expires_at),
        )
        db.commit()
        return expires_at
    except Exception:
        db.rollback()
        raise


def main() -> int:
    if os.geteuid() != 0:
        print("ERROR: run this issuer through an administrative SSH session", file=sys.stderr)
        return 1
    if len(sys.argv) != 1:
        print("ERROR: this command accepts its token only on stdin", file=sys.stderr)
        return 1
    try:
        if read_env_value(ENV_PATH, "STUDIO_SIGNUP_MODE") != "first_user_only":
            raise RuntimeError("First-user-only mode is not enabled")
        subprocess.run(
            ["systemctl", "is-active", "--quiet", "connect-flow-studio"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if DB_PATH.is_symlink() or not DB_PATH.is_file():
            raise RuntimeError("The official Studio database is unavailable")
        service_uid = pwd.getpwnam("connect-flow-studio").pw_uid
        db_stat = DB_PATH.stat()
        if db_stat.st_uid != service_uid or db_stat.st_mode & 0o077:
            raise RuntimeError("The official database permissions changed")

        token_line = sys.stdin.readline()
        if not token_line.endswith("\n") or sys.stdin.read(1):
            raise ValueError("Expected exactly one token line on stdin")
        token = token_line[:-1]
        with sqlite3.connect(
            f"file:{DB_PATH}?mode=rw", uri=True, timeout=5, isolation_level=None
        ) as db:
            expires_at = register_bootstrap_token(db, token)

        print("TOKEN_ISSUED=1")
        print("TOKEN_STORAGE=SHA256_ONLY")
        print("TOKEN_TTL_SECONDS=900")
        print(f"EXPIRES_AT={expires_at}")
        return 0
    except subprocess.CalledProcessError:
        print("ERROR: the official Studio service is not active", file=sys.stderr)
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
