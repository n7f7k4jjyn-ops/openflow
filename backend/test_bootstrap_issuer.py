"""Standard-library tests for the first-access token registrar."""
import hashlib
import importlib.util
import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "issue_first_access_token", ROOT / "scripts" / "issue_first_access_token.py"
)
ISSUER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ISSUER)


def database(username="cflow", with_project=False):
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript("""
        CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT NOT NULL);
        CREATE TABLE projects (id INTEGER PRIMARY KEY);
        CREATE TABLE assets (id INTEGER PRIMARY KEY);
        CREATE TABLE studio_bootstrap_tokens (
            id INTEGER PRIMARY KEY,
            token_hash TEXT UNIQUE NOT NULL,
            expires_at INTEGER NOT NULL,
            used_at TEXT
        );
        CREATE TABLE studio_canvas_jobs (id TEXT PRIMARY KEY);
        CREATE TABLE studio_job_receipts (job_id TEXT PRIMARY KEY);
    """)
    db.execute("INSERT INTO users (username) VALUES (?)", (username,))
    if with_project:
        db.execute("INSERT INTO projects DEFAULT VALUES")
    return db


class BootstrapIssuerTests(unittest.TestCase):
    def test_hash_only_and_fifteen_minute_expiry(self):
        db = database()
        token = "A" * 43
        expires = ISSUER.register_bootstrap_token(db, token, now=1000)
        row = db.execute(
            "SELECT token_hash, expires_at, used_at FROM studio_bootstrap_tokens"
        ).fetchone()
        self.assertEqual(row, (hashlib.sha256(token.encode()).hexdigest(), 1900, None))
        self.assertNotEqual(row[0], token)
        self.assertEqual(expires, 1900)
        db.close()

    def test_refuses_second_active_token(self):
        db = database()
        ISSUER.register_bootstrap_token(db, "A" * 43, now=1000)
        with self.assertRaisesRegex(RuntimeError, "active setup link"):
            ISSUER.register_bootstrap_token(db, "B" * 43, now=1001)
        db.close()

    def test_refuses_changed_account_or_existing_project(self):
        for db in (database(username="other"), database(with_project=True)):
            with self.assertRaises(RuntimeError):
                ISSUER.register_bootstrap_token(db, "A" * 43, now=1000)
            self.assertEqual(
                db.execute("SELECT COUNT(*) FROM studio_bootstrap_tokens").fetchone()[0],
                0,
            )
            db.close()

    def test_rejects_malformed_token(self):
        db = database()
        with self.assertRaisesRegex(ValueError, "format"):
            ISSUER.register_bootstrap_token(db, "not-a-valid-token", now=1000)
        self.assertEqual(
            db.execute("SELECT COUNT(*) FROM studio_bootstrap_tokens").fetchone()[0],
            0,
        )
        db.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
