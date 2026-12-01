from .configuracion import estados_post

def validar_post(post):

    print("ID:", hasattr(post, "id"), type(post.id))
    print("Título:", repr(post.titulo))
    print("Contenido:", repr(post.contenido))
    print("Autor:", hasattr(post.autor, "nombre"))
    print("Tags:", repr(post.tags), type(post.tags))
    print("Estado:", repr(post.estado))

    if not hasattr(post, "id"):
        return False, "Post inválido"

    if not isinstance(post.id, int):
        return False, "ID inválido"

    if not isinstance(post.titulo, str) or not post.titulo.strip():
        return False, "Título vacío"

    if not isinstance(post.contenido, str) or not post.contenido.strip():
        return False, "Contenido vacío"

    if not hasattr(post.autor, "nombre"):
        return False, "Autor inválido"

    if not isinstance(post.tags, list) or not post.tags:
        return False, "Tags inválidos"

    if post.estado not in estados_post:
        return False, "Estado inválido"

    return True, "Post válido"
