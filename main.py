import threading
import time
from kivy.app import App
from kivy.uix.label import Label
from kivy.clock import Clock
from jnius import autoclass
from android.runnable import run_on_ui_thread

WebView = autoclass('android.webkit.WebView')
WebViewClient = autoclass('android.webkit.WebViewClient')
WebChromeClient = autoclass('android.webkit.WebChromeClient')
activity = autoclass('org.kivy.android.PythonActivity').mActivity

class HadithAndroidApp(App):
    def build(self):
        self.port = 8766
        # شاشة تحميل مؤقتة أثناء فك تشفير قاعدة البيانات وتشغيل الخادم
        self.loading_label = Label(
            text="جاري تجهيز موسوعة خدمات الحديث والآثار...\nيرجى الانتظار قليلاً",
            halign="center",
            font_size="20sp"
        )
        threading.Thread(target=self.start_backend, daemon=True).start()
        return self.loading_label

    def start_backend(self):
        from server_main import FastHTTPServer, HadithRequestHandler
        self.server = FastHTTPServer(("127.0.0.1", self.port), HadithRequestHandler)
        Clock.schedule_once(self.create_webview, 0.2)
        self.server.serve_forever()

    @run_on_ui_thread
    def create_webview(self, *args):
        self.webview = WebView(activity)
        settings = self.webview.getSettings()
        settings.setJavaScriptEnabled(True)
        settings.setDomStorageEnabled(True)
        settings.setAllowFileAccess(True)
        settings.setDatabaseEnabled(True)
        settings.setBuiltInZoomControls(True)
        settings.setDisplayZoomControls(False)

        # ضروري لبقاء التصفح داخل التطبيق وتفعيل نوافذ alert و prompt
        self.webview.setWebViewClient(WebViewClient())
        self.webview.setWebChromeClient(WebChromeClient())

        activity.setContentView(self.webview)
        self.webview.loadUrl(f"http://127.0.0.1:{self.port}/?section=home")

    def on_stop(self):
        if hasattr(self, 'server'):
            self.server.shutdown()

if __name__ == '__main__':
    HadithAndroidApp().run()