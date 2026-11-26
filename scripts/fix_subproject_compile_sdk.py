import sys
from pathlib import Path

ROOT_GRADLE_PATH = Path("source/app/src-tauri/gen/android/build.gradle.kts")
BUILDSRC_DIR = Path("source/app/src-tauri/gen/android/buildSrc")
HOOK_MARKER = "// Force compileSdk 36 across all subprojects"


def inject_compile_sdk_override() -> None:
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


def inject_project_dir_to_rust_plugin() -> None:
    if not BUILDSRC_DIR.exists():
        print(f"Error: {BUILDSRC_DIR} not found.", file=sys.stderr)
        sys.exit(1)

    # Ensure `projectDir` is passed to BuildTask in RustPlugin.kt
    for plugin_path in BUILDSRC_DIR.rglob("RustPlugin.kt"):
        plugin_text = plugin_path.read_text(encoding="utf-8")
        if "rootDirRel = config.rootDirRel" in plugin_text and "projectDir =" not in plugin_text:
            plugin_text = plugin_text.replace(
                "rootDirRel = config.rootDirRel",
                "rootDirRel = config.rootDirRel\n                        projectDir = project.projectDir.absolutePath",
            )
            plugin_path.write_text(plugin_text, encoding="utf-8")
            print(f"Injected projectDir into {plugin_path}")


def main() -> None:
    inject_compile_sdk_override()
    inject_project_dir_to_rust_plugin()


if __name__ == "__main__":
    main()
