"""Ep. 5, "O que tem no saco preto?": as falas, na ordem do roteiro aprovado pela dona em 16/12/2026
(studio/gibilandia/ep05-o-que-tem-no-saco-preto.md). (número, quem, texto, direção só desta fala)."""
FALAS = [
    (1, "dona", "Três da manhã e eu aqui pensando o que era aquele saco preto.", "de madrugada, sem dormir, encucada"),
    (2, "dona", "Ninguém sai de uma festa com caviar de graça pra carregar lixo.", "para a câmera"),
    (3, "valentina", "Oi, Dona Gibi! A gente tá de férias e meu pai mandou a gente conhecer os vizinhos.", "emburrada, entediada"),
    (4, "enzo", "Castigo.", "emburrado"),
    (5, "dona", "Entrem, coitadinhos! Querem ver um filme? Tenho tudo em videocassete.", "carinhosa e animada"),
    (6, "valentina", "Vídeo o quê?", "sem entender"),
    (7, "enzo", "É um aplicativo?", "sem entender"),
    (8, "dona", "É uma fita. A gente colocava no aparelho e, no fim, tinha que rebobinar.", "explicando com paciência"),
    (9, "valentina", "Rebobinar é tipo atualizar?", "sem entender"),
    (10, "dona", "Estudam na Suíça e não sabem rebobinar.", "para a câmera, inconformada"),
    (11, "dona", "A doutora! Fiquem aí. Não mexam na minha fita da novela!", "pula da cadeira, afobada"),
    (12, "leo", "Dona Gibi, eu só saí pra comprar pão.", "reclamando, sendo puxado"),
    (13, "dona", "Comprou uma aventura. Abaixa!", "mandona, empolgada"),
    (14, "leo", "A gente não cabe atrás desse poste.", ""),
    (15, "dona", "Encolhe a barriga.", "mandona"),
    (16, "leo", "Que cheiro é esse?", "com nojo"),
    (17, "bia", "Bom trabalho, moitas. Amor, cadê o pão?", "passando de bicicleta, humor seco"),
    (18, "leo", "Eu não te conheço.", "disfarçando, entre os dentes"),
    (19, "dona", "É agora. Se sair um pé dali, a gente liga pra polícia.", "cochichando de tensão, mas bem audível"),
    (20, "leo", "Se sair um pé dali, Dona Gibi, eu vou é sair correndo daqui!", "cochichando com medo, mas bem audível"),
    (21, "leo", "Dona Gibi... é adubo.", "aliviado e sem graça"),
    (22, "dona", "Adubo?", "surpresa, decepcionada"),
    (23, "clara", "As minhas flores precisam de muito... nutriente.", "sussurrando, calma, sem se virar"),
    (24, "dona", "Ela falou com a gente?", "congelada de medo, baixinho, mas bem audível"),
    (25, "clara", "Querem levar um pouquinho?", "sussurrando, sorrindo"),
    (26, "leo", "Não, muito obrigado! Eu sou pai de pet, não de planta.", "apavorado, falando rápido"),
    (27, "dona", "Adubo. Só adubo. E eu achando que a moça era perigosa.", "suspirando aliviada"),
    (28, "dona", "Que nutriente é esse?", "desconfiada, devagar"),
    (29, "dona", "A minha samambaia tá precisando, mas eu não vou perguntar. Se inscreve e ativa as notificações pra não perder o próximo capítulo.", "para a câmera"),
    (30, "valentina", "Dona Gibi, a gente atualizou a sua fita.", "inocente, orgulhosa"),
    # depois da fita: a pergunta para os comentários (ideia da dona, 16/12/2026; gravada no Live)
    (31, "dona", "Qual personagem você quer fofocar no próximo episódio? Deixa aqui nos comentários sobre qual morador você quer saber.", "para a câmera"),
]


def de(quem):
    return [(n, t, d) for n, q, t, d in FALAS if q == quem]
