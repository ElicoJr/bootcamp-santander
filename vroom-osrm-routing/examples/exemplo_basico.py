"""
Exemplo básico de uso da API de Roteirização
Demonstra como criar um problema simples com uma garagem, duas equipes e vários serviços
"""

import requests
import json
from typing import Dict, Any

# URL da API
API_URL = "http://localhost:8000"


def criar_problema_basico() -> Dict[str, Any]:
    """
    Cria um problema básico de roteirização
    """
    problema = {
        "garagens": [
            {
                "id": "garagem_1",
                "nome": "Garagem Centro - São Paulo",
                "location": {
                    "longitude": -46.6333,
                    "latitude": -23.5505
                }
            }
        ],
        "equipes": [
            {
                "id": "equipe_1",
                "nome": "Equipe A - Manutenção",
                "garagem_id": "garagem_1",
                "vehicle_type": "car",
                "capacidade": [100],
                "skills": [1, 2],  # Habilidades: elétrica e hidráulica
                "time_window": {
                    "start": 480,   # 8:00 AM (em minutos desde meia-noite)
                    "end": 1020     # 5:00 PM
                }
            },
            {
                "id": "equipe_2",
                "nome": "Equipe B - Instalação",
                "garagem_id": "garagem_1",
                "vehicle_type": "van",
                "capacidade": [150],
                "skills": [1, 3],  # Habilidades: elétrica e instalação
                "time_window": {
                    "start": 480,
                    "end": 1020
                }
            }
        ],
        "servicos": [
            {
                "id": "servico_1",
                "nome": "Manutenção Elétrica - Paulista",
                "location": {
                    "longitude": -46.6566,
                    "latitude": -23.5629
                },
                "duracao": 45,  # minutos
                "demanda": [1],
                "prioridade": 80,
                "skills": [1],  # Requer habilidade elétrica
                "time_windows": [
                    {
                        "start": 540,  # 9:00 AM
                        "end": 720     # 12:00 PM
                    }
                ]
            },
            {
                "id": "servico_2",
                "nome": "Reparo Hidráulico - Vila Mariana",
                "location": {
                    "longitude": -46.6388,
                    "latitude": -23.5880
                },
                "duracao": 60,
                "demanda": [1],
                "prioridade": 90,
                "skills": [2],  # Requer habilidade hidráulica
                "time_windows": [
                    {
                        "start": 480,  # 8:00 AM
                        "end": 660     # 11:00 AM
                    }
                ]
            },
            {
                "id": "servico_3",
                "nome": "Instalação - Pinheiros",
                "location": {
                    "longitude": -46.6911,
                    "latitude": -23.5629
                },
                "duracao": 90,
                "demanda": [2],
                "prioridade": 70,
                "skills": [3],  # Requer habilidade de instalação
            },
            {
                "id": "servico_4",
                "nome": "Manutenção Preventiva - Itaim",
                "location": {
                    "longitude": -46.6822,
                    "latitude": -23.5880
                },
                "duracao": 30,
                "demanda": [1],
                "prioridade": 50,
                "skills": [1],
            },
            {
                "id": "servico_5",
                "nome": "Emergência Elétrica - Moema",
                "location": {
                    "longitude": -46.6644,
                    "latitude": -23.6050
                },
                "duracao": 40,
                "demanda": [1],
                "prioridade": 100,  # Alta prioridade
                "skills": [1],
            }
        ]
    }
    
    return problema


def verificar_status():
    """Verifica se os serviços estão online"""
    print("🔍 Verificando status dos serviços...")
    
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ API está online")
        else:
            print("❌ API está offline")
            return False
    except Exception as e:
        print(f"❌ Erro ao conectar com API: {e}")
        return False
    
    try:
        response = requests.get(f"{API_URL}/osrm/status", timeout=5)
        status = response.json()
        if status.get("status") == "online":
            print("✅ OSRM está online")
        else:
            print("❌ OSRM está offline")
            return False
    except Exception as e:
        print(f"❌ Erro ao verificar OSRM: {e}")
        return False
    
    try:
        response = requests.get(f"{API_URL}/vroom/status", timeout=5)
        status = response.json()
        if status.get("status") == "online":
            print("✅ VROOM está online")
        else:
            print("❌ VROOM está offline")
            return False
    except Exception as e:
        print(f"❌ Erro ao verificar VROOM: {e}")
        return False
    
    return True


def roteirizar(problema: Dict[str, Any]):
    """Envia problema para roteirização"""
    print("\n📊 Enviando problema para roteirização...")
    print(f"   - {len(problema['garagens'])} garagem(ns)")
    print(f"   - {len(problema['equipes'])} equipe(s)")
    print(f"   - {len(problema['servicos'])} serviço(s)")
    
    try:
        response = requests.post(
            f"{API_URL}/roteirizar",
            json=problema,
            timeout=60
        )
        
        if response.status_code == 200:
            resultado = response.json()
            print("\n✅ Roteirização concluída com sucesso!")
            print(f"   - Tempo de computação: {resultado['tempo_computacao']:.2f}s")
            print(f"   - Custo total: {resultado['custo_total']:.2f} km")
            print(f"   - Serviços não atendidos: {len(resultado['servicos_nao_atendidos'])}")
            
            print("\n📍 Rotas geradas:")
            for i, rota in enumerate(resultado['rotas'], 1):
                print(f"\n   Rota {i}: {rota['equipe_nome']}")
                print(f"   - Serviços: {len(rota['servicos'])}")
                print(f"   - Distância: {rota['distancia_total']:.2f} km")
                print(f"   - Tempo: {rota['tempo_total']} minutos")
                print(f"   - Sequência: {' → '.join(rota['servicos'])}")
            
            if resultado['servicos_nao_atendidos']:
                print(f"\n⚠️  Serviços não atendidos:")
                for servico_id in resultado['servicos_nao_atendidos']:
                    print(f"   - {servico_id}")
            
            return resultado
        else:
            print(f"❌ Erro na roteirização: {response.status_code}")
            print(f"   {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Erro ao roteirizar: {e}")
        return None


def main():
    """Função principal"""
    print("=" * 60)
    print("🚗 Exemplo Básico de Roteirização com VROOM+OSRM")
    print("=" * 60)
    
    # Verificar status
    if not verificar_status():
        print("\n⚠️  Certifique-se de que os serviços estão rodando:")
        print("   docker-compose up -d")
        return
    
    # Criar problema
    problema = criar_problema_basico()
    
    # Roteirizar
    resultado = roteirizar(problema)
    
    if resultado:
        # Salvar resultado
        with open("resultado_roteirizacao.json", "w", encoding="utf-8") as f:
            json.dump(resultado, f, indent=2, ensure_ascii=False)
        print("\n💾 Resultado salvo em: resultado_roteirizacao.json")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
