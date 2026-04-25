# Caso de Estudio 2: Multiplicación de Matrices y Rendimiento HPC

## 1. Introducción y Objetivos
Breve descripción de la transición de la gestión manual de hilos (`pthreads` y procesos `fork`) a un modelo de paralelismo basado en directivas con OpenMP. El objetivo es analizar el rendimiento de estas estrategias frente a implementaciones secuenciales con distintos niveles de optimización.

## 2. Especificaciones del Entorno
Detalle del hardware utilizado para ejecutar el benchmark, fundamental para entender las diferencias de rendimiento.

### Máquina 1 (Local)
* **CPU:** [Ej. Intel Core i7-XXXX]
* **Núcleos:** [Físicos / Lógicos]
* **Caché (L1/L2/L3):** [Ej. 256KB / 1MB / 12MB]
* **RAM:** [Ej. 16GB DDR4]
* **OS:** [Ej. Ubuntu 22.04 LTS]

### Máquina 2 (Alterna/Servidor)
* **CPU:** [...]
* **Núcleos:** [...]
* **Caché (L1/L2/L3):** [...]
* **RAM:** [...]
* **OS:** [...]

## 3. Análisis Teórico y Perfilado (Profiling)
* **Limitaciones de Memoria:** Análisis de por qué la multiplicación estándar de matrices está fuertemente limitada por la memoria (Memory Bound) y los Cache Misses.
* **Herramientas Utilizadas:** Resumen de los hallazgos obtenidos al usar herramientas de perfilado como `perf`, `gprof` o `valgrind` (Cachegrind/Massif). (Incluir comandos utilizados y recortes de resultados).

## 4. Desarrollo de la Implementación OpenMP
* Explicación de las directivas utilizadas en `matmul_openmp.cpp` (ej. `#pragma omp parallel for`, `collapse(2)`, `schedule(static)`).
* Cómo el uso de variables acumuladoras locales mitiga problemas de contención de memoria o "False Sharing" en la caché L1.

## 5. Resultados del Benchmark

*(Pega aquí la salida generada por el script `csv_to_md.py` para la Máquina 1)*

*(Pega aquí la salida generada por el script `csv_to_md.py` para la Máquina 2)*

### Gráficas de Rendimiento
*(Inserta aquí las imágenes generadas por `plot_results.py`)*

## 6. Conclusiones y Comparativa de Arquitecturas
* **Escalabilidad:** ¿Se observa un *speedup* lineal en la Máquina 2 respecto a la Máquina 1 gracias a OpenMP? (Relación con la Ley de Amdahl).
* **OpenMP vs Pthreads/Fork:** Análisis del sobrecoste de creación de procesos/hilos manuales versus la gestión interna del pool de hilos de OpenMP.
* **Posibles Mejoras Futuras:** Reflexión sobre combinar optimizaciones a nivel de memoria (Transposición o Blocking/Tiling) junto con paralelismo (OpenMP) para alcanzar el rendimiento pico del hardware.