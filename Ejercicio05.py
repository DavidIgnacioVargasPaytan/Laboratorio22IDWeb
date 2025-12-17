from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class MiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>Bienvenido al servidor estatico</h1>")
        elif self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            data = {"msg": "Hola"}
            self.wfile.write(json.dumps(data).encode()) 

server = HTTPServer(("localhost", 8000), MiHandler)
print("Servidor en http://localhost:8000")
server.serve_forever()