@echo off
rem Atalho para Windows: rabiscast.cmd <comando> [argumentos]   (ex.: rabiscast.cmd narrar jv roteiro.txt)
docker compose -f "%~dp0docker-compose.yml" run --rm studio %*
