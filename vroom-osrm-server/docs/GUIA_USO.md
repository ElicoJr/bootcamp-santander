# 📖 Guia de Uso Detalhado - VROOM + OSRM

Este guia explica como usar o servidor de rotas passo a passo, mesmo sem conhecimento técnico.

## 📑 Índice

1. [Conceitos Básicos](#conceitos-básicos)
2. [Usando o Dashboard Web](#usando-o-dashboard-web)
3. [Usando a API](#usando-a-api)
4. [Casos de Uso Práticos](#casos-de-uso-práticos)
5. [Integração com Sistemas](#integração-com-sistemas)

## Conceitos Básicos

### O que é uma Rota?

Uma **rota** é o caminho entre dois pontos. O OSRM calcula a melhor rota considerando:
- Distância
- Tempo estimado
- Tipo de via (rua, avenida, rodovia)
- Sentido das vias

### O que é Otimização de Rotas?

**Otimização** é quando você tem:
- Múltiplos veículos (equipes)
- Múltiplas entregas/visitas
- Restrições (capacidade, tempo)

O VROOM calcula a melhor forma de distribuir as entregas entre os veículos para:
- Minimizar distância total
- Minimizar tempo total
- Respeitar capacidades
- Respeitar janelas de tempo

### Coordenadas

Coordenadas são números que representam uma localização no mapa:
- **Latitude**: posição Norte/Sul (exemplo: -8.7619)
- **Longitude**: posição Leste/Oeste (exemplo: -63.9039)

**Formato usado**: `[latitude, longitude]`

**Como obter coordenadas?**
- Google Maps: clique com botão direito → "O que há aqui?"
- Aplicativo de mapas no celular
- GPS

## Usando o Dashboard Web

### 1. Acessar o Dashboard

Abra seu navegador e acesse:
```
http://localhost:8080
```

### 2. Verificar Status

Na primeira seção, você verá o status dos serviços:
- 🟢 **Verde (Online)**: Serviço funcionando
- 🔴 **Vermelho (Offline)**: Serviço com problema

### 3. Testar Rota Simples

1. Clique em "Testar Rota"
2. Aguarde o resultado
3. Você verá:
   - Distância em km
   - Tempo estimado em minutos
   - Geometria da rota (coordenadas do caminho)

### 4. Testar Otimização

1. Clique em "Testar Otimização"
2. Aguarde o resultado (pode demorar alguns segundos)
3. Você verá:
   - Resumo geral (distância total, tempo total)
   - Rotas de cada veículo
   - Paradas de cada veículo
   - Entregas não atribuídas (se houver)

## Usando a API

### Ferramentas para Testar

#### 1. Navegador (para GET)
Simplesmente cole a URL no navegador:
```
http://localhost:8080/api/status
```

#### 2. cURL (linha de comando)
```bash
curl http://localhost:8080/api/status
```

#### 3. Python
```python
import requests

response = requests.get('http://localhost:8080/api/status')
print(response.json())
```

#### 4. Postman / Insomnia
Ferramentas gráficas para testar APIs.

### Endpoints Disponíveis

#### 1. Verificar Status
```
GET http://localhost:8080/api/status
```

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

#### 2. Calcular Rota Simples
```
POST http://localhost:8080/api/rota
Content-Type: application/json

{
  "origem": [-8.7619, -63.9039],
  "destino": [-10.8847, -61.9511]
}
```

**Resposta:**
```json
{
  "sucesso": true,
  "distancia_km": 373.45,
  "tempo_minutos": 285.3,
  "geometria": {
    "type": "LineString",
    "coordinates": [...]
  }
}
```

#### 3. Otimizar Rotas
```
POST http://localhost:8080/api/otimizar
Content-Type: application/json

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

**Resposta:**
```json
{
  "sucesso": true,
  "resumo": {
    "custo_total": 12345,
    "distancia_total_km": 45.6,
    "tempo_total_minutos": 78.5,
    "entregas_realizadas": 5,
    "entregas_nao_atribuidas": 0
  },
  "rotas": [
    {
      "veiculo_id": 1,
      "distancia_km": 45.6,
      "tempo_minutos": 78.5,
      "paradas": [...]
    }
  ]
}
```

#### 4. Coordenadas de Referência
```
GET http://localhost:8080/api/coordenadas
```

#### 5. Exemplos
```
GET http://localhost:8080/api/exemplo/simples
GET http://localhost:8080/api/exemplo/otimizacao
```

## Casos de Uso Práticos

### Caso 1: Empresa de Entregas

**Cenário:** Você tem 3 entregadores e 15 entregas para fazer hoje.

**Solução:**
```json
{
  "veiculos": [
    {
      "id": 1,
      "inicio": [-8.7619, -63.9039],
      "fim": [-8.7619, -63.9039],
      "capacidade": [50]
    },
    {
      "id": 2,
      "inicio": [-8.7619, -63.9039],
      "fim": [-8.7619, -63.9039],
      "capacidade": [50]
    },
    {
      "id": 3,
      "inicio": [-8.7619, -63.9039],
      "fim": [-8.7619, -63.9039],
      "capacidade": [50]
    }
  ],
  "entregas": [
    {"id": 1, "localizacao": [-8.7500, -63.9000], "demanda": [5], "tempo_servico": 300},
    {"id": 2, "localizacao": [-8.7600, -63.8900], "demanda": [8], "tempo_servico": 300},
    ...
  ]
}
```

### Caso 2: Equipes de Manutenção

**Cenário:** 2 equipes técnicas precisam visitar 10 clientes.

**Diferenças:**
- Cada visita tem um tempo de serviço diferente
- Equipes começam em locais diferentes

```json
{
  "veiculos": [
    {
      "id": 1,
      "inicio": [-8.7619, -63.9039],
      "fim": [-8.7619, -63.9039],
      "capacidade": [100]
    },
    {
      "id": 2,
      "inicio": [-10.8847, -61.9511],
      "fim": [-10.8847, -61.9511],
      "capacidade": [100]
    }
  ],
  "entregas": [
    {"id": 1, "localizacao": [-8.7500, -63.9000], "demanda": [1], "tempo_servico": 1800},
    {"id": 2, "localizacao": [-8.7600, -63.8900], "demanda": [1], "tempo_servico": 3600},
    ...
  ]
}
```

### Caso 3: Rota Simples

**Cenário:** Apenas calcular a melhor rota entre dois pontos.

```bash
curl -X POST http://localhost:8080/api/rota \
  -H "Content-Type: application/json" \
  -d '{
    "origem": [-8.7619, -63.9039],
    "destino": [-10.8847, -61.9511]
  }'
```

## Integração com Sistemas

### Python

```python
import requests
import json

# URL base da API
BASE_URL = "http://localhost:8080/api"

def calcular_rota(origem, destino):
    """Calcula rota entre dois pontos"""
    response = requests.post(
        f"{BASE_URL}/rota",
        json={
            "origem": origem,
            "destino": destino
        }
    )
    return response.json()

def otimizar_entregas(veiculos, entregas):
    """Otimiza rotas para múltiplos veículos"""
    response = requests.post(
        f"{BASE_URL}/otimizar",
        json={
            "veiculos": veiculos,
            "entregas": entregas
        }
    )
    return response.json()

# Exemplo de uso
if __name__ == "__main__":
    # Rota simples
    resultado = calcular_rota(
        origem=[-8.7619, -63.9039],
        destino=[-10.8847, -61.9511]
    )
    print(f"Distância: {resultado['distancia_km']} km")
    print(f"Tempo: {resultado['tempo_minutos']} minutos")
    
    # Otimização
    veiculos = [
        {
            "id": 1,
            "inicio": [-8.7619, -63.9039],
            "fim": [-8.7619, -63.9039],
            "capacidade": [100]
        }
    ]
    
    entregas = [
        {"id": 1, "localizacao": [-8.7500, -63.9000], "demanda": [10], "tempo_servico": 300},
        {"id": 2, "localizacao": [-8.7600, -63.8900], "demanda": [15], "tempo_servico": 300}
    ]
    
    resultado = otimizar_entregas(veiculos, entregas)
    print(f"Distância total: {resultado['resumo']['distancia_total_km']} km")
```

### JavaScript / Node.js

```javascript
const axios = require('axios');

const BASE_URL = 'http://localhost:8080/api';

async function calcularRota(origem, destino) {
    const response = await axios.post(`${BASE_URL}/rota`, {
        origem: origem,
        destino: destino
    });
    return response.data;
}

async function otimizarEntregas(veiculos, entregas) {
    const response = await axios.post(`${BASE_URL}/otimizar`, {
        veiculos: veiculos,
        entregas: entregas
    });
    return response.data;
}

// Exemplo de uso
(async () => {
    // Rota simples
    const resultado = await calcularRota(
        [-8.7619, -63.9039],
        [-10.8847, -61.9511]
    );
    console.log(`Distância: ${resultado.distancia_km} km`);
    console.log(`Tempo: ${resultado.tempo_minutos} minutos`);
})();
```

### PHP

```php
<?php

function calcularRota($origem, $destino) {
    $url = 'http://localhost:8080/api/rota';
    $data = [
        'origem' => $origem,
        'destino' => $destino
    ];
    
    $options = [
        'http' => [
            'header'  => "Content-type: application/json\r\n",
            'method'  => 'POST',
            'content' => json_encode($data)
        ]
    ];
    
    $context  = stream_context_create($options);
    $result = file_get_contents($url, false, $context);
    
    return json_decode($result, true);
}

// Exemplo de uso
$resultado = calcularRota(
    [-8.7619, -63.9039],
    [-10.8847, -61.9511]
);

echo "Distância: " . $resultado['distancia_km'] . " km\n";
echo "Tempo: " . $resultado['tempo_minutos'] . " minutos\n";
?>
```

## Dicas e Boas Práticas

### 1. Coordenadas Precisas
- Use coordenadas com pelo menos 4 casas decimais
- Verifique se as coordenadas estão dentro de Rondônia
- Formato correto: `[latitude, longitude]`

### 2. Capacidade dos Veículos
- Use a mesma unidade para capacidade e demanda
- Exemplo: se capacidade é em kg, demanda também deve ser em kg

### 3. Tempo de Serviço
- Tempo em segundos
- 300 segundos = 5 minutos
- 1800 segundos = 30 minutos
- 3600 segundos = 1 hora

### 4. Performance
- Limite de ~50 veículos
- Limite de ~500 entregas
- Para mais, considere dividir em lotes

### 5. Tratamento de Erros
Sempre verifique se a resposta foi bem-sucedida:

```python
resultado = calcular_rota(origem, destino)
if resultado.get('sucesso'):
    print(f"Distância: {resultado['distancia_km']} km")
else:
    print(f"Erro: {resultado.get('erro')}")
```

## Próximos Passos

1. Teste com seus dados reais
2. Integre com seu sistema existente
3. Configure múltiplas equipes
4. Personalize conforme necessário
5. Consulte a [API Reference](API.md) para detalhes técnicos

---

**Precisa de ajuda?** Consulte o [README.md](../README.md) principal ou veja os [Exemplos](EXEMPLOS.md).
