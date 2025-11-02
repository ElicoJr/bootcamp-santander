# Servidor VROOM + OSRM para Rondônia

Este projeto configura um servidor local completo para otimização de rotas usando VROOM e OSRM, especialmente configurado para o estado de Rondônia, Brasil.

## O que é isso?

- **OSRM (Open Source Routing Machine)**: É um sistema que calcula rotas entre pontos no mapa, como o Google Maps faz
- **VROOM**: É um otimizador que resolve problemas de roteamento de veículos (VRP), ou seja, encontra a melhor forma de distribuir entregas entre várias equipes
- **Docker**: É uma ferramenta que empacota todo o software necessário para rodar facilmente, sem precisar instalar cada coisa separadamente

## Pré-requisitos

Antes de começar, você precisa instalar:

1. **Docker Desktop** (para Windows/Mac) ou **Docker Engine** (para Linux)
   - Windows/Mac: https://www.docker.com/products/docker-desktop
   - Após instalar, abra o Docker Desktop e aguarde ele iniciar

2. **Docker Compose** (já vem incluído no Docker Desktop)

3. **Pelo menos 10 GB de espaço livre no disco** (para os mapas de Rondônia)

4. **4 GB de RAM disponível** (recomendado 8 GB)

## Estrutura do Projeto

```
vroom-osrm-rondonia/
├── docker-compose.yml          # Configuração principal dos serviços
├── data/                        # Dados dos mapas (será criado automaticamente)
├── scripts/                     # Scripts auxiliares
│   ├── preparar-mapas.sh       # Baixa e prepara os mapas
│   └── verificar-status.sh     # Verifica se os serviços estão funcionando
├── exemplos/                    # Exemplos de uso
│   ├── exemplo-simples.json    # Exemplo básico de otimização
│   └── exemplo-completo.json   # Exemplo avançado com múltiplas equipes
└── docs/                        # Documentação adicional
    └── guia-uso-api.md         # Como usar as APIs
```

## Instalação Passo a Passo

### Passo 1: Verificar se o Docker está instalado

Abra o terminal (CMD no Windows ou Terminal no Mac/Linux) e execute:

```bash
docker --version
docker-compose --version
```

Se aparecer a versão dos programas, está tudo certo. Se não, instale o Docker primeiro.

### Passo 2: Baixar e Preparar os Mapas de Rondônia

Entre na pasta do projeto:

```bash
cd vroom-osrm-rondonia
```

Execute o script de preparação (Linux/Mac):

```bash
chmod +x scripts/preparar-mapas.sh
./scripts/preparar-mapas.sh
```

No Windows, execute:

```bash
bash scripts/preparar-mapas.sh
```

Este processo pode demorar de 15 a 30 minutos dependendo da sua internet, pois vai:
1. Baixar o mapa de Rondônia (arquivo .osm.pbf)
2. Processar o mapa para o formato OSRM
3. Criar os índices necessários

### Passo 3: Iniciar os Serviços

Execute o comando:

```bash
docker-compose up -d
```

O parâmetro `-d` faz rodar em segundo plano.

Aguarde alguns minutos enquanto o Docker baixa as imagens e inicia os serviços.

### Passo 4: Verificar se está Funcionando

Execute:

```bash
./scripts/verificar-status.sh
```

Ou acesse no navegador:
- OSRM: http://localhost:5000/
- VROOM: http://localhost:3000/

Se aparecer alguma resposta JSON, está funcionando!

## Como Usar

### Teste Rápido - Calcular uma Rota

Abra o navegador e acesse (substitua as coordenadas por locais em Rondônia):

```
http://localhost:5000/route/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431?overview=full
```

Isso calcula uma rota entre dois pontos em Porto Velho.

### Otimizar Rotas de Múltiplas Equipes

Use os exemplos na pasta `exemplos/` ou veja a documentação completa em `docs/guia-uso-api.md`.

Exemplo básico usando curl:

```bash
curl -X POST http://localhost:3000 \
  -H "Content-Type: application/json" \
  -d @exemplos/exemplo-simples.json
```

## Comandos Úteis

### Parar os serviços
```bash
docker-compose stop
```

### Iniciar os serviços novamente
```bash
docker-compose start
```

### Ver logs (para diagnóstico de problemas)
```bash
docker-compose logs -f
```

### Parar e remover tudo
```bash
docker-compose down
```

### Reiniciar os serviços
```bash
docker-compose restart
```

## Solução de Problemas

### Erro: "Cannot connect to Docker daemon"
- Certifique-se de que o Docker Desktop está rodando (Windows/Mac)
- No Linux, inicie o serviço: `sudo systemctl start docker`

### Erro: "Port already in use"
- Algum programa está usando a porta 5000 ou 3000
- Edite o arquivo `docker-compose.yml` e mude as portas

### Os serviços não respondem
- Aguarde alguns minutos após o `docker-compose up`
- Verifique os logs: `docker-compose logs`
- Certifique-se de que preparou os mapas corretamente

### Mapa não foi processado corretamente
- Delete a pasta `data/` e execute `preparar-mapas.sh` novamente
- Verifique se tem espaço suficiente em disco

## Configurações Avançadas

### Usar mapas de outras regiões

Edite o arquivo `scripts/preparar-mapas.sh` e altere a URL do mapa:

```bash
# Para todo o Brasil (arquivo muito grande, +10GB)
REGION_URL="http://download.geofabrik.de/south-america/brazil-latest.osm.pbf"

# Para o Norte do Brasil (menor)
REGION_URL="http://download.geofabrik.de/south-america/brazil/norte-latest.osm.pbf"
```

### Ajustar memória e CPU

Edite o arquivo `docker-compose.yml` e ajuste:

```yaml
services:
  osrm:
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 4G
```

## Suporte e Contribuições

- Documentação OSRM: http://project-osrm.org/
- Documentação VROOM: https://github.com/VROOM-Project/vroom
- Issues e dúvidas: Abra uma issue no repositório

## Licença

Este projeto é open source. OSRM usa licença BSD, VROOM usa BSD-2-Clause.
