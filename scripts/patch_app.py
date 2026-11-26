import json
import os
import sys
from pathlib import Path

# Target app identifier to inject before `tauri android init`
NEW_APP_ID = os.environ.get("CUSTOM_APP_ID", "com.d3m3vilurr.sync.custom")
TAURI_CONF_PATH = Path("source/app/src-tauri/tauri.conf.json")


def patch_tauri_config() -> None:
    if not TAURI_CONF_PATH.exists():
        print(f"Error: {TAURI_CONF_PATH} not found.", file=sys.stderr)
        sys.exit(1)

    with TAURI_CONF_PATH.open("r", encoding="utf-8") as f:
        config = json.load(f)

    # Override top-level "identifier" in Tauri v2 config
    if "identifier" in config:
        old_id = config["identifier"]
        config["identifier"] = NEW_APP_ID
        print(f"Updated identifier: {old_id} -> {NEW_APP_ID}")
    else:
        print("Error: Could not find 'identifier' field in tauri.conf.json", file=sys.stderr)
        sys.exit(1)

    with TAURI_CONF_PATH.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
        f.write("\n")


def main() -> None:
    print("Starting pre-build source patches...")
    patch_tauri_config()
    # Add future custom hacks/patches here
    print("All patches applied successfully.")


if __name__ == "__main__":
    main()
