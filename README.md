


JSONPlaceholder API Testing

Testing automatizado de la API JSONPlaceholder usando pytest y requests.

📦 Instalación

bashpip install requests pytest pytest-check pytest-html

📁 Estructura

proyecto-final/
├── tests/
│   └── test_posts.py          # Tests principales
├── pages/
│   └── posts_api_page.py       # Clase de la API
├── utils/
│   └── logger.py               # Logger para logs
├── conftest.py                 # Fixtures de pytest
├── pytest.ini                  # Configuración de pytest
└── reports/                    # Reportes HTML (se generan)

🚀 Cómo ejecutar

bashpytest

Eso corre todos los tests y genera un reporte en reports/report.html

✅ Tests incluidos


test_get_one_posts: Obtiene un post específico (GET)
test_posts: Obtiene todos los posts (GET)
test_create_post: Crea un nuevo post (POST)
test_edit_post: Edita un post existente (PUT)
test_delete_post: Elimina un post (DELETE)


📊 Reporte

El reporte HTML se genera automáticamente en reports/report.html


¡Listo para testear! 🎯
