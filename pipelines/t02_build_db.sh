
#!/usr/bin/env bash
set -e

mkdir -p data/db

# Utilizar la ruta configurada en el ambiente
: "${DB:?La variable DB no está definida, ya hiciste tu .envrc?}"

duckdb -bail "$DB" -f sql/01_raw.sql
duckdb -bail "$DB" -f sql/02_clean.sql
duckdb -bail "$DB" -f sql/03_model.sql

echo "Base de datos construida correctamente"
