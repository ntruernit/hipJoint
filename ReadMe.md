# Hip Joint Model & Orchestrate Agents

Dieses Projekt implementiert ein System zur Vorhersage von Anforderungen für Hüftimplantate basierend auf Patienten-Vitaldaten. Es besteht aus einem Python-basierten Vorhersagemodell (bereitgestellt als FastAPI-Service) und einer Integration in IBM Watsonx Orchestrate über Agenten.

## Projektübersicht

Das System analysiert Patientendaten (wie Alter, Knochendichte, anatomische Maße) und gibt Empfehlungen für:
- **Produkttyp**: Zementiert, Zementfrei oder Kurzschaft.
- **Größe**: Empfohlene Cup-Größe und Schaftdurchmesser.

### Architektur

- **Model Service** (`model/`): Ein FastAPI-Service, der die medizinische Logik kapselt.
    - `model/main.py`: Enthält die Logik (`mock_model`) und die API-Endpunkte.
    - `Dockerfile`: Zum Erstellen eines Docker-Images für den Service.
- **Watsonx Orchestrate Integration** (`adk/`): Definitionen für Agenten und Skills.
    - `adk/agents/`: YAML-Konfigurationen für verschiedene Agenten (Lager, Patient, Vorhersage, Koordinator).
    - `adk/knowledge/`: Definitionen für Wissensdokumente (z.B. Lagerstand, Patienteninformationen).
    - `adk/tools/`: OpenAPI-Spezifikationen für die Tools.

## Voraussetzungen

- **Python 3.11** (für lokale Entwicklung)
- **Docker** (zum Bauen und Ausführen des Containers)
- **IBM Watsonx Orchestrate SDK/CLI** (für die Verwaltung der Skills und Agenten)

## Installation & Setup

### 1. Model Service starten

#### Lokal (mit Python)
```bash
cd model
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8080
```

#### Mit Docker
```bash
# Image bauen
docker build -t hipjoint-model .

# Container starten
docker run -p 8080:8080 hipjoint-model
```
Der Service ist dann unter `http://localhost:8080` erreichbar. Die API-Dokumentation (Swagger UI) finden Sie unter `http://localhost:8080/docs`.

### 2. Orchestrate Umgebung einrichten

Kopieren Sie die Beispiel-Konfiguration und passen Sie die Werte an:

```bash
cp _activateEnv.example.sh _activateEnv.sh
# Bearbeiten Sie _activateEnv.sh und fügen Sie Ihre SERVICE_URL und API_KEY ein.
```

Aktivieren Sie die Umgebung:

```bash
source _activateEnv.sh
```

### 3. Deployment (Cloud Engine)

Das Model sollte als **Serverless Application** in **IBM Cloud Code Engine** bereitgestellt werden, bevor die Assets importiert werden.

1.  **Container erstellen und pushen**: Erstellen Sie das Docker-Image und laden Sie es in Ihre Container Registry hoch.
2.  **Anwendung erstellen**: Erstellen Sie eine Anwendung in Code Engine, die dieses Image verwendet.
3.  **URL aktualisieren**:
    Nach dem Deployment erhalten Sie eine öffentliche URL für Ihre Anwendung (z.B. `https://hipjointinference.xyz.codeengine.appdomain.cloud`).
    
    > [!IMPORTANT]
    > Sie müssen diese URL in der Datei `adk/tools/predictHipJoint.openApi.json` unter `servers.url` eintragen, damit Watsonx Orchestrate den Service korrekt aufrufen kann.

### 4. Assets importieren

Verwenden Sie das Skript `_importAssets.sh`, um die Agenten, Skills und andere Assets in Ihre Orchestrate-Umgebung zu laden. Dies nutzt die konfigurierte URL.

```bash
./_importAssets.sh
```

## Nutzung

Ein Beispielaufruf an den lokalen Model-Service:

```bash
curl -X 'POST' \
  'http://localhost:8080/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "knochendichte_t_score": -1.5,
  "alter": 65,
  "aktivitaets_level": "Mittel",
  "acetabulum_messung_mm": 52.4,
  "femur_kanal_messung_mm": 14.2
}'
```

Antwort:
```json
{
  "required_type": "Zementfrei",
  "min_cup_size": 54,
  "target_shaft_dia": 14
}
```
