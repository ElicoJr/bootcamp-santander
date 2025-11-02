#!/bin/bash
# Script para validar a estrutura do projeto

echo "=========================================="
echo "  Validando Estrutura do Projeto"
echo "=========================================="
echo ""

errors=0

# Função para verificar arquivo
check_file() {
    if [ -f "$1" ]; then
        echo "✓ $1"
    else
        echo "✗ $1 - NÃO ENCONTRADO"
        ((errors++))
    fi
}

# Função para verificar diretório
check_dir() {
    if [ -d "$1" ]; then
        echo "✓ $1/"
    else
        echo "✗ $1/ - NÃO ENCONTRADO"
        ((errors++))
    fi
}

echo "Verificando diretórios..."
check_dir "api"
check_dir "scripts"
check_dir "web"
check_dir "docs"
check_dir "config"

echo ""
echo "Verificando arquivos principais..."
check_file "docker-compose.yml"
check_file "README.md"
check_file "INICIO_RAPIDO.md"
check_file ".env.example"
check_file ".gitignore"

echo ""
echo "Verificando API..."
check_file "api/app.py"
check_file "api/Dockerfile"
check_file "api/requirements.txt"

echo ""
echo "Verificando scripts..."
check_file "scripts/setup.sh"
check_file "scripts/start.sh"
check_file "scripts/stop.sh"
check_file "scripts/logs.sh"
check_file "scripts/update-map.sh"

echo ""
echo "Verificando web..."
check_file "web/index.html"

echo ""
echo "Verificando documentação..."
check_file "docs/GUIA_USO.md"
check_file "docs/API.md"

echo ""
echo "Verificando exemplos..."
check_file "exemplo_uso.py"

echo ""
echo "=========================================="
if [ $errors -eq 0 ]; then
    echo "  ✓ Estrutura Válida!"
    echo "  Todos os arquivos estão presentes."
else
    echo "  ✗ Estrutura Incompleta"
    echo "  $errors arquivo(s) faltando."
fi
echo "=========================================="
echo ""
