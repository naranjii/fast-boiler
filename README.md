
### → 🇵🇹 / 🇧🇷

# FastAPI Template


Template minimalista FastAPI com:
- Estrutura base de app
- Health check
- Docker + Docker Compose
- Virtualenv local

## Iniciar ambiente e API

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
### Docker
```bash
docker-compose up --build
```
### Health check:
```bash
GET /health
```
---
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
