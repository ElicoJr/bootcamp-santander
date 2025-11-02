#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API Flask para VROOM + OSRM - Otimização de Rotas em Rondônia
Desenvolvido para facilitar o uso sem conhecimento prévio de APIs
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os
from datetime import datetime

app = Flask(__name__, static_folder='web', static_url_path='')
CORS(app)

# Configurações
OSRM_URL = os.getenv('OSRM_URL', 'http://osrm:5000')
VROOM_URL = os.getenv('VROOM_URL', 'http://vroom:3000')

# Coordenadas de referência em Rondônia
RONDONIA_COORDS = {
    'porto_velho': [-8.7619, -63.9039],
    'ji_parana': [-10.8847, -61.9511],
    'ariquemes': [-9.9133, -63.0408],
    'vilhena': [-12.7406, -60.1458],
    'cacoal': [-11.4386, -61.4472]
}


@app.route('/')
def index():
    """Página inicial com dashboard"""
    return send_from_directory('web', 'index.html')


@app.route('/api/status')
def status():
    """Verifica o status de todos os serviços"""
    status_info = {
        'timestamp': datetime.now().isoformat(),
        'servicos': {}
    }
    
    # Verificar OSRM
    try:
        response = requests.get(f'{OSRM_URL}/route/v1/driving/-63.9039,-8.7619;-61.9511,-10.8847', timeout=5)
        status_info['servicos']['osrm'] = {
            'status': 'online' if response.status_code == 200 else 'erro',
            'url': OSRM_URL
        }
    except Exception as e:
        status_info['servicos']['osrm'] = {
            'status': 'offline',
            'erro': str(e)
        }
    
    # Verificar VROOM
    try:
        response = requests.get(f'{VROOM_URL}', timeout=5)
        status_info['servicos']['vroom'] = {
            'status': 'online' if response.status_code in [200, 405] else 'erro',
            'url': VROOM_URL
        }
    except Exception as e:
        status_info['servicos']['vroom'] = {
            'status': 'offline',
            'erro': str(e)
        }
    
    return jsonify(status_info)


@app.route('/api/rota', methods=['POST'])
def calcular_rota():
    """
    Calcula uma rota simples entre dois pontos
    
    Exemplo de requisição:
    {
        "origem": [-8.7619, -63.9039],
        "destino": [-10.8847, -61.9511]
    }
    """
    try:
        dados = request.json
        origem = dados.get('origem')
        destino = dados.get('destino')
        
        if not origem or not destino:
            return jsonify({'erro': 'Origem e destino são obrigatórios'}), 400
        
        # Formato OSRM: longitude,latitude
        coords = f"{origem[1]},{origem[0]};{destino[1]},{destino[0]}"
        
        response = requests.get(
            f'{OSRM_URL}/route/v1/driving/{coords}',
            params={'overview': 'full', 'geometries': 'geojson'}
        )
        
        if response.status_code == 200:
            resultado = response.json()
            rota = resultado['routes'][0]
            
            return jsonify({
                'sucesso': True,
                'distancia_km': round(rota['distance'] / 1000, 2),
                'tempo_minutos': round(rota['duration'] / 60, 2),
                'geometria': rota['geometry']
            })
        else:
            return jsonify({'erro': 'Erro ao calcular rota', 'detalhes': response.text}), 500
            
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@app.route('/api/otimizar', methods=['POST'])
def otimizar_rotas():
    """
    Otimiza rotas para múltiplas equipes e entregas
    
    Exemplo de requisição:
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
    """
    try:
        dados = request.json
        
        # Construir requisição VROOM
        vroom_request = {
            "vehicles": [],
            "jobs": [],
            "options": {
                "g": True  # Retornar geometria
            }
        }
        
        # Processar veículos
        for veiculo in dados.get('veiculos', []):
            vroom_vehicle = {
                "id": veiculo['id'],
                "start": [veiculo['inicio'][1], veiculo['inicio'][0]],  # lon, lat
                "end": [veiculo['fim'][1], veiculo['fim'][0]],
                "capacity": veiculo.get('capacidade', [100])
            }
            vroom_request["vehicles"].append(vroom_vehicle)
        
        # Processar entregas/jobs
        for entrega in dados.get('entregas', []):
            vroom_job = {
                "id": entrega['id'],
                "location": [entrega['localizacao'][1], entrega['localizacao'][0]],
                "delivery": entrega.get('demanda', [1]),
                "service": entrega.get('tempo_servico', 300)
            }
            vroom_request["jobs"].append(vroom_job)
        
        # Enviar para VROOM
        response = requests.post(f'{VROOM_URL}', json=vroom_request, timeout=30)
        
        if response.status_code == 200:
            resultado = response.json()
            
            # Formatar resposta de forma mais amigável
            resposta_formatada = {
                'sucesso': True,
                'resumo': {
                    'custo_total': resultado['summary']['cost'],
                    'distancia_total_km': round(resultado['summary']['distance'] / 1000, 2),
                    'tempo_total_minutos': round(resultado['summary']['duration'] / 60, 2),
                    'tempo_servico_minutos': round(resultado['summary']['service'] / 60, 2),
                    'entregas_realizadas': resultado['summary']['delivery'][0] if resultado['summary']['delivery'] else 0,
                    'entregas_nao_atribuidas': len(resultado.get('unassigned', []))
                },
                'rotas': []
            }
            
            # Processar cada rota de veículo
            for rota in resultado['routes']:
                rota_formatada = {
                    'veiculo_id': rota['vehicle'],
                    'distancia_km': round(rota['distance'] / 1000, 2),
                    'tempo_minutos': round(rota['duration'] / 60, 2),
                    'paradas': []
                }
                
                for step in rota['steps']:
                    if step['type'] == 'job':
                        rota_formatada['paradas'].append({
                            'entrega_id': step['job'],
                            'localizacao': step['location'][::-1],  # lat, lon
                            'chegada': step.get('arrival'),
                            'tempo_servico': step.get('service', 0)
                        })
                
                resposta_formatada['rotas'].append(rota_formatada)
            
            # Entregas não atribuídas
            if resultado.get('unassigned'):
                resposta_formatada['entregas_nao_atribuidas'] = [
                    {'id': job['id'], 'motivo': job.get('reason', 'Desconhecido')}
                    for job in resultado['unassigned']
                ]
            
            return jsonify(resposta_formatada)
        else:
            return jsonify({'erro': 'Erro ao otimizar rotas', 'detalhes': response.text}), 500
            
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@app.route('/api/coordenadas')
def coordenadas_referencia():
    """Retorna coordenadas de referência em Rondônia"""
    return jsonify({
        'cidades': RONDONIA_COORDS,
        'formato': 'As coordenadas estão no formato [latitude, longitude]'
    })


@app.route('/api/exemplo/simples')
def exemplo_simples():
    """Retorna um exemplo de requisição simples"""
    return jsonify({
        'descricao': 'Exemplo de cálculo de rota simples entre Porto Velho e Ji-Paraná',
        'endpoint': '/api/rota',
        'metodo': 'POST',
        'corpo': {
            'origem': RONDONIA_COORDS['porto_velho'],
            'destino': RONDONIA_COORDS['ji_parana']
        }
    })


@app.route('/api/exemplo/otimizacao')
def exemplo_otimizacao():
    """Retorna um exemplo de requisição de otimização"""
    return jsonify({
        'descricao': 'Exemplo de otimização com 2 veículos e 5 entregas em Porto Velho',
        'endpoint': '/api/otimizar',
        'metodo': 'POST',
        'corpo': {
            'veiculos': [
                {
                    'id': 1,
                    'inicio': RONDONIA_COORDS['porto_velho'],
                    'fim': RONDONIA_COORDS['porto_velho'],
                    'capacidade': [100]
                },
                {
                    'id': 2,
                    'inicio': RONDONIA_COORDS['porto_velho'],
                    'fim': RONDONIA_COORDS['porto_velho'],
                    'capacidade': [100]
                }
            ],
            'entregas': [
                {'id': 1, 'localizacao': [-8.7500, -63.9000], 'demanda': [10], 'tempo_servico': 300},
                {'id': 2, 'localizacao': [-8.7600, -63.8900], 'demanda': [15], 'tempo_servico': 300},
                {'id': 3, 'localizacao': [-8.7700, -63.9100], 'demanda': [20], 'tempo_servico': 300},
                {'id': 4, 'localizacao': [-8.7400, -63.9200], 'demanda': [25], 'tempo_servico': 300},
                {'id': 5, 'localizacao': [-8.7800, -63.8800], 'demanda': [30], 'tempo_servico': 300}
            ]
        }
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
