from blog.modelos import Blog
from blog.menu import mostrar_menu
from blog.datos import posts,guardar_posts
from blog.operaciones import (
    listar_posts,
    buscar_por_titulo,
    filtrar_por_tag,
    crear_post,
    agregar_post
) 
from blog.validaciones import validar_post  
print(guardar_posts)
blog = Blog(posts)
nuevo_post = None


nuevo_post = None

if __name__ == "__main__":  
 while True:
    opcion = mostrar_menu()

    if opcion is None:
        continue

    elif opcion == 1:
        listar_posts(posts)

    elif opcion == 2:
        termino = input("Ingrese el título que desea buscar: ")
        resultados = buscar_por_titulo(posts, termino)

        if resultados:
            listar_posts(resultados)
        else:
            print("No se encontraron publicaciones.")

    elif opcion == 3:
        tag = input("Ingrese el tag que desea buscar: ")
        resultados = filtrar_por_tag(posts, tag)

        if resultados:
            listar_posts(resultados)
        else:
            print("No se encontraron publicaciones con ese tag.")

    elif opcion == 4:
        nuevo_post = crear_post(blog)

    elif opcion == 5:
        print("\n===== RESULTADO DE VALIDACIÓN =====")

        for post in posts:
            valido, mensaje = validar_post(post)

            if valido:
                print("Post ID:", post.id, "- POST VÁLIDO")
            else:
                print("Post ID:", post.id, "- POST INVÁLIDO:", mensaje)

    elif opcion == 6:
     if nuevo_post is not None:
        guardar_posts(blog.posts)
        print("Publicación guardada en JSON correctamente")
        nuevo_post = None
     else:
        print("No hay ninguna publicación pendiente para guardar.")

    elif opcion == 7:
     print("Has salido del programa")
     break

    else:
        print("Opción incorrecta. Elegí un número del 1 al 7.")

    
 
            break

        else:
            print("Opción incorrecta. Elegí un número del 1 al 5.")
