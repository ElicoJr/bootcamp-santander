# Perguntas Frequentes (FAQ)

## Instalação e Configuração

### 1. Preciso pagar para usar este sistema?
Não! Tudo é 100% gratuito e open source. Você só precisa de um computador e conexão com a internet.

### 2. Funciona no Windows?
Sim! Funciona em Windows, Mac e Linux. Você só precisa instalar o Docker Desktop.

### 3. Quanto espaço em disco é necessário?
Aproximadamente 10-15 GB:
- 300-500 MB para download do mapa
- 3-5 GB para o mapa processado
- 2-3 GB para imagens Docker
- Resto para margem de segurança

### 4. Quanto tempo demora para configurar?
- Download de mapas: 10-30 minutos (dependendo da internet)
- Processamento: 5-30 minutos (dependendo do computador)
- Primeira inicialização: 2-5 minutos
- Total: ~30-60 minutos na primeira vez

### 5. Preciso de conhecimento técnico?
Não necessariamente! O guia INICIO-RAPIDO.md foi feito para iniciantes. Se você sabe abrir um terminal e copiar/colar comandos, consegue usar.

## Uso e Funcionalidades

### 6. O que é OSRM?
OSRM (Open Source Routing Machine) é como ter seu próprio Google Maps. Ele calcula a melhor rota entre dois pontos usando as ruas reais de Rondônia.

### 7. O que é VROOM?
VROOM resolve o problema de "qual equipe deve fazer qual entrega". Se você tem 3 equipes e 20 entregas, o VROOM calcula automaticamente a melhor distribuição.

### 8. Posso usar mapas de outros estados/países?
Sim! Edite o arquivo `scripts/preparar-mapas.sh` e mude a URL do mapa. Exemplos:
- Brasil inteiro: `brazil-latest.osm.pbf` (~10 GB)
- Sul do Brasil: `brasil/sul-latest.osm.pbf`
- Outro país: Veja em http://download.geofabrik.de/

### 9. Funciona offline depois de configurado?
Sim! Após baixar e processar os mapas, o sistema funciona totalmente offline. Você só precisa de internet para o download inicial.

### 10. Quantas equipes/entregas posso otimizar?
O VROOM está configurado para:
- Máximo 50 veículos/equipes
- Máximo 1000 tarefas/entregas
- Você pode ajustar estes limites no `vroom-config.yml`

## Coordenadas e Localizações

### 11. Como encontro as coordenadas de um local?
Várias formas:
- Google Maps: Clique com botão direito > "O que há aqui?"
- OpenStreetMap: Clique com botão direito > "Mostrar endereço"
- GPS do celular: Use apps como "GPS Coordinates"

### 12. Qual é o formato das coordenadas?
Sempre: `[longitude, latitude]` (nesta ordem!)

Exemplo de Porto Velho:
```json
[-63.9004, -8.7619]
  ^         ^
  longitude latitude
```

**ATENÇÃO:** É o CONTRÁRIO do Google Maps, que mostra "latitude, longitude"!

### 13. As coordenadas precisam ser exatas?
Não precisa ser perfeito. O OSRM automaticamente "encaixa" a coordenada na rua mais próxima.

### 14. E se eu só tenho o endereço, não as coordenadas?
Você precisa converter endereço em coordenadas (geocoding). Opções:
- Usar um serviço online como Nominatim
- Google Maps API
- Ou use um serviço de geocoding e salve as coordenadas

## Problemas Técnicos

### 15. "Docker não está instalado/rodando"
**Windows/Mac:**
1. Baixe: https://www.docker.com/products/docker-desktop
2. Instale
3. Abra o Docker Desktop
4. Aguarde o ícone de baleia na barra de tarefas

**Linux:**
```bash
sudo apt-get install docker.io docker-compose
sudo systemctl start docker
sudo usermod -aG docker $USER  # Depois reinicie o computador
```

### 16. "Porta já está em uso"
Outro programa está usando a porta 5000 ou 3000.

**Solução 1 - Descobrir o que está usando:**
```bash
# Linux/Mac
lsof -i :5000
lsof -i :3000

# Windows
netstat -ano | findstr :5000
netstat -ano | findstr :3000
```

**Solução 2 - Mudar a porta:**
Edite `docker-compose.yml`:
```yaml
ports:
  - "5001:5000"  # Mude 5000 para 5001 (ou outra porta livre)
```

### 17. O servidor não responde
Verifique:
1. Docker está rodando? `docker ps`
2. Containers estão ativos? `docker-compose ps`
3. Veja os logs: `docker-compose logs -f`
4. Execute: `./scripts/verificar-status.sh`

### 18. "Cannot connect to Docker daemon"
O Docker não está rodando. Inicie-o:
- Windows/Mac: Abra o Docker Desktop
- Linux: `sudo systemctl start docker`

### 19. Erro ao processar mapas
Possíveis causas:
1. Espaço em disco insuficiente
2. RAM insuficiente (precisa de pelo menos 4 GB)
3. Download corrompido

**Solução:**
```bash
rm -rf data/*
./scripts/preparar-mapas.sh
```

### 20. O resultado da otimização parece estranho
Verifique:
1. As coordenadas estão em Rondônia?
2. O formato é `[longitude, latitude]`?
3. As capacidades e demandas são compatíveis?
4. As janelas de tempo são viáveis?

## Performance e Otimização

### 21. Como deixar mais rápido?
1. Use um SSD
2. Aumente a RAM disponível no Docker (Docker Desktop > Settings > Resources)
3. Ajuste threads no `vroom-config.yml`:
   ```yaml
   threads: 8  # Use número de cores do seu CPU
   ```

### 22. Posso rodar em um servidor?
Sim! É exatamente para isso. Apenas certifique-se de:
- Abrir as portas 5000 e 3000
- Configurar firewall adequadamente
- Considerar usar nginx como proxy reverso
- Adicionar autenticação se expor publicamente

### 23. Quantas requisições simultâneas suporta?
Depende do hardware, mas o sistema foi projetado para:
- OSRM: Centenas de requisições/segundo
- VROOM: Depende da complexidade (10-50 otimizações/minuto)

## Integração

### 24. Como integro com meu sistema?
O VROOM e OSRM são APIs REST. Você pode chamar de qualquer linguagem:
- Python: Use `requests`
- JavaScript: Use `fetch` ou `axios`
- PHP: Use `curl`
- Java: Use `HttpClient`

Veja exemplos em `docs/guia-uso-api.md`

### 25. Existe uma interface gráfica?
Este projeto não inclui interface gráfica, apenas as APIs. Mas você pode:
- Usar o OSRM-Frontend: https://github.com/Project-OSRM/osrm-frontend
- Criar sua própria interface
- Usar ferramentas como Postman para testes

### 26. Como visualizo as rotas no mapa?
Você pode:
1. Usar bibliotecas JavaScript como Leaflet ou Mapbox
2. Converter o geometry retornado pelo OSRM
3. Ver exemplo em: http://map.project-osrm.org/

## Dados e Atualização

### 27. Com que frequência os mapas são atualizados?
O OpenStreetMap é atualizado constantemente. O GeoFabrik (nossa fonte) atualiza diariamente.

Para atualizar seus mapas:
```bash
rm -rf data/*
./scripts/preparar-mapas.sh
```

### 28. Os mapas são precisos?
Sim! O OpenStreetMap é muito preciso, especialmente em áreas urbanas. Em Rondônia, a cobertura é boa nas cidades principais.

### 29. Posso adicionar minhas próprias ruas/dados?
Sim! Contribua para o OpenStreetMap em https://www.openstreetmap.org/

Suas mudanças aparecerão na próxima atualização dos mapas do GeoFabrik.

## Custos e Limites

### 30. Existe algum custo de uso?
Não! Diferente de APIs pagas (Google, Mapbox), este sistema:
- Não tem limite de requisições
- Não cobra por otimização
- Não tem custo por cálculo de rota
- Totalmente gratuito

Seu único custo é o servidor/computador onde roda.

### 31. Posso usar comercialmente?
Sim! As licenças (MIT, BSD) permitem uso comercial. Apenas respeite as licenças dos componentes individuais.

## Avançado

### 32. Como adiciono autenticação?
Use um proxy reverso como nginx com autenticação básica:
```nginx
location /vroom {
    auth_basic "Área Restrita";
    auth_basic_user_file /etc/nginx/.htpasswd;
    proxy_pass http://localhost:3000;
}
```

### 33. Como faço backup?
Faça backup da pasta `data/` após processar os mapas:
```bash
tar -czf vroom-osrm-backup.tar.gz data/
```

### 34. Como escalo para múltiplos servidores?
Você pode:
1. Rodar múltiplas instâncias OSRM (load balancer)
2. Usar Docker Swarm ou Kubernetes
3. Configurar cache com Redis

### 35. Existe monitoramento?
Você pode adicionar:
- Prometheus para métricas
- Grafana para dashboards
- Health checks estão em `/health` (VROOM) e `/` (OSRM)

## Suporte

### 36. Onde busco ajuda?
1. Leia a documentação em `docs/`
2. Veja logs: `docker-compose logs`
3. Issues do OSRM: https://github.com/Project-OSRM/osrm-backend/issues
4. Issues do VROOM: https://github.com/VROOM-Project/vroom/issues

### 37. Como reporto um bug?
Se for bug do projeto:
- Descreva o problema
- Inclua logs: `docker-compose logs`
- Mencione seu sistema operacional

Se for bug do OSRM ou VROOM, reporte nos repositórios oficiais.

### 38. Posso contribuir?
Sim! Este projeto é open source. Contribuições são bem-vindas:
- Melhorias na documentação
- Novos exemplos
- Correções de bugs
- Novas funcionalidades

## Comparações

### 39. Por que não usar Google Maps API?
**VROOM + OSRM:**
- Grátis, sem limites
- Roda no seu servidor
- Privacidade total dos dados
- Customizável

**Google Maps API:**
- Pago (caro em volume)
- Depende de internet
- Seus dados vão para Google
- Menos flexível

### 40. Qual a diferença para soluções comerciais?
Soluções como OptimoRoute, Route4Me, etc. são:
- Pagas (mensalidade)
- Mais fáceis de usar (interface gráfica)
- Suporte comercial

Este projeto é:
- Gratuito
- Mais flexível
- Requer conhecimento técnico mínimo
- Controle total

---

## Ainda tem dúvidas?

Consulte:
- `INICIO-RAPIDO.md` - Para começar
- `README.md` - Documentação completa
- `docs/guia-uso-api.md` - Uso das APIs

Ou execute:
```bash
./scripts/verificar-status.sh
```
