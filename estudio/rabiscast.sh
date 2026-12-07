#!/bin/bash
# Atalho para Mac/Linux: ./estudio/rabiscast.sh <comando> [argumentos]
exec docker compose -f "$(dirname "$0")/docker-compose.yml" run --rm studio "$@"
