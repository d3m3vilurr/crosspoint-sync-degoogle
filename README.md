# crosspoint-sync-android

Automated nightly Android APK builds for [crosspoint-reader/crosspoint-sync](https://github.com/crosspoint-reader/crosspoint-sync) without Google Play dependencies.

## Overview

The official Android build of `crosspoint-sync` includes Google Play dependencies and uses the `com.crosspointreader.sync` package identifier. This repository automates daily builds from the upstream source with custom patches applied so it can be installed on de-Googled Android devices (or alongside the official app).

### Key Modifications
- **Package Identifier**: Changed to `com.crosspointreader.sync.degoogle`
- **Build Compatibility**: Patches subproject `compileSdk` versions to match the target Android SDK during CI builds
- **Consistent Signing**: Signed with a persistent CI keystore so nightly releases can be installed as seamless in-place updates

## Schedule & Releases

- **Build Frequency**: Automatically rebuilt once a day at **00:00 UTC** via GitHub Actions.
- **Download**: The latest signed APK is published and overwritten under the [`nightly` release tag](../../releases/tag/nightly).

## Repository Structure

- `.github/workflows/nightly-android.yml`: Daily CI workflow for cloning upstream, patching, building, and signing the APK.
- `scripts/override_app_id.py`: Replaces the Tauri bundle identifier prior to `tauri android init`.
- `scripts/fix_subproject_compile_sdk.py`: Aligns subproject `compileSdk` versions after Android project generation.
