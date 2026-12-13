from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]

DEFAULT_ALLOWLIST_PATH = REPO_ROOT / "config" / "allowed_hosts.yaml"
