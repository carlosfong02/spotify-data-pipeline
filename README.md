# 🎵 Spotify Data Pipeline (ETL & Analysis)

Un pipeline de datos automatizado que extrae información de una playlist de Spotify, la transforma y la carga en una base de datos para su análisis mediante SQL.

Este proyecto demuestra el flujo completo de Ingeniería de Datos: **Autenticación (OAuth 2.0), Extracción (API REST), Modelado de Datos y Análisis Exploratorio.**

## 🚀 Arquitectura del Proyecto

El flujo de datos sigue un proceso ETL clásico:

1.  **Extract (Extracción):** Conexión a la **Spotify Web API** utilizando `requests` y autenticación segura (Client Credentials Flow).
2.  **Transform (Transformación):** Limpieza de JSON anidados y estructuración de datos con `pandas`.
3.  **Load (Carga):** Almacenamiento persistente en **SQLite** siguiendo un esquema de tabla de hechos (`fact_playlist`).
4.  **Analysis (Análisis):** Consultas SQL y Pandas dentro de un Jupyter Notebook para obtener insights.

## 🛠️ Tecnologías Utilizadas

* **Python 3.12**
* **Requests:** Manejo de peticiones HTTP (GET/POST) y Headers.
* **Pandas:** Manipulación y transformación de DataFrames.
* **SQLite3:** Base de datos relacional ligera (Serverless).
* **Python-Dotenv:** Gestión de variables de entorno y seguridad.
* **Jupyter Notebook:** Entorno para análisis y documentación.
* **Spotify Web API**

## 📂 Estructura del Repositorio

```text
├── spotify_etl.py        # Script principal del Pipeline (ETL)
├── analisis.ipynb        # Notebook con consultas SQL y análisis
├── requirements.txt      # Dependencias del proyecto
└── README.md             # Documentación
```

## ⚙️ Configuración e Instalación
Para ejecutar este proyecto localmente, sigue estos pasos:

1.  **Clona el repositorio:**
    ```
    git clone [https://github.com/carlosfong02/spotify-data-pipeline.git](https://github.com/carlosfong02/spotify-data-pipeline.git)
    cd spotify-data-pipeline
    ```

2.  **Instala las dependencias:**
    Asegúrate de tener Python 3 instalado. Luego, ejecuta:
    ```
    pip install -r requirements.txt
    ```

3. **Configuración de Credenciales:**
    * Necesitas credenciales de desarrollador de Spotify.
    * Ve a Spotify for Developers: https://developer.spotify.com/
    * Crea una app y obtén tu Client ID y Client Secret.
    * Crea un archivo llamado `.env` en la raíz del proyecto y agrega tus datos:
    ```
    SPOTIPY_CLIENT_ID="TU_CLIENT_ID"
    SPOTIPY_CLIENT_SECRET="TU_CLIENT_SECRET"
    PLAYLIST_ID="EL_ID_DE_TU_PLAYLIST"
    ```
    *(Nota: El PLAYLIST_ID lo obtienes de la URL de cualquier playlist en Spotify).*

## 👌 Uso
1.  **Ejecuta el pipeline ETL** para extraer, transformar y cargar los datos en la base de datos:
    ```
    python spotify_etl.py
    ```
    *Output esperado: 50 canciones cargadas en 'spotify_analytics.db'*

2.  **Ejecuta el script de análisis** para ver los insights generados a partir de los datos:
    ```
    python analysis.py
    ```