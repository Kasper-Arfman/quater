# Android packaging. All options: https://buildozer.readthedocs.io/en/latest/specifications.html

[app]
title = Quater
package.name = quater
package.domain = io.github.kasperarfman
version.regex = __version__ = ['"](.*)['"]
version.filename = %(source.dir)s/quater/__init__.py

source.dir = .
source.include_exts = py,png,kv
source.exclude_dirs = android,bin,docs,tests,tools,.venv,.github

requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0

icon.filename = %(source.dir)s/assets/icon.png
icon.adaptive_foreground.filename = %(source.dir)s/assets/icon_foreground.png
icon.adaptive_background.filename = %(source.dir)s/assets/icon_background.png
presplash.filename = %(source.dir)s/assets/presplash.png
android.presplash_color = #10233A

# Google Play requires new apps and updates to target Android 16 (API 36).
android.api = 36
android.minapi = 24
# NDK r28 and later produce libraries that support 16 KB memory pages, as Google Play requires.
android.ndk = 28c
android.ndk_api = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
# CI turns this on, because it installs fixed versions of the SDK packages itself.
android.skip_update = False
android.allow_backup = True
android.release_artifact = aab
android.extra_manifest_application_arguments = %(source.dir)s/android/application_attributes.txt

# Pinned for reproducible builds; the first release that recommends NDK r28.
p4a.branch = v2026.05.09

[buildozer]
log_level = 2
warn_on_root = 1
