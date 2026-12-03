import os
import sys
import tempfile
import time

import webview


def selftest(window):
    time.sleep(5)
    info = {}
    try:
        info["list"] = window.evaluate_js("typeof LIST !== 'undefined' ? LIST.length : -1")
        info["quote"] = window.evaluate_js("document.getElementById('quote').textContent")
        info["gif_w"] = window.evaluate_js("document.getElementById('motionImg').naturalWidth")
        info["swatches"] = window.evaluate_js("document.querySelectorAll('.sw').length")
    except Exception as exc:  # noqa
        info["error"] = repr(exc)
    try:
        with open(os.path.join(tempfile.gettempdir(), "quote_selftest.log"), "w", encoding="utf-8") as fh:
            fh.write(repr(info))
    except Exception:
        pass
    window.destroy()


def base_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def find_html():
    base = base_dir()
    candidates = [
        os.path.join(base, "名言小窗-v1.html"),
        os.path.join(base, "index.html"),
        os.path.join(getattr(sys, "_MEIPASS", base), "名言小窗-v1.html"),
        os.path.join(getattr(sys, "_MEIPASS", base), "index.html"),
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    return None


def main():
    page = find_html()
    if page is None:
        window = webview.create_window(
            "名言小窗",
            html="<html><body style='font-family:sans-serif;padding:40px'>"
                 "<h3>未找到 名言小窗-v1.html</h3>"
                 "<p>请把 名言小窗-v1.html 放在程序同一目录后再启动。</p></body></html>",
            width=560,
            height=260,
            background_color="#F7F4ED",
        )
    else:
        window = webview.create_window(
            "名言小窗",
            page,
            width=780,
            height=620,
            min_size=(520, 460),
            background_color="#F7F4ED",
        )
    if os.environ.get("QUOTE_SELFTEST"):
        webview.start(selftest, window)
    else:
        webview.start()


if __name__ == "__main__":
    main()



