#!/bin/bash
# Script para Visualizar Logs dos Serviços

# Verificar se Docker Compose está disponível
if command -v docker-compose >/dev/null 2>&1; then
    DOCKER_COMPOSE="docker-compose"
elif docker compose version >/dev/null 2>&1; then
    DOCKER_COMPOSE="docker compose"
else
    echo "❌ Docker Compose não encontrado!"
    exit 1
fi

# Mostrar logs
$DOCKER_COMPOSE logs -f
