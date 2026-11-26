import sys
from pathlib import Path

ROOT_GRADLE_PATH = Path("source/app/src-tauri/gen/android/build.gradle.kts")
HOOK_MARKER = "// Force compileSdk 36 across all subprojects"


def main() -> None:
    if not ROOT_GRADLE_PATH.exists():
        print(f"Error: {ROOT_GRADLE_PATH} not found.", file=sys.stderr)
        sys.exit(1)

    content = ROOT_GRADLE_PATH.read_text(encoding="utf-8")
    if HOOK_MARKER in content:
        print("compileSdk 36 override is already present. Skipping.")
        return

    # Override compileSdk to 36 for outdated Tauri plugins (e.g., tauri-plugin-system-components)
    gradle_snippet = f"""
{HOOK_MARKER}
subprojects {{
    afterEvaluate {{
        extensions.findByName("android")?.let {{ ext ->
            val setCompileSdk = ext.javaClass.methods.find {{
                it.name == "setCompileSdkVersion" && it.parameterTypes.contentEquals(arrayOf(Int::class.javaPrimitiveType))
            }}
            setCompileSdk?.invoke(ext, 36)
        }}
    }}
}}
"""
    ROOT_GRADLE_PATH.write_text(content + gradle_snippet, encoding="utf-8")
    print("Injected compileSdk 36 override into root build.gradle.kts")


if __name__ == "__main__":
    main()
