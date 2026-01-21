import os
import base64
import pandas as pd
import sqlite3
from requests import post, get
from dotenv import load_dotenv


# Carga de llaves de autenticación
load_dotenv()
client_id = os.getenv("SPOTIPY_CLIENT_ID")
client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
playlist_id = os.getenv("PLAYLIST_ID")

# Spotify requiere client_id y client_secret codificados en Base64 (no acepta strings)
    # .encode - Conversión string a bytes
    # Codifica a Base64 y vuelve a string para enviarlo al Header
def get_token():
    auth_string = client_id + ":" + client_secret
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = str(base64.b64encode(auth_bytes), "utf-8")

    url = "https://accounts.spotify.com/api/token"
    
    # Headers obligatorios: Autorización y Tipo de contenido
    headers = {
        "Authorization": "Basic " + auth_base64,
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {"grant_type": "client_credentials"}
    
    # POST envía los datos para recibir el token de acceso
    result = post(url, headers=headers, data=data)
    
    # Verifica si la respuesta del servidor fue exitosa (200 significa "Correcto")
    # result.json() convierte la respuesta de texto en un diccionario de Python
    if result.status_code == 200:
        return result.json().get("access_token")
    else:
        print(f"Error Auth ({result.status_code}):", result.json())
        return None

# Header estándar para autorizar peticiones siguientes
    # "Bearer" Es el formato obligatorio de Spotify
def get_auth_header(token):
    return {"Authorization": "Bearer " + token}


#Extracción: Obtiene las canciones de la playlist.
def get_playlist_tracks(token, playlist_id):

    url = f"https://api.spotify.com/v1/playlists/{playlist_id}"
    
    headers = get_auth_header(token)
    # GET solicita lectura de la playlist
    result = get(url, headers=headers)
    
    if result.status_code == 200:
        # JSON: Playlist -> Tracks -> Items
        return result.json().get("tracks", {}).get("items")
    else:
        print(f"Error Request ({result.status_code}):", result.json())
        return None


# Transformación: Limpieza y estructuración de datos
def transform_tracks_to_dataframe(tracks):
    if not tracks:
        return pd.DataFrame()
    
    song_list = []
    for item in tracks:
        # Validación de integridad de datos
        if not item or not item.get('track'):
            continue 
        
        track = item['track']
        
        # Se extraen todos los artistas en una sola cadena de texto
        artist_names = ', '.join([artist['name'] for artist in track.get('artists', [])])
        
        # Construción del diccionario
        # .get() para evitar errores (KeyError) si algún campo viene vacío desde la API
        song_data = {
            'nombre_cancion': track.get('name'),
            'artistas': artist_names,
            # Si 'album' no existe, devuelve un diccionario vacío {} para que el segundo parámetro no falle
            'album': track.get('album', {}).get('name'),
            'fecha_lanzamiento': track.get('album', {}).get('release_date'),
            'popularidad': track.get('popularity'),
            'duracion_ms': track.get('duration_ms')
        }
        song_list.append(song_data)
        
    return pd.DataFrame(song_list)


# Carga (Load): Guarda el DataFrame en SQLite
def load_df_to_db(df, db_name='spotify_analytics.db'):

    if df.empty:
        print("No hay datos para cargar.")
        return

    try:
        conn = sqlite3.connect(db_name)
        # Borra la tabla vieja y crea una nueva en cada ejecución
        df.to_sql('fact_playlist', conn, if_exists='replace', index=False)
        conn.close()
        print(f" {len(df)} canciones cargadas en '{db_name}'")
    except Exception as e:
        print(f" Error en base de datos: {e}")


# Ejecución del Pipeline
if __name__ == "__main__":
    
    # 1. Autenticación
    token = get_token()
    
    # 2. Extracción
    if token:
        tracks_raw = get_playlist_tracks(token, playlist_id)
        
        # 3. Transformación
        if tracks_raw:
            df_cleaned = transform_tracks_to_dataframe(tracks_raw)
            
            # 4. Carga
            load_df_to_db(df_cleaned)