import osmnx as ox
import geopandas as gpd
import pandas as pd
import os

# --- CONFIGURACIÓN DEL PROYECTO ---
# Definimos los anchos de buffer según el requerimiento 
CONFIG_CAMINOS = {
    'autopista': {'buffer': 30, 'osm_tags': ['motorway', 'motorway_link']},
    'ruta_principal': {'buffer': 20, 'osm_tags': ['trunk', 'primary', 'trunk_link', 'primary_link']},
    'ruta_secundaria': {'buffer': 15, 'osm_tags': ['secondary', 'tertiary', 'secondary_link', 'tertiary_link']},
    'urbano': {'buffer': 10, 'osm_tags': ['residential', 'living_street', 'unclassified']},
    'tierra': {'buffer': 7, 'osm_tags': ['track']} # Rango 5-10m 
}

# Área: Chascomús (Orden correcto: Oeste, Sur, Este, Norte)
BOUNDING_BOX = (-58.06, -35.62, -57.98, -35.53)

def clasificar_y_confianza(row):
    """Aplica las reglas de clasificación y define el nivel de confianza """
    highway = row.get('highway', 'otro')
    surface = row.get('surface', None)
    
    # 1. Determinar Tipo de Camino
    tipo = 'tierra' # Por defecto
    for categoria, info in CONFIG_CAMINOS.items():
        if highway in info['osm_tags']:
            tipo = categoria
            break
    
    # 2. Determinar Nivel de Confianza 
    # Si tiene etiqueta de superficie (pavimento/tierra), la confianza es alta
    confianza = 'bajo'
    if surface is not None:
        confianza = 'alto'
    elif tipo in ['autopista', 'ruta_principal']:
        confianza = 'medio'
        
    return tipo, confianza, CONFIG_CAMINOS[tipo]['buffer']

def ejecutar_procesamiento():
    print("🚀 Iniciando descarga de datos de OpenStreetMap...")
    
    # Descargar solo caminos (highways) en el área definida 
    n, s, e, w = BOUNDING_BOX
    graph = ox.graph_from_bbox(bbox=(n, s, e, w), network_type='drive', simplify=True)
    
    # Convertir a GeoDataFrame (formato de tabla espacial) 
    _, edges = ox.graph_to_gdfs(graph)
    
    print("🛠️ Clasificando caminos y generando atributos...")
    # Aplicamos nuestra lógica de clasificación
    aplicados = edges.apply(lambda x: clasificar_y_confianza(x), axis=1)
    edges[['tipo_camino', 'nivel_confianza', 'ancho_buffer']] = pd.DataFrame(aplicados.tolist(), index=edges.index)

    # Seleccionamos solo las columnas importantes para el entregable 
    dataset_lineas = edges[['highway', 'tipo_camino', 'ancho_buffer', 'nivel_confianza', 'geometry']]

    print("📏 Calculando geocercas (Buffers)...")
    # Pasamos a coordenadas métricas (Argentina POSGAR 2007) para que el buffer sea en metros
    dataset_proyectado = dataset_lineas.to_crs(epsg=5347)
    
    # Creamos los polígonos usando el ancho asignado a cada fila
    dataset_proyectado['geometry'] = dataset_proyectado.apply(lambda x: x.geometry.buffer(x.ancho_buffer), axis=1)
    
    # Volvemos a coordenadas geográficas para guardar
    geocercas_final = dataset_proyectado.to_crs(epsg=4326)

    print("💾 Guardando archivos...")
    # Crear carpetas si no existen
    os.makedirs('data/processed', exist_ok=True)
    
    # Guardar dataset de líneas y geocercas [cite: 4]
    dataset_lineas.to_file("data/processed/red_vial_lineas.geojson", driver='GeoJSON')
    geocercas_final.to_file("data/processed/geocercas_poligonos.geojson", driver='GeoJSON')
    
    print("✅ ¡Proyecto completado! Revisa la carpeta data/processed")

if __name__ == "__main__":
    ejecutar_procesamiento()