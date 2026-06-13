# ReemplazoPaginas

Este proyecto compara el comportamiento de distintos algoritmos bajo diferentes tipos de carga de trabajo, exporta los resultados de los experimentos y genera automáticamente tablas resumen y gráficas de análisis.

## Objetivo

Evaluar y comparar el rendimiento de cuatro algoritmos de reemplazo de páginas — **FIFO**, **LRU**, **Clock** y **OPT** — midiendo el número de fallos de página bajo distintos escenarios:

- Secuencias aleatorias
- Localidad temporal
- Localidad espacial
- Carga mixta

El análisis incluye variación del número de marcos de memoria, varias repeticiones por experimento y generación automática de archivos.

## Requisitos

- **Python 3.14**
- **Windows 11**
- Dependencias listadas en `requirements.txt`

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/marianagallego1/ReemplazoPaginas.git
cd ReemplazoPaginas
```

### 2. Crear y activar el entorno virtual

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## Ejecución del proyecto

Desde la **raíz del proyecto** (`ReemplazoPaginas/`):

```bash
python src/main.py
```

Al ejecutarse, el pipeline realiza automáticamente:

1. **Generación de experimentos** — 30 repeticiones por cada combinación de algoritmo, tipo de carga y número de marcos.
2. **Exportación de `results.csv`** — resultados detallados en `data/output/results.csv`.
3. **Generación de `summary.csv`** — tabla resumen con promedio y desviación estándar en `data/output/summary.csv`.
4. **Generación de gráficas** — 12 archivos PNG en `results/plots/`:
   - 4 gráficas de líneas (frames vs. fallos de página)
   - 4 gráficas de barras (frames = 10)
   - 4 boxplots (frames = 10)

## Estructura de carpetas

```
ReemplazoPaginas/
├── src/
│   ├── algorithms/          # FIFO, LRU, Clock, OPT
│   ├── simulator/           # Motor de simulación
│   ├── generators/          # Generadores de secuencias de referencia
│   ├── experiments/         # Ejecución de experimentos
│   ├── analysis/            # Análisis estadístico y gráficas
│   ├── utils/               # Exportación de resultados
│   └── main.py              # Punto de entrada del proyecto
├── data/
│   ├── input/               # Datos de entrada (reservado)
│   └── output/              # results.csv, summary.csv
├── results/
│   └── plots/               # Gráficas generadas (.png)
├── docs/                    # Documentación adicional
├── tests/                   # Pruebas (reservado)
├── README.md
├── requirements.txt
└── .gitignore
```

## Algoritmos implementados

| Algoritmo | Descripción |
|-----------|-------------|
| **FIFO** | First-In, First-Out. Reemplaza la página que lleva más tiempo en memoria. |
| **LRU** | Least Recently Used. Reemplaza la página menos recientemente utilizada. |
| **Clock** | Aproximación de LRU usando un bit de referencia y un puntero circular. |
| **OPT** | Optimal (Belady). Reemplaza la página que no se usará por más tiempo en el futuro. Sirve como cota teórica inferior. |

## Descripción de los experimentos

### Parámetros experimentales

| Parámetro | Valor |
|-----------|-------|
| Algoritmos | FIFO, LRU, Clock, OPT |
| Tipos de carga | Random, Temporal, Spatial, Mixed |
| Marcos de memoria | 3, 5, 7, 10 |
| Repeticiones | 30 por configuración |
| Longitud de secuencia | 100 referencias |
| Rango de páginas | 1–20 |

### Tipos de carga (workloads)

- **Random**: referencias uniformemente aleatorias.
- **Temporal**: ~80 % de accesos concentrados en un subconjunto “caliente” de páginas.
- **Spatial**: ~80 % de accesos a páginas vecinas (±1) de la página actual.
- **Mixed**: combinación de localidad temporal, espacial y accesos aleatorios.

### Archivos de salida

**`data/output/results.csv`** — una fila por ejecución:

- `workload_type`, `frames`, `algorithm`, `page_faults`, `repetition`

**`data/output/summary.csv`** — estadísticas agrupadas:

- `workload_type`, `frames`, `algorithm`, `Mean`, `Std`

**`results/plots/`** — gráficas PNG:

| Tipo | Archivos |
|------|----------|
| Líneas | `random_line_plot.png`, `temporal_line_plot.png`, `spatial_line_plot.png`, `mixed_line_plot.png` |
| Barras (10 frames) | `random_10_frames_bar.png`, `temporal_10_frames_bar.png`, `spatial_10_frames_bar.png`, `mixed_10_frames_bar.png` |
| Boxplots (10 frames) | `random_10_frames_boxplot.png`, `temporal_10_frames_boxplot.png`, `spatial_10_frames_boxplot.png`, `mixed_10_frames_boxplot.png` |

### Realizado por:

** Mariana Gallego Rodas

