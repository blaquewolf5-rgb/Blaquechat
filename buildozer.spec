[app]
title = Blaque Chat
package.name = blaquechat
package.domain = org.blaque
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0

requirements = python3,kivy==2.3.1,requests,urllib3,chardet,idna,certifi,pyjnius,android

orientation = portrait
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.accept_sdk_license = True
android.archs = arm64-v8a
android.entrypoint = org.kivy.android.PythonActivity
android.apptheme = "@android:style/Theme.NoTitleBar"

p4a.python_cython_version = 0.29.36
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 0
