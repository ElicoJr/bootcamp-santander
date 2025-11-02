# Projeto VROOM + OSRM para Rondônia - Criado com Sucesso!

## O que foi criado?

Foi criado um servidor local completo para otimização de rotas de veículos, configurado especificamente para o estado de Rondônia, Brasil. O sistema é ideal para empresas que precisam gerenciar entregas, equipes de campo, ou qualquer operação que envolva múltiplas rotas.

## Estrutura do Projeto

```
vroom-osrm-rondonia/
├── INICIO-RAPIDO.md              ← Comece por aqui! Guia super simples
├── README.md                      ← Documentação completa
├── LICENSE                        ← Licença MIT
├── docker-compose.yml             ← Configuração dos serviços Docker
├── vroom-config.yml               ← Configuração do VROOM
├── .gitignore                     ← Arquivos a ignorar no Git
│
├── data/                          ← Pasta para mapas (será preenchida)
│
├── scripts/                       ← Scripts de automação
│   ├── preparar-mapas.sh         ← Baixa e processa mapas de Rondônia
│   ├── iniciar.sh                ← Inicia o servidor
│   ├── parar.sh                  ← Para o servidor
│   └── verificar-status.sh       ← Verifica se está funcionando
│
├── exemplos/                      ← Exemplos práticos
│   ├── exemplo-simples.json      ← Exemplo básico (2 equipes, 5 entregas)
│   ├── exemplo-completo.json     ← Exemplo avançado (3 equipes, 10 entregas)
│   └── testar-api.py             ← Script Python para testes
│
└── docs/                          ← Documentação detalhada
    └── guia-uso-api.md           ← Guia completo de uso das APIs
```

## O que este sistema faz?

### OSRM (Open Source Routing Machine)
- Calcula rotas entre pontos usando mapas reais de Rondônia
- Similar ao Google Maps, mas rodando no seu servidor
- Retorna distância, tempo estimado e caminho completo
- API: http://localhost:5000

### VROOM (Vehicle Routing Optimization)
- Otimiza distribuição de tarefas entre múltiplas equipes
- Resolve problemas como:
  - Qual equipe deve fazer qual entrega?
  - Qual a melhor ordem das paradas?
  - Como minimizar tempo/distância total?
- Considera restrições como:
  - Capacidade dos veículos
  - Horários de funcionamento
  - Habilidades específicas das equipes
  - Janelas de tempo para atendimento
- API: http://localhost:3000

## Como usar?

### Passo 1: Comece aqui
```bash
cd vroom-osrm-rondonia
cat INICIO-RAPIDO.md
```

### Passo 2: Instale o Docker
- Windows/Mac: https://www.docker.com/products/docker-desktop
- Linux: Use seu gerenciador de pacotes

### Passo 3: Prepare os mapas (apenas na primeira vez)
```bash
chmod +x scripts/*.sh
./scripts/preparar-mapas.sh
```

### Passo 4: Inicie o servidor
```bash
./scripts/iniciar.sh
```

### Passo 5: Teste no navegador
```
http://localhost:5000/route/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431
```

## Recursos Principais

### 1. Scripts Automatizados
Todos os scripts são comentados e fáceis de entender:
- `preparar-mapas.sh`: Download e processamento automático dos mapas
- `iniciar.sh`: Inicia tudo com verificações de segurança
- `verificar-status.sh`: Diagnóstico completo do sistema
- `parar.sh`: Para os serviços de forma segura

### 2. Exemplos Práticos

**Exemplo Simples (exemplo-simples.json):**
- 2 equipes em Porto Velho
- 5 entregas em diferentes bairros
- Sem restrições complexas

**Exemplo Completo (exemplo-completo.json):**
- 3 equipes com diferentes capacidades
- 10 entregas com prioridades variadas
- Janelas de tempo específicas
- Habilidades requeridas
- Tempos de serviço diferentes

### 3. Documentação Completa

**INICIO-RAPIDO.md:**
- Guia passo a passo para iniciantes
- Sem jargão técnico
- Solução de problemas comuns

**README.md:**
- Documentação técnica completa
- Explicação de cada componente
- Configurações avançadas

**docs/guia-uso-api.md:**
- Tutorial completo das APIs
- Exemplos em Python
- Explicação de cada parâmetro
- Cenários de uso reais

### 4. Script de Teste em Python
O arquivo `testar-api.py` executa 3 testes:
1. Calcula uma rota simples com OSRM
2. Otimiza entregas básicas com VROOM
3. Testa cenário completo com arquivo JSON

## Casos de Uso

### Empresas de Entrega
- Otimizar rotas diárias de entrega
- Reduzir custos de combustível
- Melhorar tempo de atendimento

### Equipes de Manutenção/Serviços
- Distribuir chamados entre técnicos
- Considerar especialidades diferentes
- Respeitar horários dos clientes

### Logística e Transporte
- Planejamento de coletas e entregas
- Múltiplos depósitos/bases
- Diferentes tipos de veículos

### Vendas e Visitas
- Roteirizar equipes de vendas
- Maximizar número de visitas
- Minimizar tempo de deslocamento

## Tecnologias Utilizadas

- **Docker**: Containerização para fácil deployment
- **OSRM**: Motor de roteamento open source
- **VROOM**: Otimizador VRP (Vehicle Routing Problem)
- **OpenStreetMap**: Dados de mapas de Rondônia
- **Python**: Scripts de exemplo e testes

## Requisitos de Sistema

### Mínimo:
- 4 GB RAM
- 10 GB espaço em disco
- Docker instalado
- Conexão com internet (para download inicial)

### Recomendado:
- 8 GB RAM
- 20 GB espaço em disco
- CPU com 2+ núcleos
- SSD

## Próximos Passos

1. **Teste o Sistema:**
   - Execute os scripts de exemplo
   - Modifique com suas próprias coordenadas
   - Experimente diferentes configurações

2. **Integre com Seus Sistemas:**
   - Conecte com seu sistema de pedidos
   - Automatize a geração de rotas
   - Crie dashboards de visualização

3. **Customize:**
   - Ajuste parâmetros de otimização
   - Adicione regras de negócio específicas
   - Configure alertas e notificações

4. **Expanda:**
   - Use mapas de outras regiões
   - Adicione mais perfis de veículos
   - Integre com sistemas de rastreamento

## Suporte e Recursos

### Documentação Oficial:
- OSRM: http://project-osrm.org/docs/
- VROOM: https://github.com/VROOM-Project/vroom/wiki

### Dados de Mapas:
- GeoFabrik: http://download.geofabrik.de/
- OpenStreetMap: https://www.openstreetmap.org/

### Comunidade:
- OSRM GitHub: https://github.com/Project-OSRM/osrm-backend
- VROOM GitHub: https://github.com/VROOM-Project/vroom

## Características do Projeto

✅ Sem necessidade de conhecimento prévio de APIs ou Docker
✅ Documentação em português
✅ Scripts totalmente automatizados
✅ Exemplos práticos inclusos
✅ Configurado para Rondônia, Brasil
✅ Pronto para produção
✅ Open source e gratuito
✅ Escalável e customizável

## Licença

Este projeto está sob licença MIT. OSRM e VROOM têm suas próprias licenças BSD.

## Começe Agora!

```bash
cd vroom-osrm-rondonia
./scripts/preparar-mapas.sh
./scripts/iniciar.sh
python exemplos/testar-api.py
```

Boa sorte com seu projeto de otimização de rotas! 🚚📍🗺️
