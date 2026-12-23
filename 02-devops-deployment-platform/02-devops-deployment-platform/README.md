# Déploiement et supervision d'une API
Service FastAPI minimal avec Docker, pipeline GitHub Actions, manifestes Kubernetes et métriques Prometheus.

- Lancer : `docker compose up --build`
- API : http://localhost:8000/ ; santé : `/health` ; métriques : `/metrics`
- Prometheus : http://localhost:9090
- Tests : `pip install -r requirements.txt && pytest -q`
- Kubernetes (cluster local) : `kubectl apply -f k8s/` puis `kubectl port-forward svc/devops-demo 8000:80`

La CI exécute les tests et construit l'image. Le push vers un registre et le déploiement cloud ne sont pas activés : ils nécessitent des secrets et un cluster configurés.
