"""Local preview server that never lets the browser cache pages.
Run: python3 serve.py   then open http://localhost:8080/
"""
import http.server, functools, os, sys
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
class NoCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Expires", "0")
        super().end_headers()
handler = functools.partial(NoCache, directory=os.path.dirname(os.path.abspath(__file__)))
print(f"Serving on http://localhost:{PORT}/ (no cache)")
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler).serve_forever()
