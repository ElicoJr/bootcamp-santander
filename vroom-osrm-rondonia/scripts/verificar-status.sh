#!/bin/bash

# Script para verificar o status dos serviços OSRM e VROOM

echo "=========================================="
echo "Verificação de Status - VROOM + OSRM"
echo "=========================================="
echo ""

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Verificar containers Docker
echo -e "${YELLOW}Verificando containers Docker...${NC}"
echo ""

if ! docker ps &> /dev/null; then
    echo -e "${RED}ERRO: Não foi possível conectar ao Docker${NC}"
    echo "Certifique-se de que o Docker está rodando"
    exit 1
fi

OSRM_RUNNING=$(docker ps --filter "name=osrm-rondonia" --format "{{.Names}}" | grep -c "osrm-rondonia" || true)
VROOM_RUNNING=$(docker ps --filter "name=vroom-rondonia" --format "{{.Names}}" | grep -c "vroom-rondonia" || true)

if [ "$OSRM_RUNNING" -eq 1 ]; then
    echo -e "${GREEN}✓ Container OSRM está rodando${NC}"
else
    echo -e "${RED}✗ Container OSRM NÃO está rodando${NC}"
fi

if [ "$VROOM_RUNNING" -eq 1 ]; then
    echo -e "${GREEN}✓ Container VROOM está rodando${NC}"
else
    echo -e "${RED}✗ Container VROOM NÃO está rodando${NC}"
fi

echo ""

# Verificar serviço OSRM
echo -e "${YELLOW}Testando API do OSRM (http://localhost:5000)...${NC}"

if command -v curl &> /dev/null; then
    OSRM_RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:5000/ || echo "000")

    if [ "$OSRM_RESPONSE" = "200" ] || [ "$OSRM_RESPONSE" = "400" ]; then
        echo -e "${GREEN}✓ OSRM está respondendo (HTTP $OSRM_RESPONSE)${NC}"

        # Teste de rota em Porto Velho
        echo "  Testando cálculo de rota em Porto Velho..."
        ROUTE_TEST=$(curl -s "http://localhost:5000/route/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431" | grep -o '"code":"Ok"' || echo "")

        if [ -n "$ROUTE_TEST" ]; then
            echo -e "${GREEN}  ✓ Cálculo de rota funcionando!${NC}"
        else
            echo -e "${YELLOW}  ⚠ OSRM respondendo mas rota pode não estar funcionando${NC}"
        fi
    else
        echo -e "${RED}✗ OSRM NÃO está respondendo (HTTP $OSRM_RESPONSE)${NC}"
    fi
else
    echo -e "${YELLOW}⚠ curl não instalado, não foi possível testar${NC}"
fi

echo ""

# Verificar serviço VROOM
echo -e "${YELLOW}Testando API do VROOM (http://localhost:3000)...${NC}"

if command -v curl &> /dev/null; then
    # VROOM pode retornar 405 para GET na raiz, o que é normal
    VROOM_RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:3000/health 2>/dev/null || echo "000")

    if [ "$VROOM_RESPONSE" = "200" ] || [ "$VROOM_RESPONSE" = "404" ] || [ "$VROOM_RESPONSE" = "405" ]; then
        echo -e "${GREEN}✓ VROOM está respondendo (HTTP $VROOM_RESPONSE)${NC}"
    else
        echo -e "${RED}✗ VROOM NÃO está respondendo (HTTP $VROOM_RESPONSE)${NC}"
    fi
else
    echo -e "${YELLOW}⚠ curl não instalado, não foi possível testar${NC}"
fi

echo ""

# Mostrar logs recentes se houver erros
if [ "$OSRM_RUNNING" -eq 0 ] || [ "$VROOM_RUNNING" -eq 0 ]; then
    echo -e "${YELLOW}Mostrando logs recentes para diagnóstico:${NC}"
    echo ""
    docker-compose logs --tail=20
fi

echo ""
echo "=========================================="

# Status final
if [ "$OSRM_RUNNING" -eq 1 ] && [ "$VROOM_RUNNING" -eq 1 ]; then
    echo -e "${GREEN}Status: TUDO FUNCIONANDO ✓${NC}"
    echo ""
    echo "Você pode acessar:"
    echo "  - OSRM: http://localhost:5000/"
    echo "  - VROOM: http://localhost:3000/"
    echo ""
    echo "Para testar uma rota, acesse:"
    echo "  http://localhost:5000/route/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431"
else
    echo -e "${RED}Status: PROBLEMAS DETECTADOS ✗${NC}"
    echo ""
    echo "Tente:"
    echo "  1. docker-compose restart"
    echo "  2. docker-compose logs -f (para ver logs em tempo real)"
    echo "  3. Verifique se os mapas foram processados em ./data/"
fi

echo "=========================================="
