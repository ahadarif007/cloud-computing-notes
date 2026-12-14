import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        name = os.environ.get('USER_NAME', 'World')
        message = f"Hello, {name}!"

        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(message.encode())

httpd = HTTPServer(('0.0.0.0', 8000), SimpleHandler)
httpd.serve_forever()