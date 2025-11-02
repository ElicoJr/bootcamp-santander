"""
Exemplo avançado: Múltiplas garagens e equipes
Demonstra um cenário com várias garagens em diferentes locais e múltiplas equipes
"""

import requests
import json
from typing import Dict, Any

API_URL = "http://localhost:8000"


def criar_problema_multiplas_garagens() -> Dict[str, Any]:
    """
    Cria um problema com múltiplas garagens em diferentes regiões
    """
    problema = {
        "garagens": [
            {
                "id": "garagem_1",
                "nome": "Garagem Zona Sul - São Paulo",
                "location": {
                    "longitude": -46.6644,
                    "latitude": -23.6050
                }
            },
            {
                "id": "garagem_2",
                "nome": "Garagem Zona Oeste - São Paulo",
                "location": {
                    "longitude": -46.7311,
                    "latitude": -23.5629
                }
            },
            {
                "id": "garagem_3",
                "nome": "Garagem Centro - São Paulo",
                "location": {
                    "longitude": -46.6333,
                    "latitude": -23.5505
                }
            }
        ],
        "equipes": [
            # Equipes da Garagem Zona Sul
            {
                "id": "equipe_1",
                "nome": "Equipe Sul A - Elétrica",
                "garagem_id": "garagem_1",
                "vehicle_type": "car",
                "capacidade": [100],
                "skills": [1],  # Elétrica
                "time_window": {
                    "start": 480,   # 8:00 AM
                    "end": 1020     # 5:00 PM
                }
            },
            {
                "id": "equipe_2",
                "nome": "Equipe Sul B - Hidráulica",
                "garagem_id": "garagem_1",
                "vehicle_type": "van",
                "capacidade": [120],
                "skills": [2],  # Hidráulica
                "time_window": {
                    "start": 480,
                    "end": 1020
                }
            },
            # Equipes da Garagem Zona Oeste
            {
                "id": "equipe_3",
                "nome": "Equipe Oeste A - Multifuncional",
                "garagem_id": "garagem_2",
                "vehicle_type": "truck",
                "capacidade": [200],
                "skills": [1, 2, 3],  # Todas as habilidades
                "time_window": {
                    "start": 420,   # 7:00 AM
                    "end": 1080     # 6:00 PM
                }
            },
            {
                "id": "equipe_4",
                "nome": "Equipe Oeste B - Instalação",
                "garagem_id": "garagem_2",
                "vehicle_type": "van",
                "capacidade": [150],
                "skills": [3],  # Instalação
                "time_window": {
                    "start": 480,
                    "end": 1020
                }
            },
            # Equipes da Garagem Centro
            {
                "id": "equipe_5",
                "nome": "Equipe Centro A - Emergência",
                "garagem_id": "garagem_3",
                "vehicle_type": "car",
                "capacidade": [80],
                "skills": [1, 2],  # Elétrica e Hidráulica
                "time_window": {
                    "start": 360,   # 6:00 AM
                    "end": 1140     # 7:00 PM
                }
            }
        ],
        "servicos": [
            # Serviços Zona Sul
            {
                "id": "servico_1",
                "nome": "Manutenção Elétrica - Moema",
                "location": {"longitude": -46.6644, "latitude": -23.6050},
                "duracao": 45,
                "demanda": [1],
                "prioridade": 80,
                "skills": [1]
            },
            {
                "id": "servico_2",
                "nome": "Reparo Hidráulico - Brooklin",
                "location": {"longitude": -46.6955, "latitude": -23.6050},
                "duracao": 60,
                "demanda": [1],
                "prioridade": 90,
                "skills": [2]
            },
            {
                "id": "servico_3",
                "nome": "Instalação - Vila Olímpia",
                "location": {"longitude": -46.6866, "latitude": -23.5955},
                "duracao": 90,
                "demanda": [2],
                "prioridade": 70,
                "skills": [3]
            },
            # Serviços Zona Oeste
            {
                "id": "servico_4",
                "nome": "Manutenção - Pinheiros",
                "location": {"longitude": -46.6911, "latitude": -23.5629},
                "duracao": 50,
                "demanda": [1],
                "prioridade": 75,
                "skills": [1]
            },
            {
                "id": "servico_5",
                "nome": "Instalação - Butantã",
                "location": {"longitude": -46.7311, "latitude": -23.5629},
                "duracao": 120,
                "demanda": [3],
                "prioridade": 85,
                "skills": [3]
            },
            {
                "id": "servico_6",
                "nome": "Reparo - Lapa",
                "location": {"longitude": -46.7044, "latitude": -23.5280},
                "duracao": 40,
                "demanda": [1],
                "prioridade": 60,
                "skills": [2]
            },
            # Serviços Centro
            {
                "id": "servico_7",
                "nome": "Emergência - Sé",
                "location": {"longitude": -46.6333, "latitude": -23.5505},
                "duracao": 30,
                "demanda": [1],
                "prioridade": 100,
                "skills": [1],
                "time_windows": [
                    {"start": 360, "end": 600}  # 6:00 AM - 10:00 AM
                ]
            },
            {
                "id": "servico_8",
                "nome": "Manutenção - República",
                "location": {"longitude": -46.6433, "latitude": -23.5455},
                "duracao": 45,
                "demanda": [1],
                "prioridade": 70,
                "skills": [1]
            },
            {
                "id": "servico_9",
                "nome": "Instalação - Consolação",
                "location": {"longitude": -46.6566, "latitude": -23.5505},
                "duracao": 80,
                "demanda": [2],
                "prioridade": 65,
                "skills": [3]
            },
            # Serviços Zona Leste
            {
                "id": "servico_10",
                "nome": "Manutenção - Tatuapé",
                "location": {"longitude": -46.5755, "latitude": -23.5405},
                "duracao": 55,
                "demanda": [1],
                "prioridade": 75,
                "skills": [1]
            },
            {
                "id": "servico_11",
                "nome": "Reparo - Mooca",
                "location": {"longitude": -46.5955, "latitude": -23.5555},
                "duracao": 65,
                "demanda": [1],
                "prioridade": 80,
                "skills": [2]
            },
            # Serviços Zona Norte
            {
                "id": "servico_12",
                "nome": "Instalação - Santana",
                "location": {"longitude": -46.6288, "latitude": -23.5055},
                "duracao": 100,
                "demanda": [3],
                "prioridade": 70,
                "skills": [3]
            }
        ],
        "opcoes": {
            "g": True  # Retornar geometria das rotas
        }
    }
    
    return problema


def exibir_estatisticas(resultado: Dict[str, Any]):
    """Exibe estatísticas detalhadas do resultado"""
    print("\n" + "=" * 60)
    print("📊 ESTATÍSTICAS DA ROTEIRIZAÇÃO")
    print("=" * 60)
    
    # Estatísticas gerais
    total_servicos = len(resultado['rotas'][0]['servicos']) if resultado['rotas'] else 0
    for rota in resultado['rotas'][1:]:
        total_servicos += len(rota['servicos'])
    
    print(f"\n📈 Resumo Geral:")
    print(f"   - Total de rotas: {len(resultado['rotas'])}")
    print(f"   - Serviços atendidos: {total_servicos}")
    print(f"   - Serviços não atendidos: {len(resultado['servicos_nao_atendidos'])}")
    print(f"   - Distância total: {resultado['custo_total']:.2f} km")
    print(f"   - Tempo de computação: {resultado['tempo_computacao']:.2f}s")
    
    # Estatísticas por rota
    print(f"\n🚗 Detalhes por Equipe:")
    for i, rota in enumerate(resultado['rotas'], 1):
        print(f"\n   [{i}] {rota['equipe_nome']}")
        print(f"       - Serviços: {len(rota['servicos'])}")
        print(f"       - Distância: {rota['distancia_total']:.2f} km")
        print(f"       - Tempo total: {rota['tempo_total']} min")
        if rota['servicos']:
            print(f"       - Sequência:")
            for j, servico_id in enumerate(rota['servicos'], 1):
                print(f"         {j}. {servico_id}")
    
    # Serviços não atendidos
    if resultado['servicos_nao_atendidos']:
        print(f"\n⚠️  Serviços Não Atendidos ({len(resultado['servicos_nao_atendidos'])}):")
        for servico_id in resultado['servicos_nao_atendidos']:
            print(f"   - {servico_id}")
    
    print("\n" + "=" * 60)


def main():
    """Função principal"""
    print("=" * 60)
    print("🏢 Exemplo: Múltiplas Garagens e Equipes")
    print("=" * 60)
    
    # Verificar status
    print("\n🔍 Verificando serviços...")
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code != 200:
            print("❌ API não está disponível")
            return
        print("✅ Serviços online")
    except Exception as e:
        print(f"❌ Erro: {e}")
        print("\n⚠️  Execute: docker-compose up -d")
        return
    
    # Criar problema
    print("\n📋 Criando problema de roteirização...")
    problema = criar_problema_multiplas_garagens()
    
    print(f"   - {len(problema['garagens'])} garagens")
    print(f"   - {len(problema['equipes'])} equipes")
    print(f"   - {len(problema['servicos'])} serviços")
    
    # Roteirizar
    print("\n⏳ Processando roteirização...")
    try:
        response = requests.post(
            f"{API_URL}/roteirizar",
            json=problema,
            timeout=120
        )
        
        if response.status_code == 200:
            resultado = response.json()
            print("✅ Roteirização concluída!")
            
            # Exibir estatísticas
            exibir_estatisticas(resultado)
            
            # Salvar resultado
            filename = "resultado_multiplas_garagens.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(resultado, f, indent=2, ensure_ascii=False)
            print(f"\n💾 Resultado salvo em: {filename}")
            
        else:
            print(f"❌ Erro: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Erro ao roteirizar: {e}")


if __name__ == "__main__":
    main()
