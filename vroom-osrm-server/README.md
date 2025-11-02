# 🚗 VROOM + OSRM - Servidor de Rotas para Rondônia

Sistema completo de otimização de rotas para múltiplas equipes em Rondônia, Brasil. Desenvolvido para ser fácil de usar, mesmo sem conhecimento prévio de APIs ou Docker.

## 📋 O que é este projeto?

Este é um servidor local que combina duas tecnologias poderosas:

- **OSRM (Open Source Routing Machine)**: Calcula rotas entre pontos usando dados reais de mapas
- **VROOM (Vehicle Routing Open-source Optimization Machine)**: Otimiza rotas para múltiplos veículos e entregas

**Ideal para:** Empresas de entrega, logística, equipes de campo, serviços de transporte, etc.

## ✨ Funcionalidades

- ✅ Cálculo de rotas otimizadas em Rondônia
- ✅ Otimização para múltiplas equipes simultaneamente
- ✅ Suporte a múltiplos veículos por equipe
- ✅ Restrições de capacidade e tempo
- ✅ API REST simples em português
- ✅ Dashboard web para testes
- ✅ Scripts de instalação automatizados
- ✅ Documentação completa em português

## 🚀 Instalação Rápida

### Pré-requisitos

Você precisa ter instalado:
- **Docker** (para rodar os serviços)
- **Docker Compose** (para orquestrar os containers)

#### Instalar Docker no Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
```

Depois faça logout e login novamente.

### Instalação

1. **Clone ou baixe este projeto**

2. **Entre na pasta do projeto:**
```bash
cd vroom-osrm-server
```

3. **Execute o script de instalação:**
```bash
./scripts/setup.sh
```

Este script irá:
- Verificar se o Docker está instalado
- Baixar o mapa de Rondônia (~200MB)
- Processar os dados para o OSRM (pode demorar 5-10 minutos)
- Configurar tudo automaticamente

4. **Inicie os serviços:**
```bash
./scripts/start.sh
```

5. **Acesse o dashboard:**
Abra seu navegador em: http://localhost:8080

## 📖 Como Usar

### Dashboard Web

A forma mais fácil de usar é através do dashboard web:

1. Acesse: http://localhost:8080
2. Veja o status dos serviços
3. Teste rotas simples
4. Teste otimização de entregas

### API REST

Você pode usar a API diretamente com qualquer linguagem de programação.

#### Verificar Status
```bash
curl http://localhost:8080/api/status
```

#### Calcular Rota Simples
```bash
curl -X POST http://localhost:8080/api/rota \
  -H "Content-Type: application/json" \
  -d '{
    "origem": [-8.7619, -63.9039],
    "destino": [-10.8847, -61.9511]
  }'
```

#### Otimizar Rotas para Múltiplas Equipes
```bash
curl -X POST http://localhost:8080/api/otimizar \
  -H "Content-Type: application/json" \
  -d '{
    "veiculos": [
      {
        "id": 1,
        "inicio": [-8.7619, -63.9039],
        "fim": [-8.7619, -63.9039],
        "capacidade": [100]
      }
    ],
    "entregas": [
      {
        "id": 1,
        "localizacao": [-8.7500, -63.9000],
        "demanda": [10],
        "tempo_servico": 300
      }
    ]
  }'
```

### Coordenadas de Referência

Principais cidades de Rondônia (formato: [latitude, longitude]):

- **Porto Velho**: [-8.7619, -63.9039]
- **Ji-Paraná**: [-10.8847, -61.9511]
- **Ariquemes**: [-9.9133, -63.0408]
- **Vilhena**: [-12.7406, -60.1458]
- **Cacoal**: [-11.4386, -61.4472]

Para obter todas as coordenadas:
```bash
curl http://localhost:8080/api/coordenadas
```

## 🛠️ Scripts Disponíveis

- `./scripts/setup.sh` - Instalação inicial (executar uma vez)
- `./scripts/start.sh` - Iniciar todos os serviços
- `./scripts/stop.sh` - Parar todos os serviços
- `./scripts/logs.sh` - Ver logs dos serviços
- `./scripts/update-map.sh` - Atualizar mapa de Rondônia

## 📊 Estrutura do Projeto

```
vroom-osrm-server/
├── api/                    # API Flask
│   ├── app.py             # Código principal da API
│   ├── Dockerfile         # Container da API
│   └── requirements.txt   # Dependências Python
├── scripts/               # Scripts de automação
│   ├── setup.sh          # Instalação
│   ├── start.sh          # Iniciar serviços
│   ├── stop.sh           # Parar serviços
│   ├── logs.sh           # Ver logs
│   └── update-map.sh     # Atualizar mapa
├── web/                   # Dashboard web
│   └── index.html        # Interface web
├── data/                  # Dados do mapa (criado automaticamente)
├── docs/                  # Documentação adicional
├── docker-compose.yml     # Configuração dos serviços
└── README.md             # Este arquivo
```

## 🔧 Configuração Avançada

### Portas dos Serviços

- **8080**: API Flask + Dashboard Web
- **5000**: OSRM Backend
- **3000**: VROOM

Para alterar as portas, edite o arquivo `docker-compose.yml`.

### Variáveis de Ambiente

Copie `.env.example` para `.env` e ajuste conforme necessário:

```bash
cp .env.example .env
nano .env
```

## 🐛 Solução de Problemas

### Serviços não iniciam

1. Verifique se o Docker está rodando:
```bash
docker ps
```

2. Verifique os logs:
```bash
./scripts/logs.sh
```

### Erro "Dados OSRM não encontrados"

Execute o setup novamente:
```bash
./scripts/setup.sh
```

### Permissão negada ao executar scripts

Torne os scripts executáveis:
```bash
chmod +x scripts/*.sh
```

### Docker requer sudo

Adicione seu usuário ao grupo docker:
```bash
sudo usermod -aG docker $USER
```
Depois faça logout e login novamente.

## 📚 Documentação Adicional

- [Guia de Uso Detalhado](docs/GUIA_USO.md)
- [Exemplos de Código](docs/EXEMPLOS.md)
- [API Reference](docs/API.md)

## 🤝 Suporte

Para dúvidas ou problemas:

1. Verifique a documentação em `docs/`
2. Veja os logs: `./scripts/logs.sh`
3. Verifique o status: http://localhost:8080/api/status

## 📝 Licença

Este projeto usa componentes open-source:
- OSRM: BSD License
- VROOM: BSD License
- Flask: BSD License

## 🎯 Próximos Passos

Depois de instalar e testar:

1. Leia o [Guia de Uso Detalhado](docs/GUIA_USO.md)
2. Veja os [Exemplos de Código](docs/EXEMPLOS.md)
3. Integre com seu sistema existente
4. Configure múltiplas equipes
5. Personalize conforme suas necessidades

---

**Desenvolvido para facilitar a otimização de rotas em Rondônia, Brasil** 🇧🇷
