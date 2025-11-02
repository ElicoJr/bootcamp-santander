# 🚀 Guia Rápido de Início

## Passos para Começar

### 1️⃣ Preparar Dados do OSRM

```bash
cd vroom-osrm-routing/scripts
chmod +x setup_osrm.sh
./setup_osrm.sh sao-paulo
```

⏱️ Este processo leva ~15-30 minutos

### 2️⃣ Iniciar os Serviços

```bash
cd ..
docker-compose up -d
```

### 3️⃣ Verificar Status

```bash
cd scripts
chmod +x test_services.sh
./test_services.sh
```

### 4️⃣ Executar Exemplo

```bash
cd ../examples
pip install requests
python exemplo_basico.py
```

## 📝 Estrutura do Projeto

```
vroom-osrm-routing/
├── api/                    # API FastAPI
│   ├── main.py            # Endpoints principais
│   ├── models.py          # Modelos de dados
│   ├── Dockerfile         # Container da API
│   └── requirements.txt   # Dependências Python
├── scripts/               # Scripts utilitários
│   ├── setup_osrm.sh     # Setup de dados OSM
│   └── test_services.sh  # Teste de serviços
├── examples/              # Exemplos de uso
│   ├── exemplo_basico.py
│   └── exemplo_multiplas_garagens.py
├── data/                  # Dados OSM (gerado)
├── docker-compose.yml     # Orquestração
├── vroom-conf.yml        # Config VROOM
└── README.md             # Documentação completa
```

## 🎯 Exemplo Mínimo

```python
import requests

problema = {
    "garagens": [{
        "id": "g1",
        "nome": "Garagem Centro",
        "location": {"longitude": -46.6333, "latitude": -23.5505}
    }],
    "equipes": [{
        "id": "e1",
        "nome": "Equipe A",
        "garagem_id": "g1",
        "vehicle_type": "car",
        "capacidade": [100]
    }],
    "servicos": [{
        "id": "s1",
        "nome": "Serviço 1",
        "location": {"longitude": -46.6500, "latitude": -23.5600},
        "duracao": 30,
        "demanda": [1],
        "prioridade": 50
    }]
}

response = requests.post("http://localhost:8000/roteirizar", json=problema)
print(response.json())
```

## 🔧 Comandos Úteis

### Parar serviços
```bash
docker-compose down
```

### Ver logs
```bash
docker-compose logs -f api
docker-compose logs -f vroom
docker-compose logs -f osrm
```

### Reiniciar serviços
```bash
docker-compose restart
```

### Remover tudo
```bash
docker-compose down -v
```

## ❓ Problemas Comuns

### Porta já em uso
Edite `docker-compose.yml` e mude as portas

### Sem dados OSM
Execute novamente `./setup_osrm.sh sao-paulo`

### Serviço offline
```bash
docker-compose restart
docker-compose logs
```

## 📚 Próximos Passos

1. Leia o [README.md](README.md) completo
2. Explore os exemplos em `examples/`
3. Customize para seu caso de uso
4. Ajuste configurações em `vroom-conf.yml`

---

**Dúvidas?** Consulte o README.md completo!
