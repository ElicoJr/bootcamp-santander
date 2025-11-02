#!/bin/bash
# Script para Parar o Servidor VROOM + OSRM

set -e

echo "=========================================="
echo "  Parando Servidor VROOM + OSRM"
echo "=========================================="
echo ""

# Verificar se Docker Compose está disponível
if command -v docker-compose >/dev/null 2>&1; then
    DOCKER_COMPOSE="docker-compose"
elif docker compose version >/dev/null 2>&1; then
    DOCKER_COMPOSE="docker compose"
else
    echo "❌ Docker Compose não encontrado!"
    exit 1
fi

# Parar serviços
$DOCKER_COMPOSE down

echo ""
echo "✓ Todos os serviços foram parados"
echo ""
