import json
import os
import shutil
import sys
from pathlib import Path

OLD_APP_ID = "com.crosspointreader.sync"
NEW_APP_ID = os.environ.get("CUSTOM_APP_ID", "com.crosspointreader.sync.degoogle")

APP_DIR = Path("source/app")
TAURI_CONF_PATH = APP_DIR / "src-tauri/tauri.conf.json"
ANDROID_DIR = APP_DIR / "src-tauri/gen/android"


def patch_tauri_config() -> None:
    if not TAURI_CONF_PATH.exists():
        print(f"Error: {TAURI_CONF_PATH} not found.", file=sys.stderr)
        sys.exit(1)

    with TAURI_CONF_PATH.open("r", encoding="utf-8") as f:
        config = json.load(f)

    config["identifier"] = NEW_APP_ID
    with TAURI_CONF_PATH.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"Updated tauri.conf.json identifier: {OLD_APP_ID} -> {NEW_APP_ID}")


def patch_android_project() -> None:
    if not ANDROID_DIR.exists():
        print(f"Error: {ANDROID_DIR} not found.", file=sys.stderr)
        sys.exit(1)

    # 1. Replace package ID in Gradle, Manifest, Kotlin/Java, XML, and properties files
    target_exts = {".kts", ".gradle", ".xml", ".kt", ".java", ".properties", ".pro"}
    for file_path in ANDROID_DIR.rglob("*"):
        if file_path.is_file() and file_path.suffix in target_exts:
            text = file_path.read_text(encoding="utf-8")
            if OLD_APP_ID in text:
                file_path.write_text(text.replace(OLD_APP_ID, NEW_APP_ID), encoding="utf-8")

    # 2. Move Java/Kotlin source files from old package directory to new package directory
    java_roots = [
        ANDROID_DIR / "app/src/main/java",
        ANDROID_DIR / "buildSrc/src/main/java",
    ]
    for java_root in java_roots:
        old_pkg_dir = java_root / Path(*OLD_APP_ID.split("."))
        new_pkg_dir = java_root / Path(*NEW_APP_ID.split("."))

        if old_pkg_dir.exists() and old_pkg_dir != new_pkg_dir:
            new_pkg_dir.mkdir(parents=True, exist_ok=True)
            for item in list(old_pkg_dir.iterdir()):
                # Avoid moving the newly created child package directory into itself
                if item.resolve() == new_pkg_dir.resolve() or new_pkg_dir.resolve().is_relative_to(item.resolve()):
                    continue
                shutil.move(str(item), str(new_pkg_dir / item.name))
            print(f"Moved source files: {old_pkg_dir} -> {new_pkg_dir}")


def main() -> None:
    patch_tauri_config()
    patch_android_project()


if __name__ == "__main__":
    main()
