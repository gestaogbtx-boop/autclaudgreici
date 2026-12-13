# Passagem do Studio de Estilos para a sessão no computador

Cole tudo abaixo na conversa nova do Claude Code, no app do Claude para computador.

---

Olá! Você vai continuar o meu projeto "Studio de Estilos", que comecei numa sessão na nuvem. Responda sempre em português do Brasil.

## 1. Onde está tudo

- **Caderno dos estúdios**: https://claude.ai/artifact/Dbbc471ngf8eSGGNE7B6td
  Leia com a ferramenta read_artifact e siga SÓ a aba "Studio de Estilos". Ela tem todas as regras, decisões e a pauta. As outras abas são de outros estúdios: não use nada delas.
  Sempre que algo for decidido ou feito, atualize essa aba na hora (edit_version, só entre os marcadores `ABA:studio-de-estilos INICIO` e `FIM`).
- **Código e vídeos**: repositório GitHub `gestaogbtx-boop/autclaudgreici`, branch `claude/focused-thompson-qlkk7t`, pasta `studio/`.
  Se a pasta ainda não estiver no computador, clone e entre na branch:
  ```
  git clone https://github.com/gestaogbtx-boop/autclaudgreici.git
  cd autclaudgreici
  git checkout claude/focused-thompson-qlkk7t
  ```
  Arquivos principais:
  - `studio/codigo/recorte_papel.py`: desenha os estilos 2D por código (ESTILO=quadrinhos usa contorno preto de 3 px).
  - `studio/codigo/historia_quadrinhos.py`: a primeira historinha em quadrinhos, "O balão fujão".
  - `studio/teste-10-estilos.mp4` e `studio/historia-quadrinhos-balao.mp4`: os testes já aprovados.

## 2. O que já está decidido

- **Este estúdio usa SOMENTE o estilo história em quadrinhos**, com contorno preto fino (3 px). Os outros estilos escolhidos (anime anos 90, recorte de papel e maquete) ficam para outros estúdios.
- **Público jovem e adulto, nada infantil.** O objetivo é a monetização no YouTube. A meta é crescer como o MrBeast.
- **Formato de referência**: canais como o Storybooth, com histórias reais contadas em primeira pessoa e animadas em 2D chapado. Vídeo de referência: https://www.youtube.com/watch?v=lNcUj82ldlM
- **Nome e formato do canal**: a ideia mais recente da dona é **Gibilândia**, uma cidade inteira em quadrinhos, com vários moradores e histórias que se cruzam (visitas, mudança, namoro, casamento, bairros, doença e tratamento, ansiedade, ASMR). As pessoas assistem para acompanhar a cidade, como numa novela. A **Dona Gibi** é moradora e o rosto da marca, e "Gibizeira" pode virar um quadro de humor estilo stand-up. O nome final do canal (Gibilândia ou Dona Gibi) e a lista de moradores ainda estão em aberto: veja a aba do caderno.
- **Produção grátis**: tudo é desenhado e animado por código (Python, PIL, ffmpeg). Sem créditos pagos sem o "sim" da dona.
- **Voz**: a mesma do Family Channel, Aoede (Gemini), no tom carinhoso. Para o ASMR, Aoede sussurrando.
- **Nunca usar áudio, imagem ou vídeo de outros criadores.** Eles servem só como exemplo de estilo.

## 3. Por que mudamos para o computador

Na nuvem, o YouTube bloqueia o acesso (pede para provar que não é robô). Aqui, use o seu navegador (Claude Browser) para abrir os vídeos de referência, tirar prints das cenas e ler as descrições. Você não escuta áudio: só vê as imagens.

## 4. Próximos passos, nesta ordem

1. Ler a aba "Studio de Estilos" do caderno.
2. Abrir no navegador e tirar prints destes dois vídeos de referência, para copiar o ESTILO (nunca o conteúdo):
   - Storybooth: https://www.youtube.com/watch?v=lNcUj82ldlM (traço, cores, rostos, cenários, como a boca mexe).
   - ASMR de dentista: https://www.youtube.com/watch?v=EEF0pg9hSpQ (enquadramento, o que a pessoa faz, ritmo, objetos).
3. **Teste de 1 minuto do ASMR de dentista em quadrinhos**: criar a personagem dentista, com a câmera no lugar do paciente. Etapas: recepção calma, luvas, a luz acendendo, instrumentos, "exame" com sussurros, final calmo. Sons próprios, gerados por código ou de bancos grátis com licença liberada. Mostrar a personagem para a dona aprovar antes de animar tudo.
4. **Cena de teste no estilo Storybooth** com uma história real, contada em primeira pessoa: a da Juliane Koepcke (1971), que sobreviveu à queda de um avião na Amazônia peruana. Conferir os fatos em fontes confiáveis antes do roteiro.
5. Gravar a voz com a Aoede, como no Family Channel, e montar.

## 5. Regras da dona

- Pedir confirmação antes de instalar qualquer programa novo no computador.
- Prévias só pelo chat. Nada vai para o Drive ou é agendado sem aprovação.
- Em toda ideia nova da dona, sugerir melhorias ou alternativas.
- Nunca pedir senhas ou chaves no chat.
