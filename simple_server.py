#!/usr/bin/env python3
from http.server import HTTPServer, SimpleHTTPRequestHandler
import sys
import os
import json
from datetime import datetime

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            html = f'''
<!DOCTYPE html>
<html>
<head>
    <title>RITE Copilot - 測試服務器</title>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
        .container {{ background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; }}
        .status {{ background: #e8f5e8; padding: 15px; border-radius: 5px; margin: 20px 0; }}
        .info {{ background: #e8f4fd; padding: 15px; border-radius: 5px; margin: 20px 0; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 RITE Copilot 測試服務器</h1>
        <div class="status">
            <strong>✅ 服務器狀態：</strong> 正常運行中<br>
            <strong>⏰ 時間：</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}<br>
            <strong>🌐 端口：</strong> 8000
        </div>
        <div class="info">
            <h3>📋 服務信息</h3>
            <p>這是一個測試 HTTP 服務器，用於驗證沙盒環境的網絡連接。</p>
            <p><strong>工作目錄：</strong> {os.getcwd()}</p>
            <p><strong>Python 版本：</strong> {sys.version}</p>
        </div>
        <h3>🔗 可用端點</h3>
        <ul>
            <li><a href="/">/ - 主頁</a></li>
            <li><a href="/api/status">/api/status - API 狀態</a></li>
            <li><a href="/api/time">/api/time - 當前時間</a></li>
        </ul>
    </div>
</body>
</html>
            '''
            self.wfile.write(html.encode())
        elif self.path == '/api/status':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {
                "status": "ok",
                "service": "RITE Copilot Test Server",
                "port": 8000,
                "timestamp": datetime.now().isoformat()
            }
            self.wfile.write(json.dumps(response, indent=2).encode())
        elif self.path == '/api/time':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {
                "current_time": datetime.now().isoformat(),
                "timezone": "UTC"
            }
            self.wfile.write(json.dumps(response, indent=2).encode())
        else:
            super().do_GET()
    
    def log_message(self, format, *args):
        sys.stdout.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {format % args}\n")
        sys.stdout.flush()

if __name__ == "__main__":
    server_address = ('0.0.0.0', 8000)
    httpd = HTTPServer(server_address, MyHandler)
    print(f"🚀 服務器啟動成功！")
    print(f"📍 地址: http://0.0.0.0:8000")
    print(f"⏰ 時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📁 工作目錄: {os.getcwd()}")
    print("按 Ctrl+C 停止服務器")
    sys.stdout.flush()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服務器已停止")
        httpd.server_close()
