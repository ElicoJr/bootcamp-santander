# 🚗 Sistema de Roteirização VROOM + OSRM

Sistema completo de roteirização de serviços para múltiplas equipes e garagens usando VROOM (Vehicle Routing Open-source Optimization Machine) e OSRM (Open Source Routing Machine).

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Arquitetura](#arquitetura)
- [Pré-requisitos](#pré-requisitos)
- [Instalação](#instalação)
- [Uso](#uso)
- [API](#api)
- [Exemplos](#exemplos)
- [Troubleshooting](#troubleshooting)

## 🎯 Visão Geral

Este sistema resolve o problema de **Vehicle Routing Problem (VRP)** com múltiplas restrições:

- ✅ Múltiplas garagens (depósitos)
- ✅ Múltiplas equipes com diferentes capacidades
- ✅ Janelas de tempo para serviços
- ✅ Habilidades/skills de equipes
- ✅ Prioridades de serviços
- ✅ Otimização de rotas baseada em dados reais do OpenStreetMap

### Casos de Uso

- 🔧 Roteirização de equipes de manutenção
- 📦 Entregas e coletas
- 🚑 Serviços de emergência
- 🏠 Serviços residenciais
- 🏢 Atendimento técnico empresarial

## 🏗️ Arquitetura

```
┌─────────────────┐
│   Cliente       │
│   (Python/HTTP) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   FastAPI       │  Porta 8000
│   (API REST)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   VROOM Engine  │  Porta 3000
│   (Otimizador)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   OSRM Backend  │  Porta 5000
│   (Roteamento)  │
└─────────────────┘
```

### Componentes

1. **OSRM Backend**: Motor de roteamento que calcula distâncias e tempos reais usando dados do OpenStreetMap
2. **VROOM Engine**: Otimizador que resolve o problema VRP considerando todas as restrições
3. **FastAPI**: API REST que facilita a integração e uso do sistema

## 📦 Pré-requisitos

- Docker >= 20.10
- Docker Compose >= 2.0
- Python >= 3.8 (para executar exemplos)
- 4GB RAM mínimo
- 10GB espaço em disco (para dados OSM)

## 🚀 Instalação

### 1. Clone ou navegue até o diretório

```bash
cd vroom-osrm-routing
```

### 2. Prepare os dados do OSRM

Baixe e prepare os dados do OpenStreetMap para sua região:

```bash
cd scripts
chmod +x setup_osrm.sh
./setup_osrm.sh sao-paulo
```

**Regiões disponíveis:**
- `sao-paulo` - Estado de São Paulo
- `brazil-southeast` - Sudeste do Brasil
- `brazil` - Brasil completo (arquivo grande!)
- `rio-de-janeiro` - Estado do Rio de Janeiro

Este processo pode levar de 10 minutos a 2 horas dependendo do tamanho da região.

### 3. Inicie os serviços

```bash
cd ..
docker-compose up -d
```

### 4. Verifique se os serviços estão rodando

```bash
cd scripts
chmod +x test_services.sh
./test_services.sh
```

Você deve ver:
```
✓ OSRM está online
✓ VROOM está online
✓ API está online
✓ Roteamento OSRM funcionando
```

## 💻 Uso

### Usando a API REST

#### 1. Verificar Status

```bash
curl http://localhost:8000/health
```

#### 2. Criar um Problema de Roteirização

```python
import requests

problema = {
    "garagens": [
        {
            "id": "garagem_1",
            "nome": "Garagem Centro",
            "location": {
                "longitude": -46.6333,
                "latitude": -23.5505
            }
        }
    ],
    "equipes": [
        {
            "id": "equipe_1",
            "nome": "Equipe A",
            "garagem_id": "garagem_1",
            "vehicle_type": "car",
            "capacidade": [100],
            "skills": [1],
            "time_window": {
                "start": 480,   # 8:00 AM
                "end": 1020     # 5:00 PM
            }
        }
    ],
    "servicos": [
        {
            "id": "servico_1",
            "nome": "Manutenção",
            "location": {
                "longitude": -46.6500,
                "latitude": -23.5600
            },
            "duracao": 30,
            "demanda": [1],
            "prioridade": 50,
            "skills": [1]
        }
    ]
}

response = requests.post(
    "http://localhost:8000/roteirizar",
    json=problema
)

resultado = response.json()
print(resultado)
```

### Usando os Exemplos Prontos

#### Exemplo Básico

```bash
cd examples
pip install requests
python exemplo_basico.py
```

#### Exemplo com Múltiplas Garagens

```bash
python exemplo_multiplas_garagens.py
```

## 📚 API

### Endpoints

#### `GET /`
Informações sobre a API

#### `GET /health`
Health check da API

#### `GET /osrm/status`
Status do serviço OSRM

#### `GET /vroom/status`
Status do serviço VROOM

#### `POST /roteirizar`
Endpoint principal para roteirização

**Request Body:**
```json
{
  "garagens": [...],
  "equipes": [...],
  "servicos": [...],
  "opcoes": {}
}
```

**Response:**
```json
{
  "sucesso": true,
  "rotas": [
    {
      "equipe_id": "equipe_1",
      "equipe_nome": "Equipe A",
      "servicos": ["servico_1", "servico_2"],
      "distancia_total": 15.5,
      "tempo_total": 120,
      "geometria": "..."
    }
  ],
  "servicos_nao_atendidos": [],
  "custo_total": 15.5,
  "tempo_computacao": 0.5,
  "detalhes": {}
}
```

### Modelos de Dados

#### Garagem
```python
{
  "id": str,              # ID único
  "nome": str,            # Nome da garagem
  "location": {
    "longitude": float,   # -180 a 180
    "latitude": float     # -90 a 90
  }
}
```

#### Equipe
```python
{
  "id": str,                    # ID único
  "nome": str,                  # Nome da equipe
  "garagem_id": str,            # ID da garagem de origem
  "vehicle_type": str,          # "car", "truck", "motorcycle", "van"
  "capacidade": [int],          # Lista de capacidades
  "skills": [int],              # Lista de habilidades (IDs)
  "time_window": {              # Opcional
    "start": int,               # Minutos desde meia-noite
    "end": int
  }
}
```

#### Serviço
```python
{
  "id": str,                    # ID único
  "nome": str,                  # Nome/descrição
  "location": {
    "longitude": float,
    "latitude": float
  },
  "duracao": int,               # Duração em minutos
  "demanda": [int],             # Lista de demandas
  "prioridade": int,            # 0-100
  "skills": [int],              # Habilidades necessárias
  "time_windows": [             # Opcional
    {
      "start": int,
      "end": int
    }
  ]
}
```

### Janelas de Tempo

As janelas de tempo são especificadas em **minutos desde meia-noite**:

- `480` = 8:00 AM (8 * 60)
- `720` = 12:00 PM (12 * 60)
- `1020` = 5:00 PM (17 * 60)

### Skills (Habilidades)

Use IDs numéricos para representar habilidades:

- `1` = Elétrica
- `2` = Hidráulica
- `3` = Instalação
- `4` = Manutenção preventiva
- etc.

Uma equipe só pode atender serviços que possuem skills que ela possui.

## 📖 Exemplos

### Exemplo 1: Roteirização Simples

```python
problema = {
    "garagens": [
        {
            "id": "garagem_1",
            "nome": "Garagem Principal",
            "location": {"longitude": -46.6333, "latitude": -23.5505}
        }
    ],
    "equipes": [
        {
            "id": "equipe_1",
            "nome": "Equipe A",
            "garagem_id": "garagem_1",
            "vehicle_type": "car",
            "capacidade": [100]
        }
    ],
    "servicos": [
        {
            "id": "servico_1",
            "nome": "Serviço 1",
            "location": {"longitude": -46.6500, "latitude": -23.5600},
            "duracao": 30,
            "demanda": [1],
            "prioridade": 50
        }
    ]
}
```

### Exemplo 2: Com Janelas de Tempo

```python
servico = {
    "id": "servico_urgente",
    "nome": "Manutenção Urgente",
    "location": {"longitude": -46.6500, "latitude": -23.5600},
    "duracao": 45,
    "demanda": [1],
    "prioridade": 100,
    "time_windows": [
        {
            "start": 480,   # 8:00 AM
            "end": 600      # 10:00 AM
        }
    ]
}
```

### Exemplo 3: Com Skills

```python
equipe = {
    "id": "equipe_especializada",
    "nome": "Equipe Elétrica",
    "garagem_id": "garagem_1",
    "vehicle_type": "van",
    "capacidade": [150],
    "skills": [1, 2]  # Elétrica e Hidráulica
}

servico = {
    "id": "servico_eletrico",
    "nome": "Reparo Elétrico",
    "location": {"longitude": -46.6500, "latitude": -23.5600},
    "duracao": 60,
    "demanda": [1],
    "prioridade": 80,
    "skills": [1]  # Requer habilidade elétrica
}
```

## 🔧 Troubleshooting

### Serviços não iniciam

```bash
# Verificar logs
docker-compose logs osrm
docker-compose logs vroom
docker-compose logs api

# Reiniciar serviços
docker-compose restart
```

### OSRM retorna erro 404

Certifique-se de que os dados OSM foram preparados corretamente:

```bash
ls -lh data/
# Deve conter: map.osm.pbf, map.osrm, map.osrm.*, etc.
```

Se não existirem, execute novamente o setup:

```bash
cd scripts
./setup_osrm.sh sao-paulo
```

### Erro de memória

Se você receber erros de memória, aumente os recursos do Docker:

- Docker Desktop: Settings → Resources → Memory (mínimo 4GB)

### Portas já em uso

Se as portas 3000, 5000 ou 8000 já estiverem em uso, edite o `docker-compose.yml`:

```yaml
services:
  osrm:
    ports:
      - "5001:5000"  # Mude para porta diferente
```

### API retorna erro 503

Verifique se OSRM e VROOM estão rodando:

```bash
curl http://localhost:5000/health
curl http://localhost:3000/health
```

Se não estiverem, reinicie:

```bash
docker-compose up -d osrm vroom
```

## 📊 Performance

### Limites Recomendados

- **Serviços**: até 1000 por requisição
- **Equipes**: até 100 por requisição
- **Tempo de computação**: 30-300 segundos dependendo da complexidade

### Otimização

Para problemas grandes, ajuste as opções no `vroom-conf.yml`:

```yaml
optimization:
  threads: 8              # Mais threads = mais rápido
  exploration_level: 3    # Menor = mais rápido, mas menos otimizado
  timeout: 120            # Timeout em segundos
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

- Reportar bugs
- Sugerir melhorias
- Adicionar exemplos
- Melhorar documentação

## 📄 Licença

Este projeto usa:
- OSRM: BSD 2-Clause License
- VROOM: BSD 2-Clause License
- FastAPI: MIT License

## 🔗 Links Úteis

- [OSRM Documentation](http://project-osrm.org/)
- [VROOM Documentation](https://github.com/VROOM-Project/vroom)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [OpenStreetMap](https://www.openstreetmap.org/)

## 📞 Suporte

Para dúvidas e suporte:

1. Verifique a seção [Troubleshooting](#troubleshooting)
2. Consulte a documentação oficial dos componentes
3. Abra uma issue no repositório

---

**Desenvolvido com ❤️ para otimização de rotas**
