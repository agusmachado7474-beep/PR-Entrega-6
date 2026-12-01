Blog en Python – Preentrega 6

1. Descripción del proyecto

Este proyecto consiste en el desarrollo de una aplicación de blog utilizando Python. Permite administrar publicaciones, autores, etiquetas y estados de los posts mediante un menú interactivo en consola.

En esta nueva versión se incorporaron mejoras en la estructura del código mediante Programación Orientada a Objetos (POO), modularización y persistencia de información utilizando archivos JSON.

2. Principales cambios realizados

Implementación de Programación Orientada a Objetos mediante clases.

Creación de modelos para representar autores, publicaciones y el blog.

Organización del proyecto en módulos independientes.

Incorporación de validaciones para garantizar la integridad de los datos.

Implementación de persistencia JSON para almacenar y recuperar publicaciones.

Conversión de objetos de Python a diccionarios para facilitar su almacenamiento.

3. Programación Orientada a Objetos

Se implementaron tres clases principales en el módulo modelos.py:

Clase Autor

Representa al autor de una publicación. Contiene atributos como:

Nombre.

Biografía.

Especialidad.

Clase Post

Representa una publicación del blog. Sus atributos incluyen:

ID.

Título.

Contenido.

Autor.

Etiquetas (tags).

Estado de publicación.

Además, incorpora métodos para convertir los objetos en diccionarios mediante a_diccionario() y reconstruirlos mediante desde_diccionario().

Clase Blog

Administra el conjunto de publicaciones del sistema.

Permite centralizar las operaciones relacionadas con los posts, como su búsqueda y administración.

La utilización de estas clases permite representar los elementos del sistema mediante objetos, organizando la información y sus comportamientos de manera estructurada.

4. Persistencia de datos mediante JSON

Se implementó un sistema de persistencia utilizando el módulo json de Python.

La información de las publicaciones se almacena en el archivo posts.json, permitiendo conservar los datos incluso después de cerrar el programa.

El proceso funciona de la siguiente manera:

Carga de información

Al iniciar la aplicación, la función cargar_posts() lee el archivo JSON y recupera las publicaciones almacenadas.

Los datos obtenidos se convierten nuevamente en objetos de las clases correspondientes mediante desde_diccionario().

Guardado de información

Cuando se realizan modificaciones en el blog, la función guardar_posts() convierte los objetos Post en diccionarios mediante a_diccionario().

Posteriormente, utiliza json.dump() para guardar la información en el archivo JSON.

Este mecanismo permite mantener sincronizada la información del programa con el almacenamiento permanente.

5. Organización del proyecto

blog/
│
├── blog/
│   ├── __init__.py
│   ├── datos.py
│   ├── menu.py
│   ├── modelos.py
│   ├── operaciones.py
│   ├── validaciones.py
│   └── json/
│       └── posts.json
│
└── main.py

Módulo

Función

main.py

Coordina la ejecución del programa.

modelos.py

Define las clases Autor, Post y Blog.

datos.py

Gestiona la carga y el guardado de datos JSON.

menu.py

Presenta las opciones al usuario.

operaciones.py

Contiene las operaciones del blog.

validaciones.py

Controla la validez de los datos ingresados.

6. Funcionalidades

Listar publicaciones.

Buscar publicaciones por título.

Filtrar publicaciones por etiquetas.

Crear nuevos posts.

Agregar publicaciones al blog.

Validar los datos de cada publicación.

Guardar y recuperar información mediante JSON.

7. Tecnologías utilizadas

Python 3.

Programación Orientada a Objetos.

Módulo JSON.

Manejo de archivos.

Modularización e importación de módulos.

8. Ejecución del proyecto

Para ejecutar la aplicación desde la carpeta principal del proyecto:

py main.py

9. Objetivos de aprendizaje

El desarrollo de esta versión permitió profundizar los conocimientos sobre:

Creación y utilización de clases y objetos.

Organización del código mediante módulos.

Separación de responsabilidades.

Conversión de objetos a estructuras de datos compatibles con JSON.

Lectura y escritura de archivos.

Persistencia de información.

Validación y administración de datos.

Autor

Agustín Machado

Proyecto desarrollado con fine

