
import json
from pathlib import Path
from .modelos import Autor, Post, Blog
from .validaciones import validar_post
from .configuracion import etiquetas_blog, estados_post, perfil_autor
from .datos import guardar_posts, posts


RUTA_ARCHIVO = Path(__file__).parent / "json" / "posts.json"


def cargar_posts():
    if not RUTA_ARCHIVO.exists():
        return []

    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return [Post.desde_diccionario(post) for post in datos]


def listar_posts(lista):

    if not lista:
        print("No hay publicaciones disponibles.")
        return

    for post in lista:
        print("-------------------------")
        print("ID:", post.id)
        print("Título:", post.titulo)
        print("Contenido:", post.contenido)
        print("Autor:", post.autor.nombre)
        print("Tags:", post.tags)
        print("Estado:", post.estado)
        print("-------------------------")

def buscar_por_titulo(lista, termino):
    resultados = []

    for post in lista:
        titulo = post.titulo

        if termino.lower() in titulo.lower():
            resultados.append(post)

    return resultados


def filtrar_por_tag(lista, tag):
    resultados = []

    for post in lista:
        for etiqueta in post.tags:
            if etiqueta.lower() == tag.lower():
                resultados.append(post)
                break

    return resultados

def crear_post(blog):

    while True:
        try:
            id_post = int(input("Introduzca el ID del nuevo post: "))

            if id_post <= 0:
                print("Error: el ID debe ser un número positivo.")
                continue

            if any(post.id == id_post for post in blog.posts):
                print(f"Error: el ID {id_post} ya está en uso. Introduzca otro.")
                continue

            break

        except ValueError:
            print("Error: el ID debe ser un número entero. Inténtelo nuevamente.")

    while True:
        titulo = input("Introduzca el título: ").strip()

        if not titulo:
            print("Error: el título no puede estar vacío.")
            continue

        break

    while True:
        contenido = input("Introduzca el contenido: ").strip()

        if not contenido:
            print("Error: el contenido no puede estar vacío.")
            continue

        break

    print("\nDatos del autor:")
    nombre = input("Introduzca el nombre del autor: ").strip()

    while not nombre:
        print("Error: el nombre del autor no puede estar vacío.")
        nombre = input("Introduzca el nombre del autor: ").strip()

    if nombre.lower() == perfil_autor["nombre"].lower():
        autor = Autor.desde_diccionario(perfil_autor)
    else:
        autor = Autor(nombre, "")

    print("\nEtiquetas disponibles:", etiquetas_blog)

    while True:
        tags = input("Introduzca los tags separados por comas: ").split(",")
        tags = [tag.strip() for tag in tags if tag.strip()]

        if not tags:
            print("Error: debe introducir al menos un tag.")
            continue

        break

    print("\nEstados disponibles:")

    for estado_disponible in estados_post:
        print("-", estado_disponible)

    while True:
        estado = input("Introduzca el estado del post: ").strip().lower()

        if estado in estados_post:
            break
        else:
            print("Error: estado incorrecto. Seleccione uno de los estados disponibles.")

    nuevo_post = Post(
        id_post,
        titulo,
        contenido,
        autor,
        tags,
        estado
    )

    if blog.crear_post(nuevo_post):
        print("\nPublicación creada correctamente.")
        return nuevo_post

    else:
        print("\nNo se pudo crear la publicación.")
        return None


def guardar_posts(posts):
    datos = [post.a_diccionario() for post in posts]

    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4) 

def agregar_post(post):
    posts.append(post)
    guardar_posts(posts)
    print("Post guardado correctamente.")
