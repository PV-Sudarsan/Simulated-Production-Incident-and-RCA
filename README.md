# Simulated Production Incident and RCA

This package gives you a local buggy app that randomly fails so you can reproduce an issue, collect logs, and write an RCA.

## Prerequisites
- Docker
- Docker Compose plugin
- curl

## Start the buggy app
```bash
cd assessment7_incident_rca_simulation
docker compose up -d --build
docker compose ps
```

## Reproduce the issue
```bash
chmod +x scripts/reproduce.sh scripts/capture_logs.sh
./scripts/reproduce.sh http://localhost:5007/process 100
```

## Capture logs
```bash
./scripts/capture_logs.sh incident_logs.txt
```

## Verify app health
```bash
curl http://localhost:5007/health
curl http://localhost:5007/process
```

## RCA submission files included
- `RCA_TEMPLATE.md`
- `FIX_PROPOSAL.md`

## Stop the app
```bash
docker compose down
```
