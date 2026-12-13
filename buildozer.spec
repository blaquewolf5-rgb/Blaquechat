[app]
# (str) Title of your application
title = Blaque Chat

# (str) Package name
package.name = blaquechat

# (str) Package domain (needed for android/ios packaging)
package.domain = org.blaque

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (list) Application requirements
requirements = python3,kivy,requests,urllib3,chardet,idna,certifi,pyjnius,android

# (str) Application versioning (method 1)
version = 1.0

# (list) Permissions
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, ACCESS_NETWORK_STATE

# (str) Android entry point, default is ok for Kivy-based app
android.entrypoint = org.kivy.android.PythonActivity

# (str) Android app theme, default is ok for Kivy-based app
android.apptheme = "@android:style/Theme.NoTitleBar"