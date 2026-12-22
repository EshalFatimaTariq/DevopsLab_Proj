#!/usr/bin/env bash
set -euo pipefail
cd /opt/232033_DEVOPS
git pull origin main
docker compose up -d --build
docker compose ps
