Sistema de Generación de Geocercas Viales (Fase Piloto)

🎯 Objetivo del ProyectoConstrucción de un dataset funcional de caminos (Chile/Argentina),
enfocado en la clasificación operacional y la generación automática de geocercas para plataformas GPS. 
El foco principal es la rapidez de entrega y la lógica clara por sobre la perfección cartográfica manual.

🛠️ Lógica de Clasificación e InsumosSe utilizó OpenStreetMap (OSM) como fuente principal de geometría y atributos.Fuente de Datos: Extracción mediante Overpass API (OSMnx).
Reglas de Clasificación:Autopista: Etiquetas motorway (Buffer: 30m).Ruta Principal: Etiquetas primary / trunk (Buffer: 20m).Ruta Secundaria: Etiquetas secondary / tertiary (Buffer: 15m).Camino de Tierra: Etiqueta track (Buffer: 7m).

📏 Especificaciones TécnicasProcesamiento: Script de Python reproducible que automatiza la descarga, limpieza y generación de buffers.Geodesia: 
Transformación a coordenadas métricas locales para garantizar la precisión del ancho de las geocercas.Atributos Incluidos: tipo_camino, ancho_buffer, nivel_confianza.

📦 EntregablesDataset Base: 
Líneas en formato GeoJSON.Geocercas
Polígonos listos para uso operacional en formato GeoJSON/KML.Script
Código fuente reproducible para garantizar la actualización del dataset en el futuro.
