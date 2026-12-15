from pathlib import Path
import pytest

from private_preview import command, validate_env

JWT = "a" * 64
QUEUE = "b" * 96
ENV = f"JWT_SECRET={JWT}\nSTUDIO_QUEUE_TOKEN={QUEUE}\n"


def test_accepts_independent_preview_secrets_and_matching_bridge():
    assert validate_env(ENV, f"STUDIO_JOBS=1\nSTUDIO_QUEUE_TOKEN={QUEUE}\n")["STUDIO_QUEUE_TOKEN"] == QUEUE


def test_rejects_missing_preview_secret():
    with pytest.raises(ValueError):
        validate_env(f"JWT_SECRET={JWT}\n")


def test_rejects_reused_preview_secrets():
    with pytest.raises(ValueError):
        validate_env(f"JWT_SECRET={JWT}\nSTUDIO_QUEUE_TOKEN={JWT}\n")


def test_rejects_mismatched_bridge_token():
    with pytest.raises(ValueError, match="must match"):
        validate_env(ENV, f"STUDIO_QUEUE_TOKEN={'c' * 96}\n")


def test_rejects_duplicate_bridge_token():
    with pytest.raises(ValueError, match="Duplicate"):
        validate_env(ENV, f"STUDIO_QUEUE_TOKEN={QUEUE}\nSTUDIO_QUEUE_TOKEN={QUEUE}\n")


def test_preview_command_keeps_loopback_sandbox_and_resource_limits():
    root = Path("/opt/cfs-hml-31/releases/" + "d" * 40)
    args = command(root, Path("/etc/cfs-hml-31.env"), "d" * 40)
    joined = " ".join(args)
    for expected in ["DynamicUser=yes", "MemoryMax=420M", "CPUQuota=45%", "RuntimeMaxSec=7200", "IPAddressDeny=any", "IPAddressAllow=localhost", "STUDIO_JOBS=1"]:
        assert expected in joined
