#!/bin/bash

# Script para baixar e preparar os mapas de Rondônia para o OSRM
# Este script faz todo o trabalho pesado de preparação dos mapas

set -e  # Parar se houver erro

echo "=========================================="
echo "Preparação de Mapas - OSRM Rondônia"
echo "=========================================="
echo ""

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Diretório onde os dados serão armazenados
DATA_DIR="./data"
mkdir -p "$DATA_DIR"

# URL do mapa de Rondônia
# Usando o GeoFabrik que é atualizado regularmente
REGION_URL="http://download.geofabrik.de/south-america/brazil/norte-latest.osm.pbf"
REGION_FILE="$DATA_DIR/norte-latest.osm.pbf"
PROCESSED_FILE="$DATA_DIR/rondonia-latest.osrm"

echo -e "${YELLOW}Passo 1/4: Verificando se o Docker está instalado...${NC}"
if ! command -v docker &> /dev/null; then
    echo -e "${RED}ERRO: Docker não está instalado!${NC}"
    echo "Por favor, instale o Docker primeiro:"
    echo "https://docs.docker.com/get-docker/"
    exit 1
fi
echo -e "${GREEN}✓ Docker encontrado!${NC}"
echo ""

echo -e "${YELLOW}Passo 2/4: Baixando o mapa da região Norte do Brasil (contém Rondônia)...${NC}"
echo "Isso pode demorar dependendo da sua conexão (arquivo ~300-500 MB)"
echo ""

if [ -f "$REGION_FILE" ]; then
    echo -e "${YELLOW}Arquivo de mapa já existe. Deseja baixar novamente? (s/n)${NC}"
    read -r response
    if [[ "$response" =~ ^([sS][iI]|[sS])$ ]]; then
        rm -f "$REGION_FILE"
        wget -O "$REGION_FILE" "$REGION_URL"
    else
        echo "Usando arquivo existente..."
    fi
else
    wget -O "$REGION_FILE" "$REGION_URL" || {
        echo -e "${RED}ERRO: Falha ao baixar o mapa!${NC}"
        echo "Verifique sua conexão com a internet e tente novamente."
        exit 1
    }
fi

echo -e "${GREEN}✓ Download concluído!${NC}"
echo ""

echo -e "${YELLOW}Passo 3/4: Extraindo e processando o mapa para OSRM...${NC}"
echo "Este processo pode demorar de 5 a 30 minutos dependendo do seu computador"
echo "Os seguintes subpassos serão executados:"
echo "  - Extração dos dados do mapa"
echo "  - Particionamento do grafo de rotas"
echo "  - Criação de índices para busca rápida"
echo ""

# Executar o processamento com Docker
docker run --rm -t \
    -v "$(pwd)/$DATA_DIR:/data" \
    ghcr.io/project-osrm/osrm-backend:latest \
    osrm-extract -p /opt/car.lua /data/norte-latest.osm.pbf || {
        echo -e "${RED}ERRO na extração!${NC}"
        exit 1
    }

echo -e "${GREEN}✓ Extração concluída!${NC}"
echo ""

echo -e "${YELLOW}Passo 4/4: Criando índices otimizados (MLD)...${NC}"

docker run --rm -t \
    -v "$(pwd)/$DATA_DIR:/data" \
    ghcr.io/project-osrm/osrm-backend:latest \
    osrm-partition /data/norte-latest.osrm || {
        echo -e "${RED}ERRO no particionamento!${NC}"
        exit 1
    }

docker run --rm -t \
    -v "$(pwd)/$DATA_DIR:/data" \
    ghcr.io/project-osrm/osrm-backend:latest \
    osrm-customize /data/norte-latest.osrm || {
        echo -e "${RED}ERRO na customização!${NC}"
        exit 1
    }

echo -e "${GREEN}✓ Processamento concluído!${NC}"
echo ""

# Renomear para rondonia para ficar mais claro
if [ ! -f "$DATA_DIR/rondonia-latest.osrm" ]; then
    echo "Criando links simbólicos com nome 'rondonia'..."
    cd "$DATA_DIR"
    for file in norte-latest.osrm*; do
        ln -sf "$file" "${file/norte/rondonia}"
    done
    cd ..
fi

echo -e "${GREEN}=========================================="
echo "✓ Preparação concluída com sucesso!"
echo "==========================================${NC}"
echo ""
echo "Próximos passos:"
echo "1. Execute: docker-compose up -d"
echo "2. Aguarde alguns minutos para os serviços iniciarem"
echo "3. Teste acessando: http://localhost:5000/"
echo ""
echo "Arquivos criados em: $DATA_DIR"
echo "Espaço usado em disco:"
du -sh "$DATA_DIR"
