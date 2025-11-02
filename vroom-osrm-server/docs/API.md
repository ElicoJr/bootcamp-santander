# 📚 API Reference - VROOM + OSRM

Documentação técnica completa da API.

## Base URL

```
http://localhost:8080/api
```

## Endpoints

### 1. GET /api/status

Verifica o status de todos os serviços.

**Resposta:**
```json
{
  "timestamp": "2025-11-02T10:30:00",
  "servicos": {
    "osrm": {
      "status": "online",
      "url": "http://osrm:5000"
    },
    "vroom": {
      "status": "online",
      "url": "http://vroom:3000"
    }
  }
}
```

### 2. POST /api/rota

Calcula uma rota simples entre dois pontos.

**Request:**
```json
{
  "origem": [-8.7619, -63.9039],
  "destino": [-10.8847, -61.9511]
}
```

**Response:**
```json
{
  "sucesso": true,
  "distancia_km": 373.45,
  "tempo_minutos": 285.3,
  "geometria": {
    "type": "LineString",
    "coordinates": [[...]]
  }
}
```

### 3. POST /api/otimizar

Otimiza rotas para múltiplos veículos e entregas.

**Request:**
```json
{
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
}
```

**Response:**
```json
{
  "sucesso": true,
  "resumo": {
    "custo_total": 12345,
    "distancia_total_km": 45.6,
    "tempo_total_minutos": 78.5,
    "tempo_servico_minutos": 25.0,
    "entregas_realizadas": 5,
    "entregas_nao_atribuidas": 0
  },
  "rotas": [
    {
      "veiculo_id": 1,
      "distancia_km": 45.6,
      "tempo_minutos": 78.5,
      "paradas": [
        {
          "entrega_id": 1,
          "localizacao": [-8.7500, -63.9000],
          "chegada": 1234567890,
          "tempo_servico": 300
        }
      ]
    }
  ]
}
```

### 4. GET /api/coordenadas

Retorna coordenadas de referência em Rondônia.

**Response:**
```json
{
  "cidades": {
    "porto_velho": [-8.7619, -63.9039],
    "ji_parana": [-10.8847, -61.9511],
    "ariquemes": [-9.9133, -63.0408],
    "vilhena": [-12.7406, -60.1458],
    "cacoal": [-11.4386, -61.4472]
  },
  "formato": "As coordenadas estão no formato [latitude, longitude]"
}
```

### 5. GET /api/exemplo/simples

Retorna exemplo de requisição simples.

### 6. GET /api/exemplo/otimizacao

Retorna exemplo de requisição de otimização.

## Códigos de Status HTTP

- `200 OK`: Requisição bem-sucedida
- `400 Bad Request`: Dados inválidos
- `500 Internal Server Error`: Erro no servidor

## Limites

- Máximo de 50 veículos por requisição
- Máximo de 500 entregas por requisição
- Timeout de 30 segundos para otimização

---

Para mais detalhes, consulte o [Guia de Uso](GUIA_USO.md).
