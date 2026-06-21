# NumPy Image Color Palette Extractor

An algorithmic full-stack web application built in Python using Flask and NumPy to systematically analyze multi-dimensional image arrays, flatten pixel vector channels, and isolate structural hex color palette signatures.

## 🚀 Matrix Processing Architecture
* **Multi-Dimensional Array Conversion:** Ingests uncompressed graphics binaries via Pillow, converting spatial pixel parameters into an optimized, contiguous NumPy array layer.
* **Vector Flattening & Frequency Sorting:** Reshapes the 3D coordinate array bounds into a flat $(N, 3)$ pixel array matrix. This allows the algorithm to run vector frequency lookups (`np.unique`) to determine exactly how many times an identical color channel value matches across the canvas grid coordinates.
* **Hex Conversion Matrix:** Maps the top 10 isolated color clusters directly through programmatic formatters to parse raw mathematical string configurations into valid hex code representations (`#RRGGBB`).

## 🛠️ Software Stack
* **Language Environment:** Python 3.x
* **Core Subsystems:** NumPy Matrix Library, Pillow Imaging Library, Flask Web Core Framework
