# Algoritmos de Árbol de Expansión Mínima (Kruskal y Prim)

Este repositorio contiene la implementación en Python de los algoritmos de **Kruskal Directo**, **Kruskal Inverso** y **Prim** para el cálculo del Árbol de Expansión Mínima (MST, *Minimum Spanning Tree*) sobre seis modelos clásicos de generación de grafos ponderados. El proyecto incluye la lógica algorítmica para la creación de los grafos con pesos, el cálculo del MST con cada enfoque, la verificación de sus pesos totales y su exportación para visualización y análisis estructural.

Este trabajo fue desarrollado como parte de la materia "Diseño y Análisis de Algoritmos" en los estudios de la Maestría MCIC en el Centro de Investigación en Computación (CIC-IPN).

## 🚀 Algoritmos y Modelos Implementados

El proyecto aplica tres algoritmos voraces para calcular el MST sobre grafos ponderados de ~50 y ~500 nodos:

- **Kruskal Directo (`KruskalD`):** Ordena las aristas de menor a mayor peso y construye el MST evitando ciclos mediante la estructura *Union-Find* (con compresión de caminos y unión por rango).
- **Kruskal Inverso (`KruskalI`):** Parte del grafo completo, ordena las aristas de mayor a menor peso y elimina las aristas redundantes verificando la conectividad mediante búsqueda en profundidad (DFS).
- **Prim (`Prim`):** Expande el MST desde un nodo inicial utilizando una cola de prioridad (`heapq`), con soporte para grafos desconectados (bosque de expansión mínima).

Los algoritmos se evalúan sobre grafos generados con los siguientes modelos:

1. **Modelo de Malla**
2. **Modelo de Erdős-Rényi**
3. **Modelo de Gilbert**
4. **Modelo Geográfico simple**
5. **Modelo de Barabási-Albert**
6. **Modelo de Dorogovtsev-Mendes**

En todos los casos de prueba (pocos y muchos nodos), los tres algoritmos convergen exactamente al mismo peso total del MST.

## 📂 Estructura del Proyecto

El repositorio está organizado de la siguiente manera:

- `grafos.py`: Contiene las clases `Nodo`, `Arista` y `Grafo` con soporte para pesos en las aristas, la implementación de los métodos `KruskalD`, `KruskalI` y `Prim`, y el método de exportación a formato GraphViz (`.gv`).
- `generadores.py`: Contiene las funciones generadoras para los seis modelos de grafos, asignando pesos aleatorios a las aristas (y distancia euclidiana en el modelo geográfico).
- `main.py`: Script principal que genera los grafos (~50 y ~500 nodos), calcula los árboles de expansión mínima con los tres algoritmos, imprime el peso total de cada MST en consola y exporta los archivos `.gv` resultantes.
- `grafos/`: Directorio principal de resultados, organizado en cinco subcarpetas:
  - `capturas_mst/`: Capturas de pantalla (`.png`) de la salida en consola por cada modelo (`captura_mallas.png`, `captura_erdos.png`, `captura_gilbert.png`, `captura_geo.png`, `captura_barabasi.png`, `captura_doro.png`), donde se muestra la coincidencia del peso total del MST entre los tres algoritmos tanto para pocos como para muchos nodos.
  - `grafos_generados/`: Archivos `.gv` con la topología y pesos de los grafos originales.
  - `grafos_mst/`: Archivos `.gv` de los árboles de expansión mínima calculados, organizados en las subcarpetas `kruskalD/`, `kruskalI/` y `prim/`.
  - `img_generados/`: Renderizados finales (`.png`) de los grafos originales.
  - `img_mst/`: Renderizados finales (`.png`) de los árboles de expansión mínima, organizados en las subcarpetas `kruskalD/`, `kruskalI/` y `prim/`.

## 🛠️ Tecnologías y Herramientas

* **Lenguaje:** Python
* **Formato de grafos:** GraphViz (`.gv`)
* **Visualización y renderizado:** Gephi

## 👤 Autor

**Antonio Baldo**