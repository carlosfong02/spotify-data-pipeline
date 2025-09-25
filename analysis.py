# analysis.py

import sqlite3
import pandas as pd

# Definimos el nombre de la base de datos
DB_NAME = 'spotify_playlist.db'
TABLE_NAME = 'my_playlist'

def run_query(query):
    """
    Ejecuta una consulta SQL en la base de datos y devuelve los resultados en un DataFrame de pandas.
    """
    try:
        # Nos conectamos a la base de datos
        conn = sqlite3.connect(DB_NAME)
        
        # Usamos pandas para ejecutar la consulta y cargar los resultados directamente en un DataFrame
        df = pd.read_sql_query(query, conn)
        
        # Cerramos la conexión
        conn.close()
        
        return df
    except Exception as e:
        print(f"Ocurrió un error: {e}")
        return None

# --- Bloque principal de ejecución ---
if __name__ == "__main__":
    print("Ejecutando análisis sobre la base de datos de Spotify...")
    
    # Ejemplo 1: Obtener las 5 canciones más populares
    print("\n--- TOP 5 CANCIONES MÁS POPULARES ---")
    query_top_5 = f"SELECT `Nombre Canción`, Artistas, Popularidad FROM {TABLE_NAME} ORDER BY Popularidad DESC LIMIT 5"
    df_top_5 = run_query(query_top_5)
    
    if df_top_5 is not None:
        print(df_top_5.to_string(index=False)) # .to_string() para mejor formato en la terminal

    # Ejemplo 2: Contar cuántas canciones hay por artista
    print("\n--- NÚMERO DE CANCIONES POR ARTISTA (TOP 5) ---")
    query_artist_count = f"SELECT Artistas, COUNT(*) as Cantidad FROM {TABLE_NAME} GROUP BY Artistas ORDER BY Cantidad DESC LIMIT 5"
    df_artist_count = run_query(query_artist_count)
    
    if df_artist_count is not None:
        print(df_artist_count.to_string(index=False))