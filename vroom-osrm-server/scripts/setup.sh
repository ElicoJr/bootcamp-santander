#!/bin/bash
# Script de Instalação e Configuração do Servidor VROOM + OSRM para Rondônia
# Este script automatiza todo o processo de instalação

set -e

echo "=========================================="
echo "  VROOM + OSRM - Servidor de Rotas"
echo "  Configuração para Rondônia, Brasil"
echo "=========================================="
echo ""

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Função para verificar se um comando existe
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Verificar Docker
echo -e "${YELLOW}[1/6] Verificando Docker...${NC}"
if ! command_exists docker; then
    echo -e "${RED}❌ Docker não está instalado!${NC}"
    echo ""
    echo "Por favor, instale o Docker primeiro:"
    echo "  Ubuntu/Debian: sudo apt-get install docker.io docker-compose"
    echo "  Fedora: sudo dnf install docker docker-compose"
    echo "  Ou visite: https://docs.docker.com/get-docker/"
    exit 1
fi

if ! command_exists docker-compose && ! docker compose version >/dev/null 2>&1; then
    echo -e "${RED}❌ Docker Compose não está instalado!${NC}"
    echo ""
    echo "Por favor, instale o Docker Compose:"
    echo "  sudo apt-get install docker-compose"
    exit 1
fi

echo -e "${GREEN}✓ Docker instalado${NC}"

# Verificar se o usuário pode executar Docker
echo -e "${YELLOW}[2/6] Verificando permissões do Docker...${NC}"
if ! docker ps >/dev/null 2>&1; then
    echo -e "${YELLOW}⚠ Você precisa de permissões para executar Docker${NC}"
    echo "Execute: sudo usermod -aG docker $USER"
    echo "Depois faça logout e login novamente"
    echo ""
    echo "Por enquanto, você pode executar com sudo:"
    echo "  sudo ./scripts/setup.sh"
    exit 1
fi
echo -e "${GREEN}✓ Permissões OK${NC}"

# Criar diretório de dados
echo -e "${YELLOW}[3/6] Criando diretórios...${NC}"
mkdir -p data
echo -e "${GREEN}✓ Diretórios criados${NC}"

# Baixar mapa de Rondônia
echo -e "${YELLOW}[4/6] Baixando mapa de Rondônia...${NC}"
if [ -f "data/rondonia-latest.osm.pbf" ]; then
    echo -e "${GREEN}✓ Mapa já existe, pulando download${NC}"
else
    echo "Baixando de Geofabrik... (pode demorar alguns minutos)"
    curl -L "https://download.geofabrik.de/south-america/brazil/norte-latest.osm.pbf" \
        -o "data/rondonia-latest.osm.pbf"
    echo -e "${GREEN}✓ Mapa baixado com sucesso${NC}"
fi

# Processar dados OSRM
echo -e "${YELLOW}[5/6] Processando dados do mapa para OSRM...${NC}"
if [ -f "data/rondonia-latest.osrm" ]; then
    echo -e "${GREEN}✓ Dados OSRM já processados${NC}"
else
    echo "Extraindo dados... (pode demorar 5-10 minutos)"
    docker run -t -v "${PWD}/data:/data" osrm/osrm-backend:latest \
        osrm-extract -p /opt/car.lua /data/rondonia-latest.osm.pbf
    
    echo "Particionando dados..."
    docker run -t -v "${PWD}/data:/data" osrm/osrm-backend:latest \
        osrm-partition /data/rondonia-latest.osrm
    
    echo "Customizando dados..."
    docker run -t -v "${PWD}/data:/data" osrm/osrm-backend:latest \
        osrm-customize /data/rondonia-latest.osrm
    
    echo -e "${GREEN}✓ Dados OSRM processados com sucesso${NC}"
fi

# Criar arquivo .env
echo -e "${YELLOW}[6/6] Criando arquivo de configuração...${NC}"
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ Arquivo .env criado${NC}"
else
    echo -e "${GREEN}✓ Arquivo .env já existe${NC}"
fi

echo ""
echo -e "${GREEN}=========================================="
echo "  ✓ Instalação Concluída com Sucesso!"
echo "==========================================${NC}"
echo ""
echo "Próximos passos:"
echo "  1. Inicie os serviços: ./scripts/start.sh"
echo "  2. Acesse o dashboard: http://localhost:8080"
echo "  3. Leia a documentação: docs/GUIA_USO.md"
echo ""
