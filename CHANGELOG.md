
# CHANGELOG

Registro de la retroalimentación recibida y de los cambios realizados en el proyecto.

## Retroalimentación de la Tarea 4

| Retroalimentación recibida | Cambio realizado |
|---|---|
| Separar el código del texto en el `README.md` para que pudiera copiarse fácilmente. | Reorganizamos el `README.md` para colocar cada comando en un bloque de código de Markdown (delimitado con triple backtick), separado del texto explicativo, de modo que pueda copiarse y ejecutarse directamente. |
| Crear una carpeta `pipeline/` con un script de Bash que concentrara el flujo completo y facilitara su reproducción. | Creamos el script `etl-delitos_LA.sh`, que reunía en un solo archivo los pasos para reproducir los resultados. Pero, dado las indicaciones del proyecto final, este script sirvió como base para dividir el flujo en los dos scripts independientes dentro de `pipelines/`: `t01_download_data.sh` (descarga de los datos) y `t02_build_db.sh` (construcción de las capas en DuckDB). El script original se eliminó para evitar duplicar código. |
| Crear una carpeta `src/` con un módulo de Python que almacenara las funciones, de modo que el notebook 2 solo las mandara llamar. | Creamos la carpeta `src/` con el módulo `[nombre_del_modulo].py`. Refactorizamos el código del análisis exploratorio en funciones reutilizables y modificamos el notebook 2 para que importe el módulo y solo llame a las funciones que generan las visualizaciones. |


