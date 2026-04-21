from http.server import *

class H(SimpleHTTPHandler):
    def to_get(s):
        s.send_response(200)
        s.end_response()
        s.wfile.write(b"<h1>Hello for ci cd</h1>")

HTTPServer(("",8050),H).serve_forever()