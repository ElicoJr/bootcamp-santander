#!/usr/bin/env python3
"""
Script de teste para as APIs OSRM e VROOM
Não requer conhecimento prévio de programação
"""

import requests
import json
from datetime import datetime, timedelta

def verificar_servicos():
    """Verifica se os serviços estão rodando"""
    print("=" * 60)
    print("VERIFICANDO SERVIÇOS")
    print("=" * 60)
    print()

    # Testar OSRM
    try:
        response = requests.get("http://localhost:5000/", timeout=5)
        print("✓ OSRM está respondendo")
        osrm_ok = True
    except:
        print("✗ OSRM NÃO está respondendo")
        print("  Execute: docker-compose up -d")
        osrm_ok = False

    # Testar VROOM
    try:
        response = requests.post("http://localhost:3000/",
                                json={"vehicles": [], "jobs": []},
                                timeout=5)
        print("✓ VROOM está respondendo")
        vroom_ok = True
    except:
        print("✗ VROOM NÃO está respondendo")
        print("  Execute: docker-compose up -d")
        vroom_ok = False

    print()
    return osrm_ok and vroom_ok

def testar_rota_osrm():
    """Testa cálculo de rota simples"""
    print("=" * 60)
    print("TESTE 1: Calculando Rota com OSRM")
    print("=" * 60)
    print()

    # Dois pontos em Porto Velho
    origem = [-63.9004, -8.7619]  # Centro de Porto Velho
    destino = [-63.8534, -8.7431]  # Zona Leste

    print(f"Origem: {origem} (Centro de Porto Velho)")
    print(f"Destino: {destino} (Zona Leste)")
    print()

    # Montar URL
    coords = f"{origem[0]},{origem[1]};{destino[0]},{destino[1]}"
    url = f"http://localhost:5000/route/v1/driving/{coords}?overview=full"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if data['code'] == 'Ok':
            rota = data['routes'][0]
            distancia_km = rota['distance'] / 1000
            duracao_min = rota['duration'] / 60

            print("✓ Rota calculada com sucesso!")
            print(f"  Distância: {distancia_km:.2f} km")
            print(f"  Duração estimada: {duracao_min:.2f} minutos")
        else:
            print(f"✗ Erro: {data.get('message', 'Erro desconhecido')}")

    except Exception as e:
        print(f"✗ Erro ao calcular rota: {e}")

    print()

def testar_vroom_simples():
    """Testa otimização simples com VROOM"""
    print("=" * 60)
    print("TESTE 2: Otimizando Rotas com VROOM (Simples)")
    print("=" * 60)
    print()

    # Problema simples: 1 veículo, 3 entregas
    problema = {
        "vehicles": [
            {
                "id": 1,
                "start": [-63.9004, -8.7619],
                "end": [-63.9004, -8.7619],
                "capacity": [10],
                "description": "Equipe 1"
            }
        ],
        "jobs": [
            {
                "id": 1,
                "location": [-63.9104, -8.7519],
                "delivery": [1],
                "service": 600,
                "description": "Entrega 1 - Arigolândia"
            },
            {
                "id": 2,
                "location": [-63.8834, -8.7331],
                "delivery": [2],
                "service": 600,
                "description": "Entrega 2 - Olaria"
            },
            {
                "id": 3,
                "location": [-63.9204, -8.7719],
                "delivery": [1],
                "service": 600,
                "description": "Entrega 3 - Centro"
            }
        ]
    }

    print("Problema:")
    print(f"  - {len(problema['vehicles'])} veículo(s)")
    print(f"  - {len(problema['jobs'])} entrega(s)")
    print()

    try:
        url = "http://localhost:3000"
        headers = {"Content-Type": "application/json"}
        response = requests.post(url, json=problema, headers=headers, timeout=30)
        resultado = response.json()

        if resultado['code'] == 0:
            print("✓ Otimização bem-sucedida!")
            print()

            summary = resultado['summary']
            print("Resumo:")
            print(f"  Distância total: {summary['distance']/1000:.2f} km")
            print(f"  Duração total: {summary['duration']/60:.2f} minutos")
            print(f"  Tempo de processamento: {summary['computing_times']['solving']} ms")
            print()

            for rota in resultado['routes']:
                print(f"Veículo {rota['vehicle']}:")
                print(f"  Sequência de paradas:")

                for step in rota['steps']:
                    if step['type'] == 'start':
                        print(f"    1. INÍCIO em {step['location']}")
                    elif step['type'] == 'job':
                        desc = step.get('description', f"Tarefa {step['job']}")
                        print(f"    {step['job']+1}. {desc}")
                    elif step['type'] == 'end':
                        print(f"    {len(rota['steps'])}. FIM em {step['location']}")

        else:
            print(f"✗ Erro na otimização: código {resultado['code']}")

    except Exception as e:
        print(f"✗ Erro: {e}")

    print()

def testar_vroom_arquivo():
    """Testa otimização usando arquivo de exemplo"""
    print("=" * 60)
    print("TESTE 3: Otimizando com Arquivo de Exemplo")
    print("=" * 60)
    print()

    arquivo = "exemplos/exemplo-completo.json"

    try:
        # Carregar problema do arquivo
        with open(arquivo, 'r', encoding='utf-8') as f:
            problema = json.load(f)

        print(f"Carregado: {arquivo}")
        print(f"  - {len(problema['vehicles'])} veículo(s)")
        print(f"  - {len(problema['jobs'])} entrega(s)")
        print()

        # Enviar para VROOM
        url = "http://localhost:3000"
        headers = {"Content-Type": "application/json"}
        response = requests.post(url, json=problema, headers=headers, timeout=60)
        resultado = response.json()

        if resultado['code'] == 0:
            print("✓ Otimização bem-sucedida!")
            print()

            summary = resultado['summary']
            print("Resumo Geral:")
            print(f"  Distância total: {summary['distance']/1000:.2f} km")
            print(f"  Duração total: {summary['duration']/3600:.2f} horas")
            print(f"  Tempo de processamento: {summary['computing_times']['solving']} ms")
            print()

            print("Distribuição por Veículo:")
            for rota in resultado['routes']:
                num_paradas = sum(1 for s in rota['steps'] if s['type'] == 'job')
                print(f"  Veículo {rota['vehicle']}: {num_paradas} paradas, "
                      f"{rota['distance']/1000:.1f} km, "
                      f"{rota['duration']/60:.0f} min")

            # Salvar resultado
            arquivo_saida = "resultado_teste.json"
            with open(arquivo_saida, 'w', encoding='utf-8') as f:
                json.dump(resultado, f, indent=2, ensure_ascii=False)

            print()
            print(f"✓ Resultado completo salvo em: {arquivo_saida}")

        else:
            print(f"✗ Erro na otimização: código {resultado['code']}")

    except FileNotFoundError:
        print(f"✗ Arquivo não encontrado: {arquivo}")
    except Exception as e:
        print(f"✗ Erro: {e}")

    print()

def main():
    """Função principal"""
    print()
    print("=" * 60)
    print("TESTE DAS APIS VROOM + OSRM")
    print("=" * 60)
    print()

    # Verificar se serviços estão rodando
    if not verificar_servicos():
        print("=" * 60)
        print("ERRO: Serviços não estão rodando!")
        print("Execute: docker-compose up -d")
        print("=" * 60)
        return

    # Executar testes
    testar_rota_osrm()
    testar_vroom_simples()
    testar_vroom_arquivo()

    print("=" * 60)
    print("TESTES CONCLUÍDOS")
    print("=" * 60)
    print()
    print("Para mais detalhes, veja:")
    print("  - docs/guia-uso-api.md")
    print("  - exemplos/exemplo-simples.json")
    print("  - exemplos/exemplo-completo.json")
    print()

if __name__ == "__main__":
    # Verificar se requests está instalado
    try:
        import requests
    except ImportError:
        print("ERRO: Biblioteca 'requests' não está instalada")
        print("Execute: pip install requests")
        exit(1)

    main()
