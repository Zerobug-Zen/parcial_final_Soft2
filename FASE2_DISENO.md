# FASE 2 – Diseño (15 Puntos)

## Modelo de Datos

```
Producto
─────────────────────────────────────────────────
id            : Integer (Clave primaria, autoincremental)
codigo        : String(20)   – Único, obligatorio
nombre        : String(100)  – Obligatorio
categoria     : String(50)   – Obligatorio
precio        : Decimal(10,2) – Obligatorio
descripcion   : Text         – Opcional
fecha_creacion: DateTime     – Automático al crear
─────────────────────────────────────────────────
```

## Arquitectura del Sistema

```
┌──────────────┐       ┌──────────────┐       ┌──────────────┐       ┌──────────────┐
│   Usuario    │ ───>  │ Django Views │ ───>  │    Models    │ ───>  │   SQLite     │
│  (Browser)   │       │  (Admin)     │       │  (Producto)  │       │  (Database)  │
└──────────────┘       └──────────────┘       └──────────────┘       └──────────────┘
       │                      │
       │                      ▼
       │           ┌──────────────────┐
       └────────── │  Jazzmin (UI)   │
                   └──────────────────┘
```

### Descripción de la Arquitectura

1. **Usuario/Browser**: El usuario accede al sistema mediante un navegador web.
2. **Django Views**: El panel de administración de Django (potenciado por Jazzmin) maneja las peticiones HTTP y la lógica de presentación.
3. **Models**: El modelo `Producto` define la estructura de datos y la lógica de negocio.
4. **SQLite**: Base de datos relacional ligera que almacena la información de los productos.

### Flujo de Datos

1. El administrador envía una solicitud HTTP desde el navegador.
2. Django procesa la solicitud mediante las vistas del admin.
3. Las vistas interactúan con el modelo `Producto` para realizar operaciones CRUD.
4. El modelo traduce las operaciones a consultas SQL sobre la base de datos SQLite.
5. La respuesta se renderiza en la interfaz Jazzmin y se envía al navegador.
