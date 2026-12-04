# Proyecto final: Desarrollo y entrega de un producto de datos reproducible

**Equipo:** "gatos", conformado por Guillermo Castillo y Dulce Torres.

**Sitio publicado (reporte):** https://dulcetorres220799.github.io/progra-gatos/

Este proyecto continúa la Tarea 4. Los cambios realizados a partir de la retroalimentación de esa entrega están documentados en `CHANGELOG.md`.

---

## 1. Descripción del producto

**Audiencia:** público general y estudiantes interesados en la incidencia delictiva en Los Ángeles.

**Nombre y fuente de la base de datos seleccionada**

Decidimos utilizar la misma base que exploramos en la Tarea 3: datos sobre criminalidad en Los Ángeles de 2020 a 2024.

Los Angeles Open Data: https://data.lacity.org/Public-Safety/Crime-Data-from-2020-to-2024/2nrs-mtv8/about_data

**Enlace de descarga:**

```
https://data.lacity.org/api/v3/views/2nrs-mtv8/export.csv?accessType=DOWNLOAD
```

(La URL de descarga cambió respecto a la última entrega. Se desconoce la razón; fue un cambio de la fuente. La URL anterior, `https://data.lacity.org/api/views/2nrs-mtv8/rows.csv?accessType=DOWNLOAD`, dejó de funcionar y devolvía un error. El archivo descargado con la nueva URL también cambió el formato de las fechas, de `05/29/2020 12:00:00 AM` a `2020 May 29 12:00:00 AM`. Esto obligó a modificar los archivos que descargan y leen la base: `pipelines/t01_download_data.sh`, `sql/02_clean.sql` y `notebooks/nb01_estructura_perfilado.ipynb`.)

**Condiciones de uso disponibles**

El conjunto de datos *Crime Data from 2020 to 2024* se publica en el portal de datos abiertos de la ciudad de Los Ángeles, con el LAPD como fuente (*attribution*: Los Angeles Police Department), bajo la licencia **Creative Commons 1.0 Universal (dedicación al dominio público, CC0)**: puede copiarse, modificarse y distribuirse sin necesidad de pedir permiso. Aun así, citamos la fuente como buena práctica. Dentro del ecosistema de datos abiertos, conocer la ocurrencia y ubicación de los delitos constituye un ejercicio de transparencia valioso para la ciudadanía, la academia y el sector empresarial.

**Cobertura**

La base registra los delitos denunciados o conocidos por el departamento de policía de Los Ángeles (LAPD), California, durante el periodo 2020 a 2024. Su cobertura geográfica abarca 21 áreas geográficas de la ciudad de Los Ángeles, California.

**Unidad de observación**

Cada fila representa un incidente delictivo (*crime incident*).

**Principales columnas utilizadas (tal cual aparecen en la base original, capa `raw`)**

- `DATE OCC`: fecha de ocurrencia del incidente
- `TIME OCC`: hora de ocurrencia del incidente
- `AREA`: número correspondiente a cada una de las 21 áreas o divisiones de patrulla
- `AREA NAME`: nombre de las 21 áreas geográficas o divisiones de patrulla
- `Crm Cd Desc`: descripción del delito principal del incidente
- `Vict Sex`: sexo de la víctima
- `Vict Age`: edad de la víctima

**Preguntas desarrolladas en el análisis de la base**

- **Pregunta 1:** ¿Cuáles son los tres delitos más frecuentes en el acumulado 2020–2023, según el sexo de la víctima?
- **Pregunta 2:** ¿Cómo evolucionaron por año (2020–2023) los tres delitos más frecuentes de cada sexo?
- **Pregunta 3:** ¿En qué días de la semana y horas ocurre el principal delito de cada sexo?
- **Pregunta 4:** ¿Las áreas que concentran el 50 % de los delitos con víctima mujer son las mismas que para víctima hombre?
- **Pregunta 5:** ¿Qué áreas concentran el 50 % del principal delito de cada sexo, y cómo se comparan con el total de delitos?

Las cinco preguntas usan el mismo universo: 683,121 registros de 2020–2023 con víctima registrada como mujer (F) u hombre (M), equivalentes al 77.9 % de los registros del periodo.

**Decisiones principales del análisis**

Como equipo nos planteamos cinco preguntas; las cinco, junto con su análisis exploratorio (EDA), se desarrollan en los notebooks. Para el reporte final seleccionamos tres:

- **Pregunta central:** ¿Cuáles son los tres delitos más frecuentes en el acumulado 2020–2023, según el sexo de la víctima?
- **Pregunta secundaria 1:** ¿En qué días de la semana y horas ocurre el principal delito de cada sexo?
- **Pregunta secundaria 2:** ¿Qué áreas concentran el 50 % del principal delito de cada sexo?

Además, el análisis se acota a 2020–2023 y a registros con víctima mujer u hombre, por las razones descritas en «Advertencias sobre la calidad de los datos».

**Hallazgos principales**

**Pregunta 1:** ¿Cuáles son los tres delitos más frecuentes en el acumulado 2020–2023, según el sexo de la víctima?

- **Hallazgo principal:** La lesión física simple es común a ambos sexos, pero el resto de la composición difiere. Entre las mujeres, la lesión simple por parte de la pareja íntima, la lesión física simple y el robo de identidad están prácticamente empatados (entre 32,435 y 33,193 registros); entre los hombres, los tres principales son la lesión física simple, la lesión agravada con arma mortal y el robo al interior de vehículos. La violencia de pareja aparece solo entre los tres principales delitos de las mujeres, aunque los datos por sí solos no permiten establecer sus causas.

**Pregunta 2:** ¿Cómo evolucionaron por año (2020–2023) los tres delitos más frecuentes de cada sexo?

- **Hallazgo principal:** La mayoría de los delitos se mantuvo relativamente estable entre 2020 y 2023. La excepción es el robo de identidad con víctima mujer, que pasa de alrededor de 4,500 registros en 2020 a cerca de 14,000 en 2022 y vuelve a bajar en 2023; su lugar entre los tres principales delitos depende en buena medida de ese año.

**Pregunta 3:** ¿En qué días de la semana y horas ocurre el principal delito de cada sexo?

- **Hallazgo principal:** La lesión simple por parte de la pareja íntima se concentra en las noches, sobre todo de fin de semana; la lesión física simple contra hombres se concentra en las tardes. La hora de ocurrencia presenta amontonamiento en las 12:00 y las 00:01, que no debe interpretarse como concentración real.

**Pregunta 4:** ¿Las áreas que concentran el 50 % de los delitos con víctima mujer son las mismas que para víctima hombre?

- **Hallazgo principal:** 9 de 21 áreas reúnen al menos el 50 % de los delitos de cada sexo, una concentración moderada (con un reparto uniforme se necesitarían alrededor de 10.5). Las áreas coinciden en 6 de 9; Southwest, Southeast y Olympic aparecen solo para mujeres, y Topanga, West Valley y Wilshire solo para hombres.

**Pregunta 5:** ¿Qué áreas concentran el 50 % del principal delito de cada sexo, y cómo se comparan con el total de delitos?

- **Hallazgo principal:** La violencia de pareja contra mujeres se concentra en el sur de la ciudad (77th Street, Southeast y Southwest) y requiere 8 áreas para alcanzar el 50 %; la lesión física simple contra hombres se concentra en Central y Hollywood. 77th Street y Newton son las únicas áreas presentes en todos los grupos de concentración. Los datos son cifras absolutas y no tasas por habitante, por lo que no permiten afirmar que un área sea más riesgosa que otra.

**Rutas de las figuras publicadas:**

- Pregunta 1: `docs/imgs/figura_01.png`
- Pregunta 2: `docs/imgs/figura_02.png`
- Pregunta 3: `docs/imgs/figura_03.png`
- Pregunta 4: `docs/imgs/figura_04.png`
- Pregunta 5: `docs/imgs/figura_05.png`

**Advertencias sobre la calidad de los datos**

Se reconocen dos observaciones:

1. Al revisar el número de registros por año, se evidencia una caída significativa en el número de registros para el año 2024, especialmente a partir de marzo. Al revisar la documentación del archivo, detectamos que el LAPD transitó a un diferente esquema de registro de incidentes delictivos (UCR a NIBRS). No obstante, no hay aclaraciones sobre por qué unos incidentes sí fueron registrados y otros no. Por esta razón, decidimos acotar el análisis para los registros que tuvieran como año de ocurrencia entre 2020 y 2023. Este filtro se aplica en la capa `model`.

2. Al trabajar únicamente con delitos determinados por el sexo de la víctima (F o M) es posible que se descarten delitos cuyo sexo de la víctima fue mal capturado o desconocido, así como delitos en donde no necesariamente se reporta el sexo de una víctima, como en el robo de vehículos.

**Breve reflexión: ¿qué fue lo más difícil?, ¿qué hallazgo es más sólido y cuál más frágil?, ¿qué cambiarían con más tiempo?**

Lo más difícil fue construir las capas `clean` y `model` en SQL, ya que si no estaban bien escritas no se podían ejecutar en la terminal ni continuar con los pasos siguientes. La capa `clean` implicó explorar la base para identificar qué era necesario limpiar y bajo qué criterios, además de tener claras las preguntas para saber qué variables conservar. Uno de los principales retos fue transformar la fecha y la hora, que venían como texto y en formatos distintos, para unirlas en una sola variable de fecha y obtener a partir de ella la hora, el día de la semana y el año. También fue necesario definir criterios para dejar como vacíos los valores no válidos de sexo de la víctima (distintos de F, M o X) y de edad (fuera del rango de 1 a 99), así como decidir en qué capa aplicar el recorte del periodo 2020–2023: lo dejamos en `model` para que `clean` conservara la serie completa y el perfilado pudiera mostrar la caída de registros en 2024. De igual forma, la capa `model` requirió tener bien definidas las preguntas para saber qué información se quería mostrar en las gráficas.

El hallazgo más sólido es el de los delitos más frecuentes por sexo de la víctima, ya que se obtiene directamente del conteo de casos registrados, aunque con la limitación de considerar solo los registros con sexo bien clasificado como masculino o femenino. Aun así, muestra una diferencia clara entre hombres y mujeres en materia de incidencia delictiva. El más frágil es el de la concentración de delitos por área, porque se basa en cifras absolutas y no en tasas por habitantes, por lo que no permite comparar el riesgo entre áreas.

Con más tiempo se incorporarían datos de población por área para calcular tasas por cada 100 mil habitantes y comparar las áreas de forma más justa. También se podría analizar la concentración a una escala más fina, con las coordenadas de cada incidente; incorporar el tipo de lugar donde ocurrió el delito (variable `Premis Desc`) para poner a prueba las hipótesis sobre espacios residenciales y de actividad nocturna; e investigar el origen del pico de robo de identidad en 2022.

---

## 2. Estructura del repositorio y capas de DuckDB

```
.
├── .github/workflows/pages.yml   # Workflow que publica el sitio en GitHub Pages
├── data/
│   ├── raw/                      # CSV descargado (no se versiona)
│   └── db/                       # Base DuckDB (no se versiona)
├── pipelines/
│   ├── t01_download_data.sh      # Descarga los datos
│   └── t02_build_db.sh           # Construye las capas raw, clean y model en DuckDB
├── sql/
│   ├── 01_raw.sql
│   ├── 02_clean.sql
│   └── 03_model.sql
├── notebooks/
│   ├── nb01_estructura_perfilado.ipynb
│   └── nb02_preguntas_visualizaciones.ipynb
├── src/delitos_la/analysis/
│   ├── consultas.py              # Funciones top_delitos y areas_50
│   └── visualizaciones.py        # Funciones para las cinco gráficas
├── docs/
│   ├── reporte.qmd               # Reporte narrativo
│   └── imgs/                     # Figuras seleccionadas (sí se versionan)
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── .envrc                        # Variable DB y activación del ambiente virtual (sin secretos)
├── _quarto.yml
├── index.qmd
├── pyproject.toml
├── uv.lock
├── CHANGELOG.md
└── README.md
```

Los notebooks importan las funciones del paquete `delitos_la` (por ejemplo, `from delitos_la.analysis.consultas import top_delitos`). El paquete se instala con `uv sync`, tanto en el ambiente local como dentro de Docker.

**Descripción de las capas**

- `raw`: Corresponde a datos de origen, sin transformaciones (1,004,894 filas).
- `clean`: Corresponde a datos estandarizados y validados, con base en las instrucciones descritas en el archivo `sql/02_clean.sql` (1,004,894 filas; 2020–2024).
- `model`: Corresponde a entidades, eventos u otras tablas desarrolladas para el análisis e interpretación de datos, con base en las instrucciones descritas en el archivo `sql/03_model.sql`. Contiene tres tablas agregadas (`del_sexo`, `del_dia_hora` y `del_area`) construidas sobre 683,121 registros de 2020–2023 con víctima mujer u hombre.

**Decisiones importantes de limpieza**

En la capa `clean` se crea la tabla `delitos_LA` con todos los registros del archivo original (2020–2024) y solo con las columnas necesarias para el análisis, renombradas con minúsculas y sin espacios, y con el tipo de dato correcto. La fecha y la hora de ocurrencia, que vienen como texto en dos campos distintos, se unen en una sola variable de fecha y hora (`fecha_occ`); a partir de los campos originales se obtienen además la hora, el día de la semana y el año.

El recorte del periodo de análisis a 2020–2023 no se aplica en `clean`, sino en la capa `model` (ver `sql/03_model.sql`), por las razones descritas en «Advertencias sobre la calidad de los datos». Así, `clean` conserva la serie completa y el perfilado puede mostrar la caída de registros en 2024 que justifica esa decisión.

Los valores no válidos de sexo de la víctima (todo lo que no es F, M o X) y de edad (lo que queda fuera de 1 a 99) se dejan como vacíos.

Las columnas renombradas se muestran a continuación:

- `fecha_occ`: TIMESTAMP
- `hora_occ`: INTEGER
- `diasem`: INTEGER
- `anio`: INTEGER
- `num_area`: INTEGER
- `nom_area`: VARCHAR
- `delito`: VARCHAR
- `sexo_vic`: VARCHAR
- `edad_vic`: INTEGER

---

## 3. Opción A: reproducir el análisis sin Docker

Esta opción requiere tener instalados uv, DuckDB CLI, Bash, curl y, para visualizar el reporte, Quarto (ver la sección 5). Todos los comandos se ejecutan desde la raíz del repositorio.

**Paso 1: Clona el repositorio y ubícate en su raíz**

```
git clone https://github.com/dulcetorres220799/progra-gatos.git
cd progra-gatos
```

**Paso 2: Instala las dependencias declaradas en `pyproject.toml` y `uv.lock`**

```
uv sync --locked
```

**Paso 3: Carga las variables del proyecto**

```
source .envrc
echo $DB
```

`.envrc` define la variable `DB` (ruta de la base DuckDB) y activa el ambiente virtual. Debe ejecutarse después de `uv sync --locked`, porque activa el ambiente `.venv` creado por ese comando, y cada vez que se abre una nueva terminal. Si usas direnv conectado a tu terminal, puedes usar `direnv allow` en su lugar.

**Paso 4: Prepara los datos y consulta la base**

```
bash pipelines/t01_download_data.sh
bash pipelines/t02_build_db.sh
duckdb "$DB"
```

Sal de DuckDB con `.quit` antes de abrir los notebooks, para evitar conflictos de acceso a la base.

Para reconstruir una base existente desde cero, bórrala primero y vuelve a ejecutar el script de construcción:

```
rm -f "$DB"
bash pipelines/t02_build_db.sh
```

**Paso 5: Ejecuta los notebooks**

```
uv run jupyter lab
```

Ejecuta ambos notebooks de principio a fin y en orden (ver la sección 5). Las figuras seleccionadas se regeneran en `docs/imgs/`. Luego cierras con Ctrl + C en la terminal.

**Paso 6: Renderizar Quarto**

```
quarto render .
```

Genera el sitio web en html.

---

## 4. Opción B: reproducir el análisis con Docker

Esta opción solo requiere Docker con Docker Compose y una copia del repositorio; no es necesario instalar Python, uv, DuckDB ni Jupyter.

**Paso 1: Abre Docker Desktop** y espera a que indique «Engine running». En Windows con Ubuntu (WSL), la integración debe estar activa en **Settings → Resources → WSL Integration**. Si Docker Desktop no está abierto, los comandos fallan con el error `failed to connect to the docker API`.

**Paso 2: Clona el repositorio y ubícate en su raíz**

```
git clone https://github.com/dulcetorres220799/progra-gatos.git
cd progra-gatos
```

**Paso 3: Construye la imagen e inicia el servicio**

```
docker compose build
docker compose up -d
```

**Paso 4: Descarga los datos y construye DuckDB ejecutando los mismos pipelines dentro del contenedor**

```
docker compose exec analysis bash pipelines/t01_download_data.sh
docker compose exec analysis bash pipelines/t02_build_db.sh
```

**Paso 5: Consulta la base desde la terminal del contenedor**

```
docker compose exec analysis bash
duckdb "$DB"
```

Sal de DuckDB con `.quit` y del shell del contenedor con `exit`. No ejecutes `source .envrc` dentro del contenedor: Docker Compose ya define `DB` y la imagen tiene su propio ambiente virtual.

**Paso 6: Accede a JupyterLab**

```
docker compose logs analysis
```

Abre http://localhost:8888 en tu navegador y utiliza el token que aparece en los logs. Si el puerto está ocupado (por ejemplo, por un JupyterLab local), puedes cambiar el puerto de la computadora local en `docker-compose.yml` (por ejemplo, `127.0.0.1:8889:8888`).

Ejecuta los mismos notebooks de la opción A y comprueba que las figuras generadas aparezcan en `docs/imgs/` en tu computadora local.

**Paso 7: Detén el servicio**

```
docker compose down
```

Si modificas las dependencias o el `Dockerfile`, reconstruye la imagen y vuelve a iniciar el servicio. Evita escribir simultáneamente en la misma base DuckDB desde ambos ambientes; cierra las conexiones o los kernels antes de cambiar de ambiente o reconstruir la base.

### Resumen de ambas alternativas

| Actividad | Sin Docker | Con Docker |
|---|---|---|
| Preparar ambiente | `uv sync --locked` y `source .envrc` | `docker compose build` y `docker compose up -d` |
| Descargar datos | `bash pipelines/t01_download_data.sh` | `docker compose exec analysis bash pipelines/t01_download_data.sh` |
| Construir DuckDB | `bash pipelines/t02_build_db.sh` | `docker compose exec analysis bash pipelines/t02_build_db.sh` |
| Ejecutar notebooks | `uv run jupyter lab` | JupyterLab desde el contenedor |
| Generar figuras | Desde los notebooks | Desde los mismos notebooks |
| Renderizar Quarto | `quarto render .` | Fuera del contenedor |

---

## 5. Requisitos, versiones, acceso a Jupyter y notebooks

**Requisitos y versiones utilizadas**

| Herramienta | Sin Docker | Con Docker | Versión utilizada |
|---|---|---|---|
| Git | Sí | Sí | git version 2.53.0 |
| Bash y curl | Sí | Incluidos en la imagen | — |
| uv | Sí | Incluido en la imagen | uv 0.13.1 (x86_64-unknown-linux-gnu) |
| Python | Lo instala uv | Incluido en la imagen | 3.12 |
| DuckDB CLI | Sí | Incluido en la imagen | v2.0.0 (Cyanoptera) d54cbbe3df |
| Docker y Docker Compose | No | Sí | Docker version 29.9.3, build 5457199 |
| Quarto | Solo para visualizar el reporte | Fuera del contenedor | 1.11.9 |

Las librerías de Python (DuckDB, pandas, matplotlib, seaborn, ipykernel y JupyterLab) están declaradas en `pyproject.toml` y sus versiones exactas en `uv.lock`.

**Instalación de uv, si no lo tienes:**

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Después cierra y vuelve a abrir la terminal, y verifica con `uv --version`.

**Instalación de la CLI de DuckDB, si no la tienes:**

```
curl https://install.duckdb.org | bash
```

**Acceso a Jupyter**

- **Sin Docker:** `uv run jupyter lab` y copiar en el navegador el enlace que aparece en la terminal (`http://localhost:8888/lab?token=...`). Se cierra con `Ctrl + C` en la terminal. Los notebooks también pueden abrirse en VS Code (`code .`), seleccionando el kernel `.venv`.
- **Con Docker:** JupyterLab arranca solo con `docker compose up -d`; el token se obtiene con `docker compose logs analysis`.

**Orden de ejecución de los notebooks**

Ejecutar cada notebook completo (**Kernel → Restart Kernel and Run All Cells**), en este orden:

1. `notebooks/nb01_estructura_perfilado.ipynb`
2. `notebooks/nb02_preguntas_visualizaciones.ipynb`

Ambos notebooks cierran su conexión a la base al final (`con.close()`).

**Regeneración de las figuras**

El notebook 2 guarda automáticamente las figuras en `docs/imgs/` (`figura_01.png` a `figura_05.png`). Para regenerarlas, basta con volver a ejecutar completo el notebook.

---

## 6. Cómo visualizar el reporte Quarto

**Sitio publicado**

https://dulcetorres220799.github.io/progra-gatos/

El reporte se publica automáticamente en GitHub Pages mediante el workflow `.github/workflows/pages.yml` cuando se integran a `main` cambios en `index.qmd`, `_quarto.yml`, `docs/` o el propio workflow; también puede ejecutarse a mano desde la pestaña **Actions** («Run workflow»). El workflow solo renderiza y publica el sitio: no descarga los datos, no construye DuckDB, no ejecuta los notebooks ni construye la imagen de Docker. Por eso las figuras de `docs/imgs/` deben estar generadas y versionadas antes.

Para que la publicación funcione, el repositorio debe ser público y, en **Settings → Pages → Build and deployment**, la fuente debe ser **GitHub Actions**.

**Renderizar en local**

**Paso 1: Si no tienes Quarto, sal del repositorio con**

```
cd ~
```

**Paso 2: Ejecuta los siguientes comandos para instalar la versión más reciente de Quarto (pide la contraseña de Ubuntu)**

```
VERSION=$(curl -s https://api.github.com/repos/quarto-dev/quarto-cli/releases/latest | grep tag_name | cut -d '"' -f4 | sed 's/v//')
wget https://github.com/quarto-dev/quarto-cli/releases/download/v${VERSION}/quarto-${VERSION}-linux-amd64.deb
sudo dpkg -i quarto-${VERSION}-linux-amd64.deb
rm quarto-${VERSION}-linux-amd64.deb
```

**Paso 3: Verifica la instalación**

```
quarto --version
```

**Paso 4: Entra de nuevo al repositorio y renderiza el sitio**

```
cd progra-gatos
quarto render .
```

El sitio se genera en `_site/` (carpeta que no se versiona). Para verlo mientras se edita, usa `quarto preview .`.

---

## 7. Verificación de ambas alternativas y limitaciones conocidas

**Verificación**

Probamos las dos opciones desde un clon nuevo del repositorio, sin datos ni base previos. Entre una prueba y otra borramos el CSV y la base, para que ambas partieran de cero.

| Resultado | Sin Docker | Con Docker |
|---|---|---|
| Filas en `raw.delitos_LA` | 1,004,894 | 1,004,894 |
| Filas en `clean.delitos_LA` | 1,004,894 | 1,004,894 |
| Registros 2020–2023 con víctima F o M | 683,121 | 683,121 |
| Pregunta 1, delito más frecuente (mujeres) | 33,193 | 33,193 |
| Pregunta 1, delito más frecuente (hombres) | 36,359 | 36,359 |
| Notebooks ejecutados sin errores | Sí | Sí |
| Figuras regeneradas en `docs/imgs/` | Sí | Sí |

Con la versión actual de la fuente, los resultados de la pregunta 1 coinciden con los de la Tarea 4.

**Limitaciones conocidas**

1. La fuente puede cambiar sin aviso: entre la Tarea 4 y este proyecto cambiaron la URL de descarga y el formato de las fechas. Si vuelve a ocurrir, habría que actualizar `pipelines/t01_download_data.sh`, `sql/02_clean.sql` y el notebook 1.
2. El `Dockerfile` instala las versiones más recientes de uv y de la CLI de DuckDB, sin fijarlas, por lo que una imagen construida en el futuro podría usar versiones distintas.
3. Los archivos que genera el contenedor en la carpeta del proyecto (CSV, base y figuras) pueden quedar como propiedad del usuario `root`. Si al borrarlos aparece `Permission denied`, hay que usar `sudo rm`.
4. Ver también «Advertencias sobre la calidad de los datos» en la sección 1.

---

## 8. Uso de inteligencia artificial

Usamos Claude (Anthropic) como herramienta de consulta durante el proyecto, siempre sobre código y textos que el equipo ya había escrito. Los temas que más consultamos fueron:

* **Comprender conceptos e instrucciones:** aclarar dudas sobre las instrucciones del proyecto final y sobre variables de entorno, paquetes de Python, Docker y GitHub Actions.
* **Interpretar mensajes de error:** entender la causa de los errores que encontramos y cómo corregirlos. En particular, la falla al descargar la base (por el cambio de URL), el nuevo formato de fechas en `sql/02_clean.sql` y en el notebook 1, la conexión con Docker Desktop y la primera publicación fallida en GitHub Pages.
* **Resolver dudas de sintaxis:** Bash, Git, SQL (formatos de fecha con `strptime`), YAML y Markdown.
* **Revisar la organización del código:** revisar nuestra configuración de `pyproject.toml` para instalar el paquete `delitos_la` y nuestra migración de funciones de los notebooks a los módulos de `src/`, señalando errores y sugiriendo correcciones.
* **Mejorar la redacción:** sugerir mejoras a nuestras versiones del `CHANGELOG.md`, de los comentarios que documentan las funciones de `src/` y de este README, que reorganizamos a partir de nuestra versión de la Tarea 4.

Todo lo consultado fue revisado por el equipo antes de ser implementado.
