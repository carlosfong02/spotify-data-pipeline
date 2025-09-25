# spotify_etl.py (versión mejorada)

import os
import base64
import json
import pandas as pd
import sqlite3
from requests import post, get
from dotenv import load_dotenv

load_dotenv()
client_id = os.getenv("SPOTIPY_CLIENT_ID")
client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
playlist_id = os.getenv("PLAYLIST_ID")

def get_token():
    auth_string = client_id + ":" + client_secret
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = str(base64.b64encode(auth_bytes), "utf-8")

    url = "https://accounts.spotify.com/api/token"
    headers = {"Authorization": "Basic " + auth_base64, "Content-Type": "application/x-www-form-urlencoded"}
    data = {"grant_type": "client_credentials"}
    result = post(url, headers=headers, data=data)
    
    if result.status_code == 200:
        return result.json().get("access_token")
    print("Error al obtener el token:", result.json())
    return None

def get_auth_header(token):
    return {"Authorization": "Bearer " + token}

def get_playlist_tracks(token, playlist_id):
    url = f"https://api.spotify.com/v1/playlists/{playlist_id}"
    headers = get_auth_header(token)
    result = get(url, headers=headers)
    
    if result.status_code == 200:
        return result.json().get("tracks", {}).get("items")
    print("Error al obtener las canciones:", result.json())
    return None

def transform_tracks_to_dataframe(tracks):
    if not tracks:
        return pd.DataFrame() # Devuelve un DataFrame vacío si no hay canciones

    song_list = []
    for track_item in tracks:
        if not track_item or not track_item.get('track'):
            continue # Salta canciones nulas o con formato inesperado
            
        track_info = track_item['track']
        artist_names = ', '.join([artist['name'] for artist in track_info.get('artists', [])])
        
        song_data = {
            'Nombre Canción': track_info.get('name'),
            'Artistas': artist_names,
            'Álbum': track_info.get('album', {}).get('name'),
            'Fecha Lanzamiento': track_info.get('album', {}).get('release_date'),
            'Popularidad': track_info.get('popularity')
        }
        song_list.append(song_data)
        
    return pd.DataFrame(song_list)

def load_df_to_db(df, db_name='spotify_playlist.db', table_name='my_playlist'):
    if df.empty:
        print("El DataFrame está vacío, no se cargaron datos.")
        return False

    try:
        conn = sqlite3.connect(db_name)
        df.to_sql(table_name, conn, if_exists='replace', index=False)
        conn.close()
        print(f"¡Datos cargados con éxito en la tabla '{table_name}' de la base de datos '{db_name}'!")
        return True
    except Exception as e:
        print(f"Ocurrió un error al cargar los datos: {e}")
        return False

# --- Bloque principal de ejecución ---
if __name__ == "__main__":
    print("Iniciando pipeline ETL de Spotify...")
    token = get_token()
    
    if token:
        tracks = get_playlist_tracks(token, playlist_id)
        
        if tracks:
            df_tracks = transform_tracks_to_dataframe(tracks)
            load_df_to_db(df_tracks)
    
    print("Pipeline finalizado.")