# FASE 5 – Evidencias y Conclusiones (10 Puntos)

## Estructura del Proyecto

```
inventario_project/
├── inventario/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── migrations/
│   └── apps.py
├── inventario_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

## Modelo Creado

El modelo `Producto` se encuentra en `inventario/models.py` con los siguientes campos:
- `codigo`: CharField (único)
- `nombre`: CharField
- `categoria`: CharField
- `precio`: DecimalField
- `descripcion`: TextField (opcional)
- `fecha_creacion`: DateTimeField (automático)

## Panel Jazzmin

El panel de administración utiliza Jazzmin con tema oscuro (Darkly), mostrando:
- Interfaz moderna y profesional
- Barra de búsqueda por nombre y código
- Filtro por categoría
- Listado paginado de productos
- Iconos personalizados

## Productos Registrados

Se registraron 5 productos tecnológicos de ejemplo para validar el funcionamiento del sistema.

---

## Preguntas

### ¿Qué ventajas ofrece Django para el desarrollo rápido?

Django ofrece múltiples ventajas que aceleran significativamente el desarrollo de aplicaciones web. En primer lugar, incluye un panel de administración completamente funcional que se genera automáticamente a partir de los modelos definidos, eliminando la necesidad de construir interfaces CRUD desde cero. En segundo lugar, su sistema ORM (Object-Relational Mapping) permite interactuar con la base de datos mediante código Python sin escribir SQL manualmente, lo que reduce errores y acelera el desarrollo. En tercer lugar, Django sigue el principio "baterías incluidas", proporcionando herramientas integradas para autenticación, manejo de sesiones, seguridad CSRF, y more. En cuarto lugar, su sistema de migraciones facilita la evolución del esquema de base de datos de forma controlada y automática. Por último, Django cuenta con una amplia comunidad y documentación extensa que permite resolver problemas rápidamente y seguir las mejores prácticas.

### ¿Qué beneficios aporta GitHub dentro de DevOps?

GitHub aporta beneficios fundamentales dentro de un flujo DevOps, comenzando por el control de versiones distribuido que permite a múltiples desarrolladores colaborar simultáneamente sin conflictos mediante ramas y pull requests. En segundo lugar, GitHub Actions proporciona integración continua (CI) y despliegue continuo (CD) directamente desde el repositorio, automatizando pruebas, linting y despliegues. En tercer lugar, el sistema de issues y proyectos de GitHub facilita la gestión ágil de tareas, bugs y seguimiento del progreso del desarrollo. En cuarto lugar, GitHub permite realizar code reviews mediante pull requests, mejorando la calidad del código antes de integrarlo a la rama principal. Por último, la integración con herramientas externas como Slack, Jira y servicios de cloud hace de GitHub un punto central para todo el ciclo de vida del software, desde la planificación hasta el despliegue y monitoreo.
