# 🚀 Início Rápido - VROOM + OSRM

Guia para começar a usar em **5 minutos**!

## Passo 1: Instalar Docker

### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
```

Depois faça **logout e login** novamente.

### Verificar instalação
```bash
docker --version
docker-compose --version
```

## Passo 2: Configurar o Servidor

```bash
cd vroom-osrm-server
./scripts/setup.sh
```

⏱️ **Tempo estimado:** 10-15 minutos (download e processamento do mapa)

## Passo 3: Iniciar os Serviços

```bash
./scripts/start.sh
```

⏱️ **Tempo:** ~30 segundos

## Passo 4: Testar

### Opção 1: Dashboard Web
Abra no navegador: http://localhost:8080

### Opção 2: Linha de Comando
```bash
curl http://localhost:8080/api/status
```

### Opção 3: Script Python
```bash
python3 exemplo_uso.py
```

## Pronto! 🎉

Agora você pode:
- ✅ Calcular rotas
- ✅ Otimizar entregas
- ✅ Gerenciar múltiplas equipes

## Comandos Úteis

```bash
# Iniciar serviços
./scripts/start.sh

# Parar serviços
./scripts/stop.sh

# Ver logs
./scripts/logs.sh

# Atualizar mapa
./scripts/update-map.sh
```

## Próximos Passos

1. Leia o [README.md](README.md) completo
2. Veja o [Guia de Uso](docs/GUIA_USO.md)
3. Teste com seus dados reais

## Problemas?

### Serviços não iniciam
```bash
# Ver logs
./scripts/logs.sh

# Reiniciar
./scripts/stop.sh
./scripts/start.sh
```

### Permissão negada
```bash
sudo usermod -aG docker $USER
# Faça logout e login
```

### Dados não encontrados
```bash
./scripts/setup.sh
```

---

**Precisa de ajuda?** Consulte a documentação completa em [docs/](docs/)
