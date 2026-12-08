# Estúdio Rabiscast (no seu computador)

Gera vídeos no estilo Rabiscast (caderno rabiscado, apresentador Linkon) com **voz gratuita da Microsoft** (edge-tts).
Tudo roda dentro do Docker, então funciona igual no Windows, Mac e Linux.

## 1. Instalar (uma vez)
1. Instale o **Docker Desktop**: https://www.docker.com/products/docker-desktop e abra ele.
2. Baixe este repositório (`git clone` ou "Download ZIP") e abra um terminal dentro da pasta.
3. Construa o estúdio (demora uns 10 min, só na primeira vez):
   - Windows: `estudio\rabiscast.cmd echo pronto`
   - Mac/Linux: `./estudio/rabiscast.sh echo pronto`

Daqui para frente use `rabiscast` = `estudio\rabiscast.cmd` (Windows) ou `./estudio/rabiscast.sh` (Mac/Linux).

## 2. Fazer um vídeo
```
rabiscast narrar xx roteiro.txt                 # voz Microsoft -> narração (precisa de internet)
rabiscast preparar xx                           # transcreve e gera episodios/xx/words.js (tempo de cada palavra)
```
Depois monte `episodios/xx/segs.js`, `extra.json` e `mk.sh` (copie de `episodios/lk/` e adapte; o guia está em
`estudio/COMO-FAZER-UM-EPISODIO.md` — é o trabalho que o Claude faz por você: abra a pasta com o Claude Code e peça
"faça o episódio xx"). Então:
```
rabiscast capa xx                               # capa (cadastre o episódio em episodios/capa/capa-ep.html)
rabiscast renderizar xx                         # ~7-10 min -> episodios/xx/rabiscast-xx.mp4
```
Vozes pt-BR: `--voz pt-BR-AntonioNeural` (padrão, homem), `pt-BR-FranciscaNeural`, `pt-BR-ThalitaMultilingualNeural`.
Ajustes: `--ritmo +10%` (mais rápido), `--tom -5Hz` (mais grave). Lista: `rabiscast narrar --vozes`.

Voz **offline e sem limite** (Piper, não precisa de internet): `rabiscast narrar xx roteiro.txt --motor piper`.

## Observações
- O `edge-tts` só precisa de internet na hora de narrar; o resto roda offline.
- Se você já tem a narração pronta (de qualquer lugar), pule o `narrar` e use `rabiscast preparar xx caminho/arquivo.mp3`
  (o arquivo precisa estar dentro desta pasta do projeto).
- A voz Microsoft é mais "lida" que a do ElevenLabs: use frases curtas e pontuação para dar ritmo.
- Os arquivos temporários ficam em `estudio/trabalho/` (pode apagar para liberar espaço).
