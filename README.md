# Passa a Bola - IoT (Sprint 3) — Pacote Completo

**Equipe:** Felipe Bernardes , Guilherme Romero , Vinicius Ribeiro , Gabriel Juarez


(Edite os nomes no arquivo se quiser.)

## Resumo
Plataforma IoT para coletar e transmitir telemetria e eventos de partidas do futebol feminino em tempo real. Dados são publicados via MQTT, processados na borda (Node-RED) e disponibilizados via API/dashboard (FastAPI + InfluxDB + Grafana).

## Entregáveis (pronto neste pacote)
- README.md (este arquivo)
- `docker-compose.yml` com Mosquitto, Node-RED, Backend, InfluxDB e Grafana
- `backend/` com Dockerfile, requirements.txt e `app.py` (FastAPI)
- `mqtt/simulator.py` simulador de dispositivos
- `node-red/flow.json` fluxo pronto para importar no Node-RED
- `docs/video_script.txt` roteiro para vídeo ≤ 3 minutos
- `docs/architecture.png` diagrama da arquitetura (imagem gerada automaticamente)
- `tests/test_simulator.py` teste de exemplo
- Checklist e instruções passo-a-passo para rodar e gravar demo

## Arquitetura (alta-nível)
Veja `docs/architecture.png`.

Fluxo: **Dispositivos (MQTT) → Broker (Mosquitto) → Node-RED (processamento/enriquecimento) → Backend (FastAPI) → InfluxDB → Grafana / Frontend**

## Tecnologias
- MQTT: Eclipse Mosquitto
- Edge: Node-RED
- Backend: FastAPI (Python)
- DB: InfluxDB (timeseries) + SQLite (opcional)
- Dashboard: Grafana
- Orquestração: Docker Compose
- Simulador: Python (paho-mqtt)

## Como executar (rápido)
1. Extraia o ZIP
2. `cd passa_a_bola_iot_complete`
3. `docker compose up --build -d`
4. Importar `node-red/flow.json` no Node-RED (`http://localhost:1880`)
5. Rodar simulador: `python mqtt/simulator.py --broker localhost --interval 1.0 --player p7 --team t2`
6. Ver backend: `http://localhost:8000/health` e `http://localhost:8000/api/events/latest`
7. Grafana: `http://localhost:3000` (admin/admin)

## Como gravar a demo (siga `docs/video_script.txt`)

## Observações finais
- Substitua os nomes reais dos integrantes no README antes de subir para o Git.
- Se for usar dados reais de atletas, adquira consentimento e siga normas de privacidade.
