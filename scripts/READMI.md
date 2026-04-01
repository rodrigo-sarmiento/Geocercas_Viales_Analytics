# 🗺️ Sistema Automatizado de Geocercas Viales

### 🎯 Objetivo
Generación de un dataset funcional de red vial y geocercas operacionales para plataformas GPS, utilizando **Python** y **OpenStreetMap**. [cite_start]El proyecto prioriza la lógica automatizada y la reproducibilidad técnica[cite: 2, 4].

### ⚙️ Características Técnicas
* [cite_start]**Automatización**: Script en Python utilizando `OSMnx` y `GeoPandas` para la descarga y procesamiento de datos.
* [cite_start]**Clasificación Inteligente**: Categorización basada en atributos de OSM (`highway`, `surface`) para definir anchos de buffer y niveles de confianza.
* [cite_start]**Geodesia**: Uso del sistema de coordenadas **POSGAR 2007 (EPSG:5347)** para garantizar precisión métrica en los buffers.

### 📏 Reglas de Negocio (Buffers)
| Tipo de Camino | Buffer (m) | Color (Norma) |
| :--- | :--- | :--- |
| **Autopista** | 30m | Naranja |
| **Ruta Principal** | 20m | Rojo |
| **Ruta Secundaria** | 15m | Amarillo |
| **Urbano** | 10m | Gris |
| **Tierra** | 7m | Marrón |

### 🚀 Cómo ejecutar
1. Clonar el repositorio.
2. Instalar dependencias: `pip install geopandas osmnx pyogrio`.
3. Ejecutar `python scripts/generar_geocercas.py`.