[app]
title = NIVAS PUZZLE MASTER 100
package.name = nivaspuzzlemaster
package.domain = com.nivas
source.dir = .
source.include_exts = py,png,jpg,jpeg,ttf,wav,mp3,json
version = 1.0
requirements = python3,pygame
orientation = portrait
fullscreen = 1

android.api = 35
android.minapi = 23
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True
android.sdk_path = /usr/local/lib/android/sdk

[buildozer]
log_level = 2
warn_on_root = 1
