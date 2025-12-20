from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class SumaHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data)
        
        resultado = data.get("a", 0) + data.get("b", 0)
        respuesta = json.dumps({"suma": resultado})
        
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(respuesta.encode('utf-8'))

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SumaHandler)
    print("Servidor corriendo en http://localhost:8000")
    server.serve_forever()