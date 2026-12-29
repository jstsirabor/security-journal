from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/good":
            self.send_response(200)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Strict-Transport-Security", "max-age=31536000; includeSubDomains")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'")
            self.end_headers()
            self.wfile.write(b"ok")
        elif self.path == "/missing":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        elif self.path == "/weak":
            self.send_response(200)
            self.send_header("X-Content-Type-Options", "invalid")
            self.send_header("X-Frame-Options", "ALLOW-FROM https://example.com")
            self.send_header("Strict-Transport-Security", "max-age=0; includeSubDomains")
            self.send_header("Content-Security-Policy", "default-src *; script-src 'unsafe-inline' 'unsafe-eval'")
            self.end_headers()
            self.wfile.write(b"ok")
        elif self.path == "/mixed":
            self.send_response(200)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "sameorigin")
            self.send_header("Strict-Transport-Security", "includeSubDomains")
            self.send_header("Content-Security-Policy", "default-src 'self'; img-src *.example.com")
            self.end_headers()
            self.wfile.write(b"ok")

HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()