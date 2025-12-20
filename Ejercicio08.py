from wsgiref.simple_server import make_server
import json

libros = [
    {"id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949} 
]
ultimo_id = 1

def app(environ, start_response):
    global ultimo_id
    path = environ["PATH_INFO"]
    metodo = environ["REQUEST_METHOD"]

    if metodo == "GET" and path == "/libros":
        start_response("200 OK", [("Content-Type", "application/json")]) 
        return [json.dumps(libros).encode()]

    elif metodo == "POST" and path == "/libros":
        length = int(environ.get("CONTENT_LENGTH", 0)) 
        body = environ["wsgi.input"].read(length)
        data = json.loads(body) 
        
        ultimo_id += 1 
        nuevo_libro = {
            "id": ultimo_id,
            "titulo": data["titulo"], 
            "autor": data["autor"], 
            "anio": data["anio"] 
        }
        libros.append(nuevo_libro)
        start_response("201 Created", [("Content-Type", "application/json")])
        return [json.dumps(nuevo_libro).encode()]

    elif metodo == "GET" and path.startswith("/libros/"):
        try:
            libro_id = int(path.split("/")[-1]) 
            libro = next((l for l in libros if l["id"] == libro_id), None)
            if libro:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(libro).encode()]
        except ValueError:
            pass
        
        start_response("404 Not Found", [("Content-Type", "text/plain")]) 
        return [b"Libro no encontrado"]

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]

server = make_server("localhost", 8000, app)
server.serve_forever()