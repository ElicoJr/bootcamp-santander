#!/bin/bash

# Script para configurar OSRM com dados do OpenStreetMap
# Este script baixa dados OSM e prepara para uso com OSRM

set -e

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}=== Setup OSRM ===${NC}"

# Diretório de dados
DATA_DIR="../data"
mkdir -p "$DATA_DIR"

# Função para mostrar uso
show_usage() {
    echo "Uso: $0 [região]"
    echo ""
    echo "Regiões disponíveis:"
    echo "  brazil-southeast  - Sudeste do Brasil (São Paulo, Rio, etc)"
    echo "  brazil            - Brasil completo (arquivo grande!)"
    echo "  sao-paulo         - Estado de São Paulo"
    echo "  rio-de-janeiro    - Estado do Rio de Janeiro"
    echo ""
    echo "Exemplo: $0 sao-paulo"
    exit 1
}

# Verificar argumento
if [ $# -eq 0 ]; then
    show_usage
fi

REGION=$1

# URLs dos mapas OSM
declare -A OSM_URLS=(
    ["brazil-southeast"]="https://download.geofabrik.de/south-america/brazil/sudeste-latest.osm.pbf"
    ["brazil"]="https://download.geofabrik.de/south-america/brazil-latest.osm.pbf"
    ["sao-paulo"]="https://download.geofabrik.de/south-america/brazil/sudeste-latest.osm.pbf"
    ["rio-de-janeiro"]="https://download.geofabrik.de/south-america/brazil/sudeste-latest.osm.pbf"
)

# Verificar se região é válida
if [ -z "${OSM_URLS[$REGION]}" ]; then
    echo -e "${RED}Erro: Região '$REGION' não encontrada${NC}"
    show_usage
fi

OSM_URL="${OSM_URLS[$REGION]}"
OSM_FILE="$DATA_DIR/map.osm.pbf"

echo -e "${YELLOW}Região selecionada: $REGION${NC}"
echo -e "${YELLOW}URL: $OSM_URL${NC}"

# Baixar arquivo OSM
if [ -f "$OSM_FILE" ]; then
    echo -e "${YELLOW}Arquivo OSM já existe. Deseja baixar novamente? (s/N)${NC}"
    read -r response
    if [[ "$response" =~ ^([sS][iI]?[mM]?|[yY][eE]?[sS]?)$ ]]; then
        echo -e "${GREEN}Baixando dados OSM...${NC}"
        wget -O "$OSM_FILE" "$OSM_URL"
    else
        echo -e "${YELLOW}Usando arquivo existente${NC}"
    fi
else
    echo -e "${GREEN}Baixando dados OSM...${NC}"
    wget -O "$OSM_FILE" "$OSM_URL"
fi

# Verificar se Docker está instalado
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Erro: Docker não está instalado${NC}"
    exit 1
fi

echo -e "${GREEN}Extraindo dados OSM...${NC}"
docker run -t -v "$PWD/$DATA_DIR:/data" osrm/osrm-backend osrm-extract -p /opt/car.lua /data/map.osm.pbf

echo -e "${GREEN}Particionando grafo...${NC}"
docker run -t -v "$PWD/$DATA_DIR:/data" osrm/osrm-backend osrm-partition /data/map.osrm

echo -e "${GREEN}Customizando grafo...${NC}"
docker run -t -v "$PWD/$DATA_DIR:/data" osrm/osrm-backend osrm-customize /data/map.osrm

echo -e "${GREEN}=== Setup concluído com sucesso! ===${NC}"
echo -e "${YELLOW}Agora você pode iniciar os serviços com:${NC}"
echo -e "${YELLOW}  docker-compose up -d${NC}"
