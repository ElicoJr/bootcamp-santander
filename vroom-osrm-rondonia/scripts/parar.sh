#!/bin/bash

# Script para parar os serviços VROOM + OSRM

echo "=========================================="
echo "Parando VROOM + OSRM"
echo "=========================================="
echo ""

# Cores
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${YELLOW}Parando containers...${NC}"
docker-compose stop

echo ""
echo -e "${GREEN}✓ Serviços parados!${NC}"
echo ""
echo "Para iniciar novamente: ./scripts/iniciar.sh"
echo "Para remover completamente: docker-compose down"
echo ""
