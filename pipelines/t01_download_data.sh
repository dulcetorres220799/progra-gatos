
#!/usr/bin/env bash
set -e

mkdir -p data/raw

curl -fL --retry 3 \
    "https://data.lacity.org/api/v3/views/2nrs-mtv8/export.csv?accessType=DOWNLOAD" \
    -o data/raw/delitos_LA.csv


