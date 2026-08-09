<h1 align="center">BuildSizeTracker</h1>

<p align="center">Records APK/AAB size per app over time and shows the trend, so size regressions are visible across releases</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Records APK/AAB size per app over time and shows the trend, so size regressions are visible across releases. Stdlib only. History: ~/Documents/BuildSizes/history.json

## Usage

```bash
python3 build_size_tracker.py record app-release.aab --app MyApp [--version 1.4.0]
python3 build_size_tracker.py trend --app MyApp
python3 build_size_tracker.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## About

**BuildSizeTracker** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
