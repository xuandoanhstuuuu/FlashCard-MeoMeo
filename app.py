import os
import sys
import webview

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

if __name__ == '__main__':
    html_file = resource_path('index.html')
    window = webview.create_window(
        title='Ôn Thi Tiếng Anh 11 Global Success (Unit 1 - Unit 4)',
        url=f'file:///{html_file.replace(os.sep, "/")}',
        width=1100,
        height=760,
        min_size=(400, 600)
    )
    webview.start()
