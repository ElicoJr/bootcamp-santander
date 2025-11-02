#!/bin/bash

# Script simplificado para iniciar o servidor VROOM + OSRM

set -e

echo "=========================================="
echo "Iniciando VROOM + OSRM para Rondônia"
echo "=========================================="
echo ""

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Verificar se o Docker está rodando
echo -e "${YELLOW}Verificando Docker...${NC}"
if ! docker info &> /dev/null; then
    echo -e "${RED}ERRO: Docker não está rodando!${NC}"
    echo ""
    echo "Por favor, inicie o Docker Desktop (Windows/Mac) ou o serviço Docker (Linux)"
    exit 1
fi
echo -e "${GREEN}✓ Docker está rodando${NC}"
echo ""

# Verificar se os mapas foram processados
echo -e "${YELLOW}Verificando mapas...${NC}"
if [ ! -f "./data/rondonia-latest.osrm" ] && [ ! -f "./data/norte-latest.osrm" ]; then
    echo -e "${RED}ERRO: Mapas não foram processados!${NC}"
    echo ""
    echo "Execute primeiro: ./scripts/preparar-mapas.sh"
    exit 1
fi
echo -e "${GREEN}✓ Mapas encontrados${NC}"
echo ""

# Parar containers existentes se houver
echo -e "${YELLOW}Parando containers existentes (se houver)...${NC}"
docker-compose down 2>/dev/null || true
echo ""

# Iniciar serviços
echo -e "${YELLOW}Iniciando serviços...${NC}"
echo "Isso pode demorar alguns minutos na primeira vez (download de imagens)"
echo ""

docker-compose up -d

echo ""
echo -e "${GREEN}✓ Serviços iniciados!${NC}"
echo ""

# Aguardar serviços ficarem prontos
echo -e "${YELLOW}Aguardando serviços ficarem prontos...${NC}"
echo "Isso pode levar 1-2 minutos..."
echo ""

MAX_WAIT=120
WAITED=0

while [ $WAITED -lt $MAX_WAIT ]; do
    # Verificar OSRM
    OSRM_OK=0
    if curl -s http://localhost:5000/ &> /dev/null; then
        OSRM_OK=1
    fi

    # Verificar VROOM
    VROOM_OK=0
    if curl -s http://localhost:3000/ &> /dev/null; then
        VROOM_OK=1
    fi

    if [ $OSRM_OK -eq 1 ] && [ $VROOM_OK -eq 1 ]; then
        break
    fi

    echo -n "."
    sleep 2
    WAITED=$((WAITED + 2))
done

echo ""
echo ""

# Verificar status final
./scripts/verificar-status.sh

echo ""
echo -e "${BLUE}=========================================="
echo "Servidor VROOM + OSRM está pronto!"
echo "==========================================${NC}"
echo ""
echo "Acesse:"
echo "  - OSRM: http://localhost:5000/"
echo "  - VROOM: http://localhost:3000/"
echo ""
echo "Exemplos de uso:"
echo "  - Ver exemplos: ls exemplos/"
echo "  - Testar: curl -X POST http://localhost:3000 -H 'Content-Type: application/json' -d @exemplos/exemplo-simples.json"
echo ""
echo "Comandos úteis:"
echo "  - Ver logs: docker-compose logs -f"
echo "  - Parar: docker-compose stop"
echo "  - Reiniciar: docker-compose restart"
echo ""
