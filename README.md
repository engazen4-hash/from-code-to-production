# Calculator - From Code to Production

A small calculator web API built with Python and Flask, packaged with Docker,
tested with GitHub Actions and monitored with Prometheus and Grafana.

Team: Ahmed Rafat and Mohamed Erdogan (ESOF401))

## Tools
- **Docker and Docker Compose**: package and run the system
- **GitHub Actions**: install, test and package on every push
- **Prometheus and Grafana**: collect and show the metrics

## How to run
```bash
git clone https://github.com/engazen4-hash/from-code-to-production.git
cd from-code-to-production
docker compose up -d --build
```

- Application: http://localhost:5000/health
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (first login: admin / admin)

## Try it
```bash
curl "http://localhost:5000/calculate?op=add&a=5&b=3"
curl "http://localhost:5000/calculate?op=divide&a=5&b=0"
```
Operations: add, subtract, multiply, divide.

## Grafana dashboard
1. Add a Prometheus data source with the URL `http://prometheus:9090`.
2. Go to Dashboards > New > Import and upload `grafana-dashboard.json`.

## Run the tests
```bash
pip install -r requirements.txt
python -m pytest
```

## Stop
```bash
docker compose down
```