#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemplo de Uso da API VROOM + OSRM
Este script demonstra como usar a API em Python
"""

import requests
import json

# URL base da API
BASE_URL = "http://localhost:8080/api"


def verificar_status():
    """Verifica se os serviços estão online"""
    print("=" * 50)
    print("Verificando status dos serviços...")
    print("=" * 50)
    
    try:
        response = requests.get(f"{BASE_URL}/status")
        data = response.json()
        
        print(f"\nTimestamp: {data['timestamp']}")
        print("\nServiços:")
        for nome, info in data['servicos'].items():
            status = "✓ Online" if info['status'] == 'online' else "✗ Offline"
            print(f"  {nome.upper()}: {status}")
        
        return True
    except Exception as e:
        print(f"✗ Erro ao verificar status: {e}")
        return False


def calcular_rota_simples():
    """Exemplo: Calcular rota entre Porto Velho e Ji-Paraná"""
    print("\n" + "=" * 50)
    print("Exemplo 1: Rota Simples")
    print("Porto Velho → Ji-Paraná")
    print("=" * 50)
    
    try:
        response = requests.post(
            f"{BASE_URL}/rota",
            json={
                "origem": [-8.7619, -63.9039],  # Porto Velho
                "destino": [-10.8847, -61.9511]  # Ji-Paraná
            }
        )
        
        data = response.json()
        
        if data.get('sucesso'):
            print(f"\n✓ Rota calculada com sucesso!")
            print(f"  Distância: {data['distancia_km']} km")
            print(f"  Tempo estimado: {data['tempo_minutos']} minutos")
            print(f"  Tempo estimado: {data['tempo_minutos'] / 60:.1f} horas")
        else:
            print(f"✗ Erro: {data.get('erro')}")
            
    except Exception as e:
        print(f"✗ Erro ao calcular rota: {e}")


def otimizar_entregas_simples():
    """Exemplo: 1 veículo com 5 entregas"""
    print("\n" + "=" * 50)
    print("Exemplo 2: Otimização Simples")
    print("1 veículo, 5 entregas em Porto Velho")
    print("=" * 50)
    
    try:
        response = requests.post(
            f"{BASE_URL}/otimizar",
            json={
                "veiculos": [
                    {
                        "id": 1,
                        "inicio": [-8.7619, -63.9039],  # Porto Velho (centro)
                        "fim": [-8.7619, -63.9039],
                        "capacidade": [100]
                    }
                ],
                "entregas": [
                    {"id": 1, "localizacao": [-8.7500, -63.9000], "demanda": [10], "tempo_servico": 300},
                    {"id": 2, "localizacao": [-8.7600, -63.8900], "demanda": [15], "tempo_servico": 300},
                    {"id": 3, "localizacao": [-8.7700, -63.9100], "demanda": [20], "tempo_servico": 300},
                    {"id": 4, "localizacao": [-8.7400, -63.9200], "demanda": [25], "tempo_servico": 300},
                    {"id": 5, "localizacao": [-8.7800, -63.8800], "demanda": [30], "tempo_servico": 300}
                ]
            }
        )
        
        data = response.json()
        
        if data.get('sucesso'):
            print(f"\n✓ Rotas otimizadas com sucesso!")
            print(f"\nResumo:")
            print(f"  Distância total: {data['resumo']['distancia_total_km']} km")
            print(f"  Tempo total: {data['resumo']['tempo_total_minutos']:.1f} minutos")
            print(f"  Entregas realizadas: {data['resumo']['entregas_realizadas']}")
            print(f"  Entregas não atribuídas: {data['resumo']['entregas_nao_atribuidas']}")
            
            print(f"\nRotas:")
            for rota in data['rotas']:
                print(f"\n  Veículo {rota['veiculo_id']}:")
                print(f"    Distância: {rota['distancia_km']} km")
                print(f"    Tempo: {rota['tempo_minutos']:.1f} minutos")
                print(f"    Paradas: {len(rota['paradas'])}")
                
                for i, parada in enumerate(rota['paradas'], 1):
                    print(f"      {i}. Entrega #{parada['entrega_id']} em {parada['localizacao']}")
        else:
            print(f"✗ Erro: {data.get('erro')}")
            
    except Exception as e:
        print(f"✗ Erro ao otimizar: {e}")


def otimizar_multiplas_equipes():
    """Exemplo: 3 veículos com 10 entregas"""
    print("\n" + "=" * 50)
    print("Exemplo 3: Múltiplas Equipes")
    print("3 veículos, 10 entregas")
    print("=" * 50)
    
    try:
        response = requests.post(
            f"{BASE_URL}/otimizar",
            json={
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
                    {"id": 1, "localizacao": [-8.7500, -63.9000], "demanda": [10], "tempo_servico": 300},
                    {"id": 2, "localizacao": [-8.7600, -63.8900], "demanda": [8], "tempo_servico": 300},
                    {"id": 3, "localizacao": [-8.7700, -63.9100], "demanda": [12], "tempo_servico": 300},
                    {"id": 4, "localizacao": [-8.7400, -63.9200], "demanda": [15], "tempo_servico": 300},
                    {"id": 5, "localizacao": [-8.7800, -63.8800], "demanda": [20], "tempo_servico": 300},
                    {"id": 6, "localizacao": [-8.7550, -63.9050], "demanda": [5], "tempo_servico": 300},
                    {"id": 7, "localizacao": [-8.7650, -63.8950], "demanda": [18], "tempo_servico": 300},
                    {"id": 8, "localizacao": [-8.7750, -63.9150], "demanda": [22], "tempo_servico": 300},
                    {"id": 9, "localizacao": [-8.7450, -63.9250], "demanda": [7], "tempo_servico": 300},
                    {"id": 10, "localizacao": [-8.7850, -63.8850], "demanda": [13], "tempo_servico": 300}
                ]
            }
        )
        
        data = response.json()
        
        if data.get('sucesso'):
            print(f"\n✓ Rotas otimizadas com sucesso!")
            print(f"\nResumo Geral:")
            print(f"  Distância total: {data['resumo']['distancia_total_km']} km")
            print(f"  Tempo total: {data['resumo']['tempo_total_minutos']:.1f} minutos")
            print(f"  Entregas realizadas: {data['resumo']['entregas_realizadas']}")
            
            print(f"\nDistribuição por Veículo:")
            for rota in data['rotas']:
                print(f"\n  Veículo {rota['veiculo_id']}:")
                print(f"    Distância: {rota['distancia_km']} km")
                print(f"    Tempo: {rota['tempo_minutos']:.1f} minutos")
                print(f"    Entregas: {len(rota['paradas'])}")
        else:
            print(f"✗ Erro: {data.get('erro')}")
            
    except Exception as e:
        print(f"✗ Erro ao otimizar: {e}")


def obter_coordenadas_referencia():
    """Obtém coordenadas de cidades de Rondônia"""
    print("\n" + "=" * 50)
    print("Coordenadas de Referência")
    print("=" * 50)
    
    try:
        response = requests.get(f"{BASE_URL}/coordenadas")
        data = response.json()
        
        print("\nCidades de Rondônia:")
        for cidade, coords in data['cidades'].items():
            print(f"  {cidade.replace('_', ' ').title()}: {coords}")
            
    except Exception as e:
        print(f"✗ Erro ao obter coordenadas: {e}")


def main():
    """Função principal"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 58 + "║")
    print("║" + "  VROOM + OSRM - Exemplos de Uso".center(58) + "║")
    print("║" + "  Sistema de Otimização de Rotas".center(58) + "║")
    print("║" + " " * 58 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # Verificar se os serviços estão online
    if not verificar_status():
        print("\n✗ Os serviços não estão disponíveis!")
        print("  Execute: ./scripts/start.sh")
        return
    
    # Executar exemplos
    calcular_rota_simples()
    otimizar_entregas_simples()
    otimizar_multiplas_equipes()
    obter_coordenadas_referencia()
    
    print("\n" + "=" * 50)
    print("✓ Todos os exemplos foram executados!")
    print("=" * 50)
    print("\nPróximos passos:")
    print("  1. Acesse o dashboard: http://localhost:8080")
    print("  2. Leia a documentação: docs/GUIA_USO.md")
    print("  3. Adapte os exemplos para seus dados")
    print()


if __name__ == "__main__":
    main()
