import http.server, socketserver, socket

PORT = 8080
Handler = http.server.SimpleHTTPRequestHandler
ip = socket.gethostbyname(socket.gethostname())
print(f"本地服务已启动：\n  电脑访问: http://localhost:{PORT}\n  手机同Wi-Fi访问: http://{ip}:{PORT}")
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
