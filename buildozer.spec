[app]
title = تذليل الصعاب
package.name = tadhlilalsiab
package.domain = org.hadith
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,db,enc,part1,part2,part3,part4,part5,js,html,css
version = 1.0
requirements = python3,kivy==2.3.0,pyjnius,android
orientation = portrait
fullscreen = 0

# صلاحيات الأندرويد (الإنترنت مطلوب فقط للاتصال بالخادم المحلي 127.0.0.1 داخل الهاتف)
android.permissions = INTERNET,ACCESS_NETWORK_STATE,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# السماح للـ WebView بفتح الرابط المحلي http://127.0.0.1 في أندرويد 9 وما فوق
android.manifest.application_attributes = android:usesCleartextTraffic="true"

# دعم الهواتف الحديثة (64 بت) والقديمة (32 بت)
android.archs = arm64-v8a, armeabi-v7a
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools = 34.0.0
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
