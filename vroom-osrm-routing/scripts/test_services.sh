#!/bin/bash

# Script para testar os serviços OSRM, VROOM e API

set -e

# Cores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${GREEN}=== Testando Serviços ===${NC}"

# Testar OSRM
echo -e "\n${YELLOW}Testando OSRM...${NC}"
if curl -s http://localhost:5000/health > /dev/null; then
    echo -e "${GREEN}✓ OSRM está online${NC}"
else
    echo -e "${RED}✗ OSRM está offline${NC}"
fi

# Testar VROOM
echo -e "\n${YELLOW}Testando VROOM...${NC}"
if curl -s http://localhost:3000/health > /dev/null; then
    echo -e "${GREEN}✓ VROOM está online${NC}"
else
    echo -e "${RED}✗ VROOM está offline${NC}"
fi

# Testar API
echo -e "\n${YELLOW}Testando API...${NC}"
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✓ API está online${NC}"
else
    echo -e "${RED}✗ API está offline${NC}"
fi

# Testar rota OSRM
echo -e "\n${YELLOW}Testando rota OSRM (São Paulo -> Campinas)...${NC}"
ROUTE=$(curl -s "http://localhost:5000/route/v1/driving/-46.6333,-23.5505;-47.0608,-22.9099?overview=false")
if echo "$ROUTE" | grep -q "Ok"; then
    echo -e "${GREEN}✓ Roteamento OSRM funcionando${NC}"
else
    echo -e "${RED}✗ Erro no roteamento OSRM${NC}"
fi

echo -e "\n${GREEN}=== Testes concluídos ===${NC}"
