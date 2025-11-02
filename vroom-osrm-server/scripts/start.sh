#!/bin/bash
# Script para Iniciar o Servidor VROOM + OSRM

set -e

echo "=========================================="
echo "  Iniciando Servidor VROOM + OSRM"
echo "=========================================="
echo ""

# Verificar se os dados existem
if [ ! -f "data/rondonia-latest.osrm" ]; then
    echo "❌ Dados OSRM não encontrados!"
    echo "Execute primeiro: ./scripts/setup.sh"
    exit 1
fi

# Verificar se Docker Compose está disponível
if command -v docker-compose >/dev/null 2>&1; then
    DOCKER_COMPOSE="docker-compose"
elif docker compose version >/dev/null 2>&1; then
    DOCKER_COMPOSE="docker compose"
else
    echo "❌ Docker Compose não encontrado!"
    exit 1
fi

# Iniciar serviços
echo "Iniciando containers..."
$DOCKER_COMPOSE up -d

echo ""
echo "Aguardando serviços iniciarem..."
sleep 5

# Verificar status
echo ""
echo "Status dos serviços:"
$DOCKER_COMPOSE ps

echo ""
echo "=========================================="
echo "  ✓ Servidor Iniciado com Sucesso!"
echo "=========================================="
echo ""
echo "Serviços disponíveis:"
echo "  • Dashboard Web: http://localhost:8080"
echo "  • API Flask: http://localhost:8080/api/status"
echo "  • OSRM: http://localhost:5000"
echo "  • VROOM: http://localhost:3000"
echo ""
echo "Para ver os logs: ./scripts/logs.sh"
echo "Para parar: ./scripts/stop.sh"
echo ""
