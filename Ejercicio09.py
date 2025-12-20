from wsgiref.simple_server import make_server
import json, os, mimetypes
from urllib.parse import unquote 

STATIC_DIR = "static" 
equipos = [
    {"id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9}, 
    {"id": 2, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4} 
]
ultimo_id = 2

def servir_estatico(path):
    file_path = path.lstrip("/")
    full_path = os.path.join(STATIC_DIR, file_path.replace("static/", ""))
    if not os.path.isfile(full_path):
        return None, None
    tipo, _ = mimetypes.guess_type(full_path) 
    with open(full_path, "rb") as f:
        return f.read(), tipo or "application/octet-stream" 

def app(environ, start_response):
    global ultimo_id
    metodo = environ["REQUEST_METHOD"]
    path = unquote(environ["PATH_INFO"]) 

    if path.startswith("/static/"): 
        contenido, tipo = servir_estatico(path)
        if contenido:
            start_response("200 OK", [("Content-Type", tipo)])
            return [contenido]
    
    if metodo == "GET" and path == "/equipos": 
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode()]

    elif metodo == "POST" and path == "/equipos": 
        length = int(environ.get("CONTENT_LENGTH", 0))
        data = json.loads(environ["wsgi.input"].read(length))
        ultimo_id += 1
        nuevo = {"id": ultimo_id, **data}
        equipos.append(nuevo)
        start_response("201 Created", [("Content-Type", "application/json")])
        return [json.dumps(nuevo).encode()]

    elif metodo == "GET" and path.startswith("/equipos/"): 
        try:
            id_buscado = int(path.split("/")[-1])
            equipo = next((e for e in equipos if e["id"] == id_buscado), None)
            if equipo:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(equipo).encode()]
        except: pass
        start_response("404 Not Found", [("Content-Type", "text/plain")]) 
        return [b"Equipo no encontrado"]

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"No encontrado"]

server = make_server("localhost", 8000, app)
server.serve_forever()