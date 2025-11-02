# Início Rápido - VROOM + OSRM para Rondônia

Guia super simples para quem não tem conhecimento técnico.

## Pré-requisitos

1. Instale o **Docker Desktop**: https://www.docker.com/products/docker-desktop
2. Após instalar, abra o Docker Desktop e aguarde ele iniciar (ícone de baleia)

## Passo a Passo

### 1. Abrir o Terminal

**Windows:**
- Aperte `Win + R`
- Digite `cmd` e aperte Enter

**Mac:**
- Aperte `Cmd + Espaço`
- Digite `Terminal` e aperte Enter

**Linux:**
- Aperte `Ctrl + Alt + T`

### 2. Navegar para a Pasta do Projeto

```bash
cd vroom-osrm-rondonia
```

### 3. Preparar os Mapas (Apenas na Primeira Vez)

**Linux/Mac:**
```bash
chmod +x scripts/*.sh
./scripts/preparar-mapas.sh
```

**Windows (usando Git Bash):**
```bash
bash scripts/preparar-mapas.sh
```

**Aguarde:** Este processo pode demorar 15-30 minutos.

### 4. Iniciar o Servidor

**Linux/Mac:**
```bash
./scripts/iniciar.sh
```

**Windows:**
```bash
bash scripts/iniciar.sh
```

**Aguarde:** 1-2 minutos para os serviços iniciarem.

### 5. Verificar se Está Funcionando

Abra o navegador e acesse:

```
http://localhost:5000/route/v1/driving/-63.9004,-8.7619;-63.8534,-8.7431
```

Se aparecer um texto com números e coordenadas, está funcionando!

### 6. Testar a Otimização

**Se você tem Python instalado:**

```bash
pip install requests
python exemplos/testar-api.py
```

**Se não tem Python, use curl:**

```bash
curl -X POST http://localhost:3000 \
  -H "Content-Type: application/json" \
  -d @exemplos/exemplo-simples.json
```

## Comandos Úteis

### Ver se está rodando
```bash
docker ps
```

### Parar o servidor
```bash
docker-compose stop
```

ou

```bash
./scripts/parar.sh
```

### Iniciar novamente
```bash
docker-compose start
```

ou

```bash
./scripts/iniciar.sh
```

### Ver mensagens de erro
```bash
docker-compose logs -f
```

Aperte `Ctrl + C` para sair.

### Verificar status
```bash
./scripts/verificar-status.sh
```

## Próximos Passos

1. Leia o arquivo `README.md` para mais detalhes
2. Veja `docs/guia-uso-api.md` para aprender a usar as APIs
3. Modifique os exemplos em `exemplos/` com suas próprias coordenadas

## Problemas Comuns

### "Docker não está rodando"
- Abra o Docker Desktop e aguarde ele iniciar
- Você verá um ícone de baleia na barra de tarefas

### "Porta já está em uso"
- Algum programa está usando a porta 5000 ou 3000
- Feche outros programas ou mude a porta no `docker-compose.yml`

### "Comando não encontrado"
- Certifique-se de estar na pasta correta: `cd vroom-osrm-rondonia`
- No Windows, use `bash` antes dos comandos: `bash scripts/iniciar.sh`

### Ainda não funciona?
1. Verifique se o Docker está rodando: `docker --version`
2. Veja os logs: `docker-compose logs`
3. Tente reiniciar: `docker-compose restart`

## Ajuda

Para mais ajuda, consulte:
- `README.md` - Documentação completa
- `docs/guia-uso-api.md` - Como usar as APIs
- Documentação OSRM: http://project-osrm.org/
- Documentação VROOM: https://github.com/VROOM-Project/vroom

## Estrutura dos Arquivos

```
vroom-osrm-rondonia/
├── INICIO-RAPIDO.md           ← VOCÊ ESTÁ AQUI
├── README.md                   ← Documentação completa
├── docker-compose.yml          ← Configuração dos serviços
├── vroom-config.yml            ← Configuração do VROOM
├── data/                       ← Mapas (criado automaticamente)
├── scripts/
│   ├── preparar-mapas.sh      ← Baixa e prepara mapas
│   ├── iniciar.sh             ← Inicia os serviços
│   ├── parar.sh               ← Para os serviços
│   └── verificar-status.sh    ← Verifica status
├── exemplos/
│   ├── exemplo-simples.json   ← Exemplo básico
│   ├── exemplo-completo.json  ← Exemplo avançado
│   └── testar-api.py          ← Script de teste
└── docs/
    └── guia-uso-api.md        ← Guia de uso das APIs
```
