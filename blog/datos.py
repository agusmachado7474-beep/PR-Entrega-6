from .modelos import Post
import json
from pathlib import Path

RUTA_ARCHIVO = Path(__file__).parent / "json" / "posts.json"


def cargar_posts():
    if not RUTA_ARCHIVO.exists():
        return []

    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return [Post.desde_diccionario(post) for post in datos]

def cargar_posts():
    ...

def guardar_posts(posts):
    RUTA_ARCHIVO.parent.mkdir(parents=True, exist_ok=True)

    datos = [post.a_diccionario() for post in posts]

    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


posts = cargar_posts(), "Finanzas"
}
