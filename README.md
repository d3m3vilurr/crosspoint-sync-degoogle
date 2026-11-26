# crosspoint-sync-android

Automated nightly Android APK builds for [crosspoint-reader/crosspoint-sync](https://github.com/crosspoint-reader/crosspoint-sync) without Google Play dependencies.

## Overview

The official Android build of `crosspoint-sync` includes Google Play dependencies and uses the `com.crosspointreader.sync` package identifier. This repository automates daily builds from the upstream source with the package identifier overridden to `com.crosspointreader.sync.degoogle` so it can be installed on de-Googled Android devices (or alongside the official app).

## Schedule & Releases

- **Build Frequency**: Automatically checks upstream once a day at **00:00 UTC (09:00 KST)** via GitHub Actions and rebuilds when new commits are detected.
- **Download**: The latest signed APK (`crosspoint-sync-degoogle.apk`) is published and overwritten under the [`nightly` release tag](../../releases/tag/nightly).

## Notes & Disclaimer

- **Upstream Bug Reports**: This repository does not modify the upstream application source code. Please report any application bugs or feature requests directly to the [upstream repository](https://github.com/crosspoint-reader/crosspoint-sync/issues).
- **Device Compatibility**: Although a universal APK is generated, only the **`arm64` (`aarch64`)** build has been tested on an actual device.
