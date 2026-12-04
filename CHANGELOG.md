
# CHANGELOG

Registro de la retroalimentación recibida y de los cambios realizados en el proyecto.

## Retroalimentación de la Tarea 4

| Retroalimentación recibida | Cambio realizado |
|---|---|
| Separar el código del texto en el `README.md` para que pudiera copiarse fácilmente. | Reorganizamos el `README.md` para colocar cada comando en un bloque de código de Markdown (delimitado con triple backtick), separado del texto explicativo, de modo que pueda copiarse y ejecutarse directamente. |
| Crear una carpeta `pipeline/` con un script de Bash que concentrara el flujo completo y facilitara su reproducción. | Creamos el script `etl-delitos_LA.sh`, que reunía en un solo archivo los pasos para reproducir los resultados. Pero, dado las indicaciones del proyecto final, este script sirvió como base para dividir el flujo en los dos scripts independientes dentro de `pipelines/`: `t01_download_data.sh` (descarga de los datos) y `t02_build_db.sh` (construcción de las capas en DuckDB). El script original se eliminó para evitar duplicar código. |
| Crear una carpeta `src/` con un módulo de Python que almacenara las funciones, de modo que el notebook 2 solo las mandara llamar. | Creamos el paquete `src/delitos_la/` con dos módulos: `analysis/consultas.py` (funciones `top_delitos` y `areas_50`) y `analysis/visualizaciones.py` (funciones para las cinco gráficas). El notebook 2 ahora importa y llama a estas funciones. Configuramos `pyproject.toml` para instalar el paquete con `uv sync`. |


