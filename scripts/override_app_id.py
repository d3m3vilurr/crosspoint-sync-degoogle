import json
import os
import sys
from pathlib import Path

# Target app identifier to inject before `tauri android init`
NEW_APP_ID = os.environ.get("CUSTOM_APP_ID", "com.crosspointreader.sync.degoogle")
TAURI_CONF_PATH = Path("source/app/src-tauri/tauri.conf.json")


def main() -> None:
    if not TAURI_CONF_PATH.exists():
        print(f"Error: {TAURI_CONF_PATH} not found.", file=sys.stderr)
        sys.exit(1)

    with TAURI_CONF_PATH.open("r", encoding="utf-8") as f:
        config = json.load(f)

    if "identifier" not in config:
        print("Error: Could not find 'identifier' field in tauri.conf.json", file=sys.stderr)
        sys.exit(1)

    old_id = config["identifier"]
    config["identifier"] = NEW_APP_ID
    print(f"Updated identifier: {old_id} -> {NEW_APP_ID}")

    with TAURI_CONF_PATH.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
