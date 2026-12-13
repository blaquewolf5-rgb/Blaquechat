[app]
title = Blaque Chat
package.name = blaquechat
package.domain = org.blaque
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.3.0,requests,urllib3,chardet,idna,certifi,pyjnius,android
orientation = portrait

# Android config
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
android.entrypoint = org.kivy.android.PythonActivity
android.apptheme = "@android:style/Theme.NoTitleBar"

# Build config
p4a.branch = master
p4a.local_recipes = 
buildozer.spec.version = 1.0

[buildozer]
log_level = 2
warn_on_root = 1
