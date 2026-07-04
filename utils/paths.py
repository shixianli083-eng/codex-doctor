import os
from pathlib import Path


def codex_home_path():
    override = os.environ.get("CODEX_DOCTOR_HOME")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".codex"


def codex_config_path():
    return codex_home_path() / "config.toml"


def backup_root_path():
    return codex_home_path() / "backups"
