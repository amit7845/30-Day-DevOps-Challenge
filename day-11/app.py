from http.server import BaseHTTPRequestHandler, HTTPServer

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Day 11 - Docker Image Optimization!")

server = HTTPServer(("0.0.0.0", 8000), MyHandler)
print("Server running on port 8000")
server.serve_forever()
