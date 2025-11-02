# ❓ Perguntas Frequentes (FAQ)

## Instalação e Configuração

### 1. Preciso ter conhecimento de Docker?
**Não!** Os scripts automatizam tudo. Você só precisa instalar o Docker uma vez e depois usar os scripts fornecidos.

### 2. Quanto espaço em disco é necessário?
- Mapa de Rondônia: ~200 MB
- Dados processados OSRM: ~500 MB
- Containers Docker: ~1 GB
- **Total recomendado:** 2-3 GB livres

### 3. Quanto tempo demora a instalação?
- Download do mapa: 2-5 minutos (depende da internet)
- Processamento OSRM: 5-10 minutos
- **Total:** 10-15 minutos

### 4. Posso usar em produção?
Sim, mas recomendamos:
- Usar um servidor dedicado
- Configurar firewall
- Usar HTTPS (nginx + SSL)
- Fazer backup dos dados
- Monitorar recursos

### 5. Funciona em Windows?
Sim, através do Docker Desktop ou WSL2 (Windows Subsystem for Linux).

## Uso da API

### 6. Como obter coordenadas de um endereço?
Use um serviço de geocodificação como:
- Google Maps API
- Nominatim (OpenStreetMap)
- Ou simplesmente clique no Google Maps e copie as coordenadas

### 7. Qual o formato das coordenadas?
`[latitude, longitude]`

Exemplo: Porto Velho = `[-8.7619, -63.9039]`

**Atenção:** Latitude vem primeiro!

### 8. Quantos veículos posso otimizar?
- Recomendado: até 20 veículos
- Máximo: 50 veículos
- Para mais, divida em lotes

### 9. Quantas entregas posso otimizar?
- Recomendado: até 200 entregas
- Máximo: 500 entregas
- Para mais, divida em lotes ou use múltiplas requisições

### 10. Quanto tempo demora a otimização?
- 10 entregas: ~1 segundo
- 50 entregas: ~3-5 segundos
- 200 entregas: ~10-15 segundos
- 500 entregas: ~30-60 segundos

## Funcionalidades

### 11. Posso definir horários de entrega?
Sim! Use janelas de tempo (time windows) no VROOM. Veja a documentação do VROOM para detalhes.

### 12. Posso definir prioridades?
Sim! Use o campo `priority` nas entregas.

### 13. Posso ter veículos com capacidades diferentes?
Sim! Cada veículo pode ter sua própria capacidade.

### 14. Posso ter múltiplas dimensões de capacidade?
Sim! Por exemplo: `[peso, volume]`
- Veículo: `"capacidade": [1000, 50]` (1000kg, 50m³)
- Entrega: `"demanda": [100, 5]` (100kg, 5m³)

### 15. Como funciona o tempo de serviço?
É o tempo que o veículo fica parado em cada entrega (em segundos).
- 300 segundos = 5 minutos
- 600 segundos = 10 minutos
- 1800 segundos = 30 minutos

## Problemas Comuns

### 16. Erro "Dados OSRM não encontrados"
**Solução:** Execute o setup:
```bash
./scripts/setup.sh
```

### 17. Serviços não iniciam
**Soluções:**
1. Verifique se o Docker está rodando: `docker ps`
2. Veja os logs: `./scripts/logs.sh`
3. Reinicie: `./scripts/stop.sh && ./scripts/start.sh`

### 18. "Permission denied" ao executar scripts
**Solução:**
```bash
chmod +x scripts/*.sh
```

### 19. Docker requer sudo
**Solução:**
```bash
sudo usermod -aG docker $USER
```
Depois faça logout e login novamente.

### 20. Rota não encontrada
**Possíveis causas:**
- Coordenadas fora de Rondônia
- Coordenadas em local sem estradas
- Coordenadas invertidas (lon, lat em vez de lat, lon)

**Solução:** Verifique as coordenadas no Google Maps.

### 21. Otimização retorna entregas não atribuídas
**Possíveis causas:**
- Capacidade dos veículos insuficiente
- Restrições de tempo impossíveis
- Localização muito distante

**Solução:** 
- Aumente a capacidade dos veículos
- Adicione mais veículos
- Revise as restrições

### 22. API retorna erro 500
**Soluções:**
1. Verifique os logs: `./scripts/logs.sh`
2. Verifique se OSRM e VROOM estão online: http://localhost:8080/api/status
3. Valide o formato da requisição

## Performance

### 23. Como melhorar a performance?
- Use um servidor com mais CPU
- Aumente a memória RAM
- Use SSD em vez de HDD
- Otimize em lotes menores

### 24. Posso processar múltiplas requisições simultaneamente?
Sim, a API suporta múltiplas requisições paralelas.

### 25. Como monitorar o uso de recursos?
```bash
docker stats
```

## Atualização e Manutenção

### 26. Como atualizar o mapa?
```bash
./scripts/update-map.sh
```

### 27. Com que frequência devo atualizar o mapa?
- Recomendado: mensalmente
- Mínimo: trimestralmente
- Depende das mudanças nas estradas da região

### 28. Como fazer backup?
Faça backup da pasta `data/`:
```bash
tar -czf backup-vroom-$(date +%Y%m%d).tar.gz data/
```

### 29. Como restaurar um backup?
```bash
./scripts/stop.sh
tar -xzf backup-vroom-YYYYMMDD.tar.gz
./scripts/start.sh
```

## Integração

### 30. Posso integrar com meu sistema PHP?
Sim! Veja exemplos em `docs/GUIA_USO.md`

### 31. Posso integrar com JavaScript/Node.js?
Sim! Veja exemplos em `docs/GUIA_USO.md`

### 32. Posso usar em aplicativo mobile?
Sim! Faça requisições HTTP da mesma forma que faria de qualquer cliente.

### 33. Preciso de internet para usar?
- **Instalação:** Sim (para baixar o mapa)
- **Uso:** Não (funciona offline depois de instalado)

### 34. Posso usar em uma rede local?
Sim! Basta que os clientes possam acessar o servidor na porta 8080.

## Customização

### 35. Posso mudar as portas?
Sim! Edite o arquivo `docker-compose.yml`

### 36. Posso usar mapas de outras regiões?
Sim! Edite o script `setup.sh` e altere a URL do mapa.

### 37. Posso adicionar mais perfis de veículos?
Sim! O OSRM suporta perfis de carro, bicicleta, caminhão, etc.

### 38. Posso personalizar a interface web?
Sim! Edite o arquivo `web/index.html`

## Suporte

### 39. Onde encontro mais documentação?
- [README.md](../README.md) - Visão geral
- [GUIA_USO.md](GUIA_USO.md) - Guia detalhado
- [API.md](API.md) - Referência da API
- [INICIO_RAPIDO.md](../INICIO_RAPIDO.md) - Início rápido

### 40. Como reportar um bug?
Documente:
1. O que você estava tentando fazer
2. O que aconteceu
3. Logs do erro (`./scripts/logs.sh`)
4. Versão do Docker
5. Sistema operacional

---

**Não encontrou sua pergunta?** Consulte a documentação completa ou verifique os logs do sistema.
