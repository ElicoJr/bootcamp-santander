#!/bin/bash
# Script para Atualizar o Mapa de Rondônia

set -e

echo "=========================================="
echo "  Atualizando Mapa de Rondônia"
echo "=========================================="
echo ""

# Parar serviços
echo "Parando serviços..."
./scripts/stop.sh

# Backup do mapa antigo
if [ -f "data/rondonia-latest.osm.pbf" ]; then
    echo "Fazendo backup do mapa antigo..."
    mv data/rondonia-latest.osm.pbf data/rondonia-latest.osm.pbf.backup
fi

# Remover dados processados antigos
echo "Removendo dados processados antigos..."
rm -f data/rondonia-latest.osrm*

# Baixar novo mapa
echo "Baixando novo mapa..."
curl -L "https://download.geofabrik.de/south-america/brazil/norte-latest.osm.pbf" \
    -o "data/rondonia-latest.osm.pbf"

# Processar dados
echo "Processando dados do mapa..."
docker run -t -v "${PWD}/data:/data" osrm/osrm-backend:latest \
    osrm-extract -p /opt/car.lua /data/rondonia-latest.osm.pbf

docker run -t -v "${PWD}/data:/data" osrm/osrm-backend:latest \
    osrm-partition /data/rondonia-latest.osrm

docker run -t -v "${PWD}/data:/data" osrm/osrm-backend:latest \
    osrm-customize /data/rondonia-latest.osrm

echo ""
echo "✓ Mapa atualizado com sucesso!"
echo ""
echo "Inicie os serviços novamente: ./scripts/start.sh"
echo ""
