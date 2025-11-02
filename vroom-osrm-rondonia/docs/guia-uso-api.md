# Guia de Uso das APIs OSRM e VROOM

Este guia explica como usar as APIs do OSRM e VROOM de forma simples e prática.

## O que é uma API?

API significa "Interface de Programação de Aplicações". Pense nela como um garçom em um restaurante:
- Você faz um pedido (requisição)
- O garçom leva para a cozinha (servidor)
- A cozinha prepara (processa)
- O garçom traz sua comida (resposta)

## Ferramentas para Testar APIs

### 1. Navegador Web (Mais Fácil)
Para requisições simples (GET), basta colar a URL no navegador.

### 2. Curl (Linha de Comando)
Já vem instalado no Mac/Linux. No Windows, use o Git Bash ou PowerShell.

### 3. Postman (Interface Gráfica)
Baixe em: https://www.postman.com/downloads/

### 4. Python (Para Automação)
Veja exemplos mais abaixo.

---

## API do OSRM - Cálculo de Rotas

O OSRM roda em: `http://localhost:5000`

### Endpoints Principais

#### 1. Calcular Rota entre Dois Pontos

```
GET /route/v1/{profile}/{coordinates}
```

**Exemplo Prático:**

Rota entre dois pontos em Porto Velho:

```
http://localhost:5000/route/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431?overview=full&geometries=geojson
```

**Parâmetros:**
- `profile`: Tipo de veículo (driving, car, bike, foot)
- `coordinates`: Formato longitude,latitude (separados por `;`)
- `overview`: full (rota completa), simplified (simplificada), false (sem geometria)
- `geometries`: geojson ou polyline

**Usando curl:**

```bash
curl "http://localhost:5000/route/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431?overview=full"
```

**Resposta:**
```json
{
  "code": "Ok",
  "routes": [
    {
      "distance": 5234.5,  // Distância em metros
      "duration": 678.3,   // Tempo em segundos
      "geometry": {...}     // Coordenadas da rota
    }
  ]
}
```

#### 2. Calcular Matriz de Distâncias

Útil para calcular distâncias entre vários pontos de uma vez.

```
GET /table/v1/{profile}/{coordinates}
```

**Exemplo:**

```bash
curl "http://localhost:5000/table/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431;-63.8734,-8.7231"
```

**Resposta:**
```json
{
  "code": "Ok",
  "durations": [
    [0, 678.3, 892.1],      // Tempos do ponto 1 para todos
    [678.3, 0, 445.2],      // Tempos do ponto 2 para todos
    [892.1, 445.2, 0]       // Tempos do ponto 3 para todos
  ],
  "distances": [
    [0, 5234.5, 7123.4],    // Distâncias em metros
    [5234.5, 0, 3421.8],
    [7123.4, 3421.8, 0]
  ]
}
```

#### 3. Encontrar Ponto Mais Próximo na Rua

```
GET /nearest/v1/{profile}/{coordinates}
```

**Exemplo:**

```bash
curl "http://localhost:5000/nearest/v1/driving/-63.9004,-8.7619?number=3"
```

Retorna os 3 pontos mais próximos na rede viária.

---

## API do VROOM - Otimização de Rotas

O VROOM roda em: `http://localhost:3000`

### Endpoint Principal

```
POST /
Content-Type: application/json
```

### Estrutura Básica de uma Requisição

```json
{
  "vehicles": [/* lista de veículos */],
  "jobs": [/* lista de tarefas/entregas */],
  "options": {/* opções adicionais */}
}
```

### Conceitos Importantes

#### 1. Veículos (vehicles)

Representa suas equipes ou veículos de entrega.

```json
{
  "id": 1,                              // ID único do veículo
  "start": [-63.9004, -8.7619],        // Ponto de partida [longitude, latitude]
  "end": [-63.9004, -8.7619],          // Ponto de chegada (pode ser diferente)
  "capacity": [10],                     // Capacidade (pode ter múltiplas dimensões)
  "time_window": [28800, 61200],       // Janela de tempo (em segundos desde meia-noite)
  "description": "Equipe 1"            // Descrição opcional
}
```

**Explicação do time_window:**
- `28800` = 8:00 AM (8 * 3600 segundos)
- `61200` = 5:00 PM (17 * 3600 segundos)

#### 2. Tarefas/Entregas (jobs)

Representa os locais que precisam ser visitados.

```json
{
  "id": 1,                              // ID único da tarefa
  "location": [-63.9104, -8.7519],     // Localização [longitude, latitude]
  "delivery": [2],                      // Quantidade a entregar
  "service": 600,                       // Tempo de serviço no local (segundos)
  "priority": 100,                      // Prioridade (0-100, maior = mais importante)
  "description": "Entrega Hospital"    // Descrição opcional
}
```

#### 3. Habilidades (skills)

Permite restringir quais veículos podem fazer quais tarefas.

**Veículo com habilidades:**
```json
{
  "id": 1,
  "skills": [1, 2],  // Este veículo pode fazer tarefas que requerem skill 1 ou 2
  ...
}
```

**Tarefa requerendo habilidade:**
```json
{
  "id": 1,
  "skills": [1],  // Apenas veículos com skill 1 podem fazer esta tarefa
  ...
}
```

#### 4. Janelas de Tempo (time_windows)

Restringe quando uma tarefa pode ser feita.

```json
{
  "id": 1,
  "time_windows": [[32400, 39600]],  // Entre 9:00 AM e 11:00 AM
  ...
}
```

### Exemplos Práticos

#### Exemplo 1: Otimização Básica (2 equipes, 5 entregas)

**Arquivo: exemplo-basico.json**

```bash
curl -X POST http://localhost:3000 \
  -H "Content-Type: application/json" \
  -d @exemplos/exemplo-simples.json
```

**Ou salvando o resultado:**

```bash
curl -X POST http://localhost:3000 \
  -H "Content-Type: application/json" \
  -d @exemplos/exemplo-simples.json \
  -o resultado.json
```

#### Exemplo 2: Otimização Completa

```bash
curl -X POST http://localhost:3000 \
  -H "Content-Type: application/json" \
  -d @exemplos/exemplo-completo.json \
  -o resultado-completo.json
```

### Entendendo a Resposta do VROOM

```json
{
  "code": 0,  // 0 = sucesso
  "summary": {
    "cost": 12458,        // Custo total (geralmente em segundos)
    "duration": 12458,    // Duração total em segundos
    "distance": 45678,    // Distância total em metros
    "computing_times": {
      "loading": 23,      // Tempo de carregamento (ms)
      "solving": 156      // Tempo de otimização (ms)
    }
  },
  "routes": [
    {
      "vehicle": 1,       // ID do veículo
      "cost": 6234,       // Custo desta rota
      "duration": 6234,   // Duração em segundos
      "distance": 23456,  // Distância em metros
      "steps": [
        {
          "type": "start",           // Tipo: start, job, end
          "location": [-63.9, -8.7],
          "arrival": 28800,          // Horário de chegada
          "duration": 0
        },
        {
          "type": "job",
          "job": 1,                  // ID da tarefa
          "location": [-63.91, -8.75],
          "arrival": 29100,
          "duration": 600,           // Tempo de serviço
          "distance": 2345          // Distância até aqui
        },
        {
          "type": "end",
          "location": [-63.9, -8.7],
          "arrival": 35034,
          "duration": 0
        }
      ]
    }
  ]
}
```

### Convertendo Segundos para Horários

```python
def segundos_para_horario(segundos):
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    return f"{horas:02d}:{minutos:02d}"

# Exemplo:
print(segundos_para_horario(28800))  # 08:00
print(segundos_para_horario(35034))  # 09:43
```

---

## Exemplos em Python

### Instalação

```bash
pip install requests
```

### Exemplo 1: Calcular Rota com OSRM

```python
import requests

# Dois pontos em Porto Velho
origem = [-63.9004, -8.7619]
destino = [-63.8534, -8.7431]

# Montar URL
coords = f"{origem[0]},{origem[1]};{destino[0]},{destino[1]}"
url = f"http://localhost:5000/route/v1/driving/{coords}?overview=full"

# Fazer requisição
response = requests.get(url)
data = response.json()

if data['code'] == 'Ok':
    rota = data['routes'][0]
    distancia_km = rota['distance'] / 1000
    duracao_min = rota['duration'] / 60

    print(f"Distância: {distancia_km:.2f} km")
    print(f"Duração: {duracao_min:.2f} minutos")
else:
    print("Erro ao calcular rota")
```

### Exemplo 2: Otimizar Rotas com VROOM

```python
import requests
import json

# Definir problema
problema = {
    "vehicles": [
        {
            "id": 1,
            "start": [-63.9004, -8.7619],
            "end": [-63.9004, -8.7619],
            "capacity": [10]
        }
    ],
    "jobs": [
        {
            "id": 1,
            "location": [-63.9104, -8.7519],
            "delivery": [1],
            "service": 600
        },
        {
            "id": 2,
            "location": [-63.8834, -8.7331],
            "delivery": [2],
            "service": 600
        }
    ]
}

# Enviar para VROOM
url = "http://localhost:3000"
headers = {"Content-Type": "application/json"}
response = requests.post(url, json=problema, headers=headers)

# Processar resultado
resultado = response.json()

if resultado['code'] == 0:
    print("Otimização bem-sucedida!")

    for rota in resultado['routes']:
        veiculo_id = rota['vehicle']
        print(f"\nVeículo {veiculo_id}:")
        print(f"  Distância total: {rota['distance']/1000:.2f} km")
        print(f"  Duração total: {rota['duration']/60:.2f} minutos")

        print("  Sequência de paradas:")
        for step in rota['steps']:
            if step['type'] == 'job':
                print(f"    - Tarefa {step['job']} em {step['location']}")
else:
    print("Erro na otimização")
```

### Exemplo 3: Script Completo com Visualização

```python
import requests
import json
from datetime import datetime, timedelta

def segundos_para_horario(segundos):
    """Converte segundos desde meia-noite para formato HH:MM"""
    dt = datetime(2000, 1, 1) + timedelta(seconds=segundos)
    return dt.strftime("%H:%M")

def otimizar_rotas(arquivo_json):
    """Otimiza rotas usando arquivo JSON"""

    # Carregar problema do arquivo
    with open(arquivo_json, 'r', encoding='utf-8') as f:
        problema = json.load(f)

    # Enviar para VROOM
    url = "http://localhost:3000"
    headers = {"Content-Type": "application/json"}
    response = requests.post(url, json=problema, headers=headers)

    resultado = response.json()

    if resultado['code'] != 0:
        print("Erro na otimização!")
        return None

    # Imprimir resumo
    print("=" * 60)
    print("RESULTADO DA OTIMIZAÇÃO")
    print("=" * 60)

    summary = resultado['summary']
    print(f"\nResumo Geral:")
    print(f"  Distância total: {summary['distance']/1000:.2f} km")
    print(f"  Duração total: {summary['duration']/60:.2f} minutos")
    print(f"  Tempo de processamento: {summary['computing_times']['solving']} ms")

    # Imprimir rotas detalhadas
    for rota in resultado['routes']:
        print(f"\n{'='*60}")
        print(f"VEÍCULO {rota['vehicle']}")
        print(f"{'='*60}")
        print(f"Distância: {rota['distance']/1000:.2f} km")
        print(f"Duração: {rota['duration']/60:.2f} minutos")

        print(f"\nSequência de Paradas:")
        print(f"{'Tipo':<10} {'ID':<5} {'Horário':<10} {'Tempo Local':<12} {'Descrição'}")
        print("-" * 80)

        for step in rota['steps']:
            tipo = step['type']
            horario = segundos_para_horario(step.get('arrival', 0))
            duracao = f"{step.get('duration', 0)/60:.0f} min"

            if tipo == 'start':
                print(f"{'INÍCIO':<10} {'-':<5} {horario:<10} {'-':<12}")
            elif tipo == 'job':
                job_id = step['job']
                desc = step.get('description', f'Tarefa {job_id}')
                print(f"{'ENTREGA':<10} {job_id:<5} {horario:<10} {duracao:<12} {desc}")
            elif tipo == 'end':
                print(f"{'FIM':<10} {'-':<5} {horario:<10} {'-':<12}")

    print("\n" + "=" * 60)

    return resultado

# Usar o script
if __name__ == "__main__":
    resultado = otimizar_rotas("exemplos/exemplo-completo.json")

    # Salvar resultado
    if resultado:
        with open("resultado_otimizacao.json", "w", encoding="utf-8") as f:
            json.dump(resultado, f, indent=2, ensure_ascii=False)
        print("\nResultado salvo em: resultado_otimizacao.json")
```

---

## Cenários de Uso Comuns

### Cenário 1: Empresa de Entregas

Você tem 3 equipes e 15 entregas para fazer hoje.

**Problema:**
- Minimizar tempo total de entrega
- Respeitar capacidade de cada veículo
- Respeitar horários de funcionamento dos clientes

**Solução:** Use o VROOM com janelas de tempo e capacidades.

### Cenário 2: Técnicos de Manutenção

Você tem 5 técnicos com diferentes habilidades e 20 chamados.

**Problema:**
- Cada chamado requer habilidades específicas
- Técnicos trabalham em horários diferentes
- Alguns chamados são urgentes

**Solução:** Use skills, priorities e time_windows no VROOM.

### Cenário 3: Calcular Tempo de Viagem

Você precisa saber quanto tempo leva de um ponto A para B.

**Problema:**
- Precisa considerar a rede viária real
- Precisa da distância exata

**Solução:** Use o endpoint /route do OSRM.

---

## Dicas e Boas Práticas

1. **Coordenadas**: Sempre use [longitude, latitude] nesta ordem
2. **Teste pequeno**: Comece com poucos veículos e tarefas
3. **Valide JSON**: Use https://jsonlint.com/ para validar seus JSONs
4. **Logs**: Use `docker-compose logs -f` para ver erros
5. **Performance**: Para muitas tarefas (>100), o processamento pode demorar
6. **Backup**: Sempre salve os resultados importantes

## Solução de Problemas

### Erro 400: Bad Request
- Verifique se o JSON está correto
- Verifique se as coordenadas estão no formato certo

### Erro 500: Internal Server Error
- Verifique os logs: `docker-compose logs vroom`
- As coordenadas podem estar fora da área do mapa

### Resultados estranhos
- Verifique se as coordenadas estão em Rondônia
- Verifique se as capacidades e demandas fazem sentido
- Verifique se as janelas de tempo são viáveis

---

## Próximos Passos

1. Experimente os exemplos fornecidos
2. Modifique os exemplos com suas próprias coordenadas
3. Crie scripts Python para automatizar seu fluxo de trabalho
4. Integre com seus sistemas existentes

Para mais detalhes, consulte a documentação oficial:
- OSRM: http://project-osrm.org/docs/v5.24.0/api/
- VROOM: https://github.com/VROOM-Project/vroom/wiki/API
