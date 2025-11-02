import os
import time
from typing import Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx

from models import (
    ProblemaRoteirizacao,
    ResultadoRoteirizacao,
    Rota,
    Garagem,
    Equipe,
    Servico
)

# Configurações
VROOM_URL = os.getenv("VROOM_URL", "http://localhost:3000")
OSRM_URL = os.getenv("OSRM_URL", "http://localhost:5000")

# Inicializar FastAPI
app = FastAPI(
    title="API de Roteirização VROOM+OSRM",
    description="API para roteirização de serviços com múltiplas equipes e garagens",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Endpoint raiz"""
    return {
        "message": "API de Roteirização VROOM+OSRM",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "roteirizar": "/roteirizar (POST)",
            "osrm_status": "/osrm/status",
            "vroom_status": "/vroom/status"
        }
    }


@app.get("/health")
async def health():
    """Health check"""
    return {"status": "healthy"}


@app.get("/osrm/status")
async def osrm_status():
    """Verificar status do OSRM"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{OSRM_URL}/health", timeout=5.0)
            return {
                "status": "online" if response.status_code == 200 else "offline",
                "url": OSRM_URL
            }
    except Exception as e:
        return {
            "status": "offline",
            "url": OSRM_URL,
            "error": str(e)
        }


@app.get("/vroom/status")
async def vroom_status():
    """Verificar status do VROOM"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{VROOM_URL}/health", timeout=5.0)
            return {
                "status": "online" if response.status_code == 200 else "offline",
                "url": VROOM_URL
            }
    except Exception as e:
        return {
            "status": "offline",
            "url": VROOM_URL,
            "error": str(e)
        }


def converter_para_vroom(problema: ProblemaRoteirizacao) -> Dict[str, Any]:
    """
    Converte o problema de roteirização para o formato VROOM
    """
    # Criar mapa de garagens
    garagens_map = {g.id: g for g in problema.garagens}
    
    # Converter veículos (equipes)
    vehicles = []
    for equipe in problema.equipes:
        garagem = garagens_map.get(equipe.garagem_id)
        if not garagem:
            raise ValueError(f"Garagem {equipe.garagem_id} não encontrada para equipe {equipe.id}")
        
        vehicle = {
            "id": int(equipe.id.replace("equipe_", "")) if equipe.id.startswith("equipe_") else hash(equipe.id) % 10000,
            "profile": equipe.vehicle_type.value,
            "start": [garagem.location.longitude, garagem.location.latitude],
            "end": [garagem.location.longitude, garagem.location.latitude],
            "capacity": equipe.capacidade,
        }
        
        if equipe.skills:
            vehicle["skills"] = equipe.skills
        
        if equipe.time_window:
            vehicle["time_window"] = [equipe.time_window.start, equipe.time_window.end]
        
        vehicles.append(vehicle)
    
    # Converter jobs (serviços)
    jobs = []
    for servico in problema.servicos:
        job = {
            "id": int(servico.id.replace("servico_", "")) if servico.id.startswith("servico_") else hash(servico.id) % 10000,
            "location": [servico.location.longitude, servico.location.latitude],
            "service": servico.duracao * 60,  # Converter minutos para segundos
            "delivery": servico.demanda,
            "priority": servico.prioridade,
        }
        
        if servico.skills:
            job["skills"] = servico.skills
        
        if servico.time_windows:
            job["time_windows"] = [
                [tw.start * 60, tw.end * 60]  # Converter minutos para segundos
                for tw in servico.time_windows
            ]
        
        jobs.append(job)
    
    # Montar problema VROOM
    vroom_problem = {
        "vehicles": vehicles,
        "jobs": jobs,
        "options": {
            "g": True  # Retornar geometria das rotas
        }
    }
    
    # Adicionar opções customizadas se fornecidas
    if problema.opcoes:
        vroom_problem["options"].update(problema.opcoes)
    
    return vroom_problem


def converter_de_vroom(vroom_response: Dict[str, Any], problema: ProblemaRoteirizacao) -> ResultadoRoteirizacao:
    """
    Converte a resposta do VROOM para o formato da API
    """
    # Criar mapas para lookup
    equipes_map = {e.id: e for e in problema.equipes}
    servicos_map = {s.id: s for s in problema.servicos}
    
    # Processar rotas
    rotas = []
    for route in vroom_response.get("routes", []):
        vehicle_id = route["vehicle"]
        
        # Encontrar equipe correspondente
        equipe = None
        for e in problema.equipes:
            equipe_num = int(e.id.replace("equipe_", "")) if e.id.startswith("equipe_") else hash(e.id) % 10000
            if equipe_num == vehicle_id:
                equipe = e
                break
        
        if not equipe:
            continue
        
        # Extrair serviços da rota
        servicos_ids = []
        for step in route.get("steps", []):
            if step["type"] == "job":
                job_id = step["job"]
                # Encontrar serviço correspondente
                for s in problema.servicos:
                    servico_num = int(s.id.replace("servico_", "")) if s.id.startswith("servico_") else hash(s.id) % 10000
                    if servico_num == job_id:
                        servicos_ids.append(s.id)
                        break
        
        rota = Rota(
            equipe_id=equipe.id,
            equipe_nome=equipe.nome,
            servicos=servicos_ids,
            distancia_total=route.get("distance", 0) / 1000,  # Converter metros para km
            tempo_total=route.get("duration", 0) // 60,  # Converter segundos para minutos
            geometria=route.get("geometry")
        )
        rotas.append(rota)
    
    # Identificar serviços não atendidos
    servicos_atendidos = set()
    for rota in rotas:
        servicos_atendidos.update(rota.servicos)
    
    servicos_nao_atendidos = [
        s.id for s in problema.servicos
        if s.id not in servicos_atendidos
    ]
    
    # Calcular custo total
    custo_total = sum(rota.distancia_total for rota in rotas)
    
    return ResultadoRoteirizacao(
        sucesso=vroom_response.get("code") == 0,
        rotas=rotas,
        servicos_nao_atendidos=servicos_nao_atendidos,
        custo_total=custo_total,
        tempo_computacao=vroom_response.get("summary", {}).get("computing_times", {}).get("total", 0) / 1000,
        detalhes=vroom_response.get("summary")
    )


@app.post("/roteirizar", response_model=ResultadoRoteirizacao)
async def roteirizar(problema: ProblemaRoteirizacao):
    """
    Endpoint principal para roteirização
    
    Recebe um problema com garagens, equipes e serviços,
    e retorna as rotas otimizadas para cada equipe.
    """
    try:
        inicio = time.time()
        
        # Validações básicas
        if not problema.equipes:
            raise HTTPException(status_code=400, detail="Nenhuma equipe fornecida")
        
        if not problema.servicos:
            raise HTTPException(status_code=400, detail="Nenhum serviço fornecido")
        
        if not problema.garagens:
            raise HTTPException(status_code=400, detail="Nenhuma garagem fornecida")
        
        # Converter para formato VROOM
        vroom_problem = converter_para_vroom(problema)
        
        # Enviar para VROOM
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{VROOM_URL}",
                json=vroom_problem,
                timeout=300.0  # 5 minutos de timeout
            )
            
            if response.status_code != 200:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Erro no VROOM: {response.text}"
                )
            
            vroom_response = response.json()
        
        # Converter resposta
        resultado = converter_de_vroom(vroom_response, problema)
        
        # Adicionar tempo total de processamento
        resultado.tempo_computacao = time.time() - inicio
        
        return resultado
        
    except httpx.RequestError as e:
        raise HTTPException(
            status_code=503,
            detail=f"Erro ao conectar com VROOM: {str(e)}"
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro interno: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
