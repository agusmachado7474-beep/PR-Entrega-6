from .validaciones import validar_post as validar_post_funcion
class Autor:
    def __init__(self, nombre, bio, especialidad="", redes_sociales=None):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales if redes_sociales is not None else []

    def a_diccionario(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

    @classmethod
    def desde_diccionario(cls, datos):
        return cls(
            nombre=datos["nombre"],
            bio=datos["bio"],
            especialidad=datos.get("especialidad", ""),
            redes_sociales=datos.get("redes_sociales", [])
        )


class Post:
    def __init__(self, id, titulo, contenido, autor, tags, estado):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def a_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "tags": self.tags,
            "estado": self.estado
        }

    @classmethod
    def desde_diccionario(cls, datos):
        autor = Autor.desde_diccionario(datos["autor"])

        return cls(
            id=datos["id"],
            titulo=datos["titulo"],
            contenido=datos["contenido"],
            autor=autor,
            tags=datos["tags"],
            estado=datos["estado"]
        )




class Blog:
    def __init__(self, posts=None):
        self.posts = posts if posts is not None else []

    def listar_posts(self):
        for post in self.posts:
            print(f"Título: {post.titulo}")
            print(f"Autor: {post.autor.nombre}")
            print(f"Estado: {post.estado}")
            print("-" * 30)

    def validar_post(self, post):
        if not isinstance(post, Post):
            return False, "El post debe ser un objeto Post"

        return validar_post_funcion(post)

    def crear_post(self, post):
        if any(p.id == post.id for p in self.posts):
            print("Error: el ID ya existe.")
            return False

        valido, mensaje = self.validar_post(post)

        if not valido:
            print("Error de validación:", mensaje)
            return False

        self.posts.append(post)
        return True

    def obtener_posts(self):
        return self.posts

    def a_diccionario(self):
        return [post.a_diccionario() for post in self.posts]

