#!/usr/bin/env python3
"""Alinha o roteiro v5 ao áudio da narração (por pausas) e gera cenas.py."""
import subprocess, re, json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.environ.get("VOICE", os.path.join(HERE, "audio", "narracao-v5.mp3"))
CENAS_OUT = os.environ.get("CENAS", "cenas.json")

# (cena, [textos na tela: '|' quebra linha, *amarelo*, _vermelho_]) – um item por frase falada
ROT_V5 = [
 ("calmar",  ["Março de | *2024*"]),
 ("login",   ["Um engenheiro percebe | que o login no computador", "dele está *meio segundo* | mais lento", "Só isso."]),
 ("ataque",  ["E essa pequena lentidão | evitou o que poderia", "ter sido um dos | *maiores ataques*", "da história da internet"]),
 ("engenh",  ["O engenheiro se chamava | *Andres Freund*", "e trabalhava | na *Microsoft*"]),
 ("cpu",     ["Ele testava um sistema Linux", "quando notou que o *SSH* | gastava mais processador"]),
 ("lupa",    ["Foi puxando o fio...", "e encontrou *código escondido*", "num programa que quase | ninguém conhece: o *XZ Utils*"]),
 ("compacta",["O XZ é uma ferramenta | simples", "de *compactar* arquivos"]),
 ("servidor",["Mas está dentro de boa | parte dos sistemas *Linux*", "inclusive nos servidores | que sustentam *bancos*", "empresas e *governos*"]),
 ("porta",   ["E o código criava | uma _porta dos fundos_", "quem tivesse | a *chave certa*", "entraria sem | precisar de senha"]),
 ("ampulh",  ["Só que ninguém invadiu nada.", "Quem planejou isso | jogou o _jogo longo_"]),
 ("commits", ["Um desenvolvedor | chamado *Jia Tan*", "apareceu no projeto | por volta de *2021*", "ajudando com | pequenas correções"]),
 ("confianca",["Educado, constante, | sempre útil", "E durante quase | *dois anos*...", "foi ganhando _confiança_"]),
 ("esgotado",["O criador do XZ, | *Lasse Collin*", "mantinha o projeto sozinho | e estava _esgotado_"]),
 ("pressao", ["Contas estranhas | começaram a pressioná-lo", "cobrando atualizações", "e pedindo um | *novo responsável*"]),
 ("chave",   ["Ele cedeu.", "E deu a *Jia Tan* | o poder de *publicar*", "novas versões | do programa"]),
 ("testes",  ["Foi aí que | o plano andou.", "O código foi escondido | em *arquivos de teste*", "e entrou nas versões | *5.6.0* e *5.6.1*", "Alguns sistemas Linux | já tinham começado a usar"]),
 ("mapa",    ["Se ninguém tivesse notado...", "a porta dos fundos chegaria | a _milhões de servidores_"]),
 ("relogio2",["Mas os atacantes erraram | em um detalhe", "o código era pesado demais. | Por *meio segundo*"]),
 ("misterio",["Até hoje, ninguém sabe | quem é *Jia Tan*", "O nome provavelmente | é falso", "Alguns suspeitam de um | grupo apoiado por governo", "Mas _nada_ foi provado"]),
 ("pastas",  ["Esse é só um dos | muitos *arquivos*", "que abrimos por aqui"]),
 ("cta",     ["Se você gosta | desse conteúdo", "*segue o Operação Sigilo*", "e vem ver os *mistérios*, | as *operações secretas*", "e casos reais que | tentaram _esconder_"]),
]
ROT_ATAQUE = [  # "~" no início = o trecho começa logo depois de uma pausa real da voz
 ("contador5",["Cinco ataques *hackers*", "~Em um único mês", "~E todos contra | alvos do *Brasil*"]),
 ("calnov",   ["Em *novembro* de *2026*", "~o país viu uma sequência | que ninguém esperava"]),
 ("mapabr",   ["*Tesouro Nacional*, | Caixa Vida e Previdência", "~*Petrobras*, *Inep* | e o *Porto de Santos*"]),
 ("mira",     ["Dinheiro público, | previdência, energia", "educação e comércio exterior...", "todos _na mira_"]),
 ("videos",   ["Se você acompanhou | os vídeos da *Caixa*", "e do *Porto* aqui no canal", "~já sabe como isso começa"]),
 ("padrao",   ["Mas agora não é | mais um caso isolado", "~É um _padrão_"]),
 ("tesouro",  ["O ataque ao *Tesouro Nacional* | foi um dos mais graves", "~A invasão atingiu | *30 mil* cadastros"]),
 ("pix",      ["~e *4 mil* chaves Pix", "~E uma chave Pix é | o *caminho direto*", "até o *dinheiro* de alguém"]),
 ("caixa",    ["A *Caixa Vida e Previdência* | também entrou na lista"]),
 ("petrobras",["E a *Petrobras*, uma das", "maiores empresas do país", "~foi outro _alvo_"]),
 ("enem",     ["Teve ainda o *Inep*, | o órgão responsável pelo *Enem*", "~Houve *tentativas de ataque* | no segundo dia de provas", "~Em pleno dia de prova", "~com os candidatos dependendo | de tudo funcionar"]),
 ("porto",    ["E o quinto alvo | foi o *Porto de Santos*", "~por onde passa boa parte | do *comércio* do Brasil", "com o mundo"]),
 ("cinco",    ["*Cinco* alvos.", "~*Cinco* setores diferentes.", "~*Trinta* dias."]),
 ("investig", ["_Coincidência?_", "~O que se sabe é que todos", "aconteceram no mesmo *mês*", "~Se existe uma ligação entre eles", "~isso ainda precisa | ser *investigado*"]),
 ("porta",    ["Mas uma lição se repete:", "~os hackers não precisam | derrubar o país inteiro", "~Basta encontrar | uma *porta aberta*"]),
 ("trio",     ["Uma *senha fraca*", "~Um *sistema* sem atualização", "~Um *funcionário* distraído"]),
 ("pastas",   ["Esse é só um dos | muitos *arquivos*", "que abrimos por aqui"]),
 ("cta2",     ["Se você gosta | desse tipo de conteúdo", "~*segue o Operação Sigilo*", "e vem ver os *mistérios*, | as *operações secretas*", "e os casos reais que | tentaram _esconder_"]),
]
ROT_HACKER = [
 ("alvo",    ["Esse é o novo jeito | de um *hacker* invadir"]),
 ("app",     ["Começa com um | _app_ feito na pressa"]),
 ("app2",    ["Publicado em | *minutos* com IA"]),
 ("cadeado", ["E *sem proteção*... | _qualquer um_ entra"]),
 ("entrev",  ["Ou numa _entrevista_ | de emprego *falsa*"]),
 ("entrev2", ["O recrutador pede | que você *instale* algo"]),
 ("malic",   ["Esse programa é o | _vírus_"]),
 ("codigo",  ["Você copia um código | e cola no projeto"]),
 ("arquivos",["Vê seus *arquivos*, | *senhas* e *clientes*"]),
 ("relogio", ["Tudo isso em | _poucos minutos_"]),
 ("calend",  ["A empresa leva | *semanas* pra perceber"]),
 ("escudo",  ["Como se proteger? | *Três regras*"]),
 ("celular", ["Um: verificação | em _duas etapas_"]),
 ("download",["Dois: *nunca instale* | nada de desconhecidos"]),
 ("lupa",    ["Três: *revise* todo | código antes de colar"]),
 ("cta",     ["*Operação Sigilo* | segue e fique _à frente_"]),
]
ROT_BETS = [
 ("numero", "R$ 4,3 BI|MOVIMENTADOS", ["*R$ 4,3 bilhões*", "~movimentados com golpes | digitais, _bets_ e _cripto_"]),
 ("data", "24|NOVEMBRO 2026", ["Em 24 de novembro | de 2026", "~a PF faz *3 operações* | ao mesmo tempo"]),
 ("dicas", "NARCO AZIMUT III;NARCO ORIENTE;NARCO ALICERCE", ["*Narco Azimut III*, | *Narco Oriente*", "e *Narco Alicerce*"]),
 ("estados", "72|MANDADOS", ["Cerca de *130 agentes*", "~e *72 mandados* | em vários estados e no DF"]),
 ("deposito", "", ["O começo de tudo | é um _golpe_", "Vítimas depositavam | em *bets*", "e tinham dificuldade | para _sacar_"]),
 ("vaga", "", ["~Outras caíam em falsas vagas | de trabalho no *exterior*"]),
 ("cadeia", "GOLPE>CONTA>EMPRESA DE FACHADA>CRIPTO>EXTERIOR", ["Depois, o dinheiro | precisava _sumir_", "~*Empresas de fachada*, | transferências e *cripto*", "no Brasil | e no exterior"]),
 ("dicas", "LAVAGEM DE DINHEIRO;ASSOCIAÇÃO CRIMINOSA;EVASÃO DE DIVISAS", ["É a *lavagem de dinheiro*", "Podem responder por *lavagem*, | *associação criminosa*", "~e *evasão de divisas*"]),
 ("carimbo", "INVESTIGADOS|NOMES NÃO DIVULGADOS", ["~Os nomes ainda | não foram divulgados"]),
 ("carimbo", "JUSTIÇA|BENS BLOQUEADOS", ["A Justiça mandou *bloquear* | bens e valores", "~na casa dos *bilhões*"]),
 ("scan", "INVESTIGAÇÃO EM ANDAMENTO", ["~A investigação _continua_", "para descobrir outros | *envolvidos*"]),
 ("dicas", "DESCONFIE DE BET QUE TRAVA O SAQUE;VAGA NO EXTERIOR QUE PEDE DINHEIRO É GOLPE;GANHO FÁCIL É ISCA", ["Como se proteger?", "~Desconfie de bet que | _trava o saque_", "Vaga no exterior que | pede dinheiro? _Golpe_", "~Promessa de ganho fácil | é _isca_"]),
 ("cadeia", "GOLPE>CONTA>EMPRESA>CRIPTO>EXTERIOR", ["O crime digital hoje | não é só roubar senha", "~É uma *cadeia inteira*", "golpe, conta, empresa, | *cripto* e exterior"]),
 ("pastas", "", ["Esse é só um dos | muitos *arquivos*", "que abrimos por aqui"]),
 ("cta2", "", ["Se você gosta | desse tipo de conteúdo", "~*segue o Operação Sigilo*", "e vem ver os *mistérios*, | as *operações secretas*", "e os casos reais que | tentaram _esconder_"]),
]
ROT_STUXNET = [
 ("data", "JUN|2010", ["Junho de *2010*", "~uma empresa de segurança | analisa um programa _estranho_", "Parecia mais um vírus", "~Não era"]),
 ("zeroday", "", ["Ele usava *4 falhas inéditas* | do Windows", "~algo _raríssimo_ | num único ataque", "Não queria roubar | senha nem dinheiro"]),
 ("scan", "SISTEMAS INDUSTRIAIS SIEMENS", ["Procurava sistemas | industriais da *Siemens*"]),
 ("pendrive", "", ["O alvo: *Natanz*, | usina de urânio do Irã", "isolada da internet | para ninguém entrar", "~Mas o vírus _entrou_", "~Provavelmente por | um *pendrive*"]),
 ("centrifuga", "", ["Fazia as centrífugas | girarem _fora do controle_", "enquanto os painéis | mostravam *tudo normal*", "~De *mil* destruídas | a quase *duas mil* paradas"]),
 ("espalha", "", ["Mas o vírus _escapou_ | de Natanz", "e foi assim que | foi *descoberto*"]),
 ("carimbo", "STUXNET|AUTORIA NÃO ASSUMIDA", ["Quem criou? | Nenhum país _assumiu_", "~Em 2012, o *New York Times* | citou EUA e Israel"]),
 ("carimbo", "OPERAÇÃO JOGOS OLÍMPICOS|NUNCA CONFIRMADO", ["~Operação *Jogos Olímpicos*", "~Mas nunca foi _confirmado_"]),
 ("carimbo", "STUXNET • 2010|1ª ARMA CIBERNÉTICA", ["A *primeira arma* | *cibernética* conhecida", "~Código que _quebra máquinas_"]),
 ("pastas", "", ["Esse é só um dos | muitos *arquivos*", "que abrimos por aqui"]),
 ("cta2", "", ["Se você gosta | desse tipo de conteúdo", "~*segue o Operação Sigilo*", "e vem ver os *mistérios*, | as *operações secretas*", "e os casos reais que | tentaram _esconder_"]),
]
ROT_COLONIAL = [
 ("data", "7|MAIO 2021", ["*7 de maio de 2021*", "~uma empresa desliga | o _próprio oleoduto_"]),
 ("oleoduto", "", ["Mais de *8 mil km* | de dutos", "~*45%* do combustível | da costa leste dos EUA", "~O motivo: um _ataque hacker_"]),
 ("resgate", "", ["*Ransomware*: dados | sequestrados e _resgate_", "O grupo: *DarkSide*"]),
 ("autent", "", ["A entrada: uma *VPN antiga*", "sem *autenticação* | em dois fatores", "~Uma senha. _Só isso._"]),
 ("moedas", "75 BITCOINS", ["A empresa pagou | *75 bitcoins*", "~mais de *US$ 4 milhões*", "~5 dias depois, | o oleoduto _volta_"]),
 ("postos", "", ["Postos _sem gasolina_", "e corrida para | *encher o tanque*"]),
 ("numero", "63|BITCOINS RECUPERADOS", ["Em junho, a Justiça dos EUA | _virou o jogo_", "recuperou *63 bitcoins*, | ~cerca de *US$ 2,3 milhões*", "~O DarkSide _fechou as portas_"]),
 ("carimbo", "RANSOMWARE|SEM PLANO", ["O presidente admitiu: | _sem plano_ para ransomware", "~Uma *porta aberta* | travou um _oleoduto inteiro_"]),
 ("pastas", "", ["Esse é só um dos | muitos *arquivos*", "que abrimos por aqui"]),
 ("cta2", "", ["Se você gosta | desse tipo de conteúdo", "~*segue o Operação Sigilo*", "e vem ver os *mistérios*, | as *operações secretas*", "e os casos reais que | tentaram _esconder_"]),
]

NARR_BETS = [
 "Quatro bilhões e trezentos milhões de reais. Foi o que grupos investigados pela Polícia Federal movimentaram com golpes digitais, bets e criptomoedas.",
 "No dia vinte e quatro de novembro de dois mil e vinte e seis, a PF fez três operações ao mesmo tempo:",
 "Narco Azimut Três, Narco Oriente e Narco Alicerce.",
 "Foram cerca de cento e trinta agentes e setenta e dois mandados, em vários estados e no Distrito Federal.",
 "E tudo começa com um golpe que pode ter acontecido com alguém que você conhece. Segundo a investigação, vítimas eram levadas a depositar dinheiro em bets, e depois tinham dificuldade para sacar.",
 "Outras caíam em falsas vagas de trabalho no exterior.",
 "Depois, o dinheiro precisava sumir. A PF diz que os grupos usavam empresas de fachada, transferências bancárias e criptomoedas, no Brasil e no exterior, para esconder a origem do dinheiro.",
 "É o que se chama de lavagem de dinheiro. Os investigados podem responder por lavagem, associação criminosa e evasão de divisas.",
 "Os nomes ainda não foram divulgados.",
 "A Justiça também mandou bloquear bens e valores na casa dos bilhões.",
 "E a investigação continua, para descobrir outros envolvidos e entender como esse dinheiro circulava.",
 "Como se proteger? Desconfie de bet que trava o saque. Vaga no exterior que pede dinheiro é golpe. E promessa de ganho fácil é isca.",
 "Porque o crime digital de hoje não é só roubar senha. É montar uma cadeia inteira: golpe, conta, empresa, criptomoeda e exterior.",
 "Esse é só um dos muitos arquivos que abrimos por aqui.",
 "Se você gosta desse tipo de conteúdo, segue o Operação Sigilo e vem ver os mistérios, as operações secretas e os casos reais que tentaram esconder.",
]
NARR_STUXNET = [
 "Junho de dois mil e dez. Uma empresa de segurança analisa um programa estranho que se espalhava por computadores. Parecia mais um vírus. Não era.",
 "Ele usava quatro falhas inéditas do Windows, as chamadas zero-day. Algo raríssimo num único ataque. E não queria roubar senha, nem dinheiro.",
 "Ele procurava um tipo específico de equipamento: sistemas industriais da Siemens.",
 "O alvo era Natanz, a usina onde o Irã enriquecia urânio. Um lugar isolado da internet, justamente para ninguém entrar. Acredita-se que o vírus tenha entrado por um pendrive.",
 "Lá dentro, segundo as análises técnicas, ele fazia as centrífugas girarem fora do controle, enquanto os painéis mostravam que estava tudo normal. As estimativas variam: de cerca de mil centrífugas destruídas a quase duas mil fora de operação.",
 "Mas o vírus escapou de Natanz e se espalhou. E foi assim que ele foi descoberto.",
 "Quem criou? Nenhum país assumiu. Em dois mil e doze, o jornal New York Times publicou que seria uma operação dos Estados Unidos e de Israel,",
 "chamada Jogos Olímpicos. Mas isso nunca foi confirmado oficialmente.",
 "O Stuxnet é considerado a primeira arma cibernética conhecida. A prova de que um código pode quebrar máquinas no mundo real.",
 "Esse é só um dos muitos arquivos que abrimos por aqui.",
 "Se você gosta desse tipo de conteúdo, segue o Operação Sigilo e vem ver os mistérios, as operações secretas e os casos reais que tentaram esconder.",
]
NARR_COLONIAL = [
 "Sete de maio de dois mil e vinte e um. Uma empresa que quase ninguém conhece desliga o próprio oleoduto.",
 "A Colonial Pipeline tem mais de oito mil quilômetros de dutos e leva cerca de quarenta e cinco por cento do combustível da costa leste dos Estados Unidos. O motivo do desligamento? Um ataque hacker.",
 "Era um ransomware: um programa que sequestra os dados e exige um resgate. O grupo por trás se chamava DarkSide.",
 "Anos de investimento em tecnologia, e a porta de entrada, segundo o presidente da empresa no Senado, foi uma conexão VPN antiga que não tinha autenticação em dois fatores. Ou seja: uma senha, e só.",
 "Para voltar a operar, a empresa pagou o resgate: setenta e cinco bitcoins, mais de quatro milhões de dólares. Cinco dias depois, o oleoduto voltou a funcionar.",
 "Nesse tempo, postos ficaram sem gasolina e muita gente correu para encher o tanque.",
 "Mas a história teve uma virada. Em junho, o Departamento de Justiça dos Estados Unidos recuperou pouco mais de sessenta e três bitcoins, cerca de dois milhões e trezentos mil dólares. E o DarkSide anunciou que estava fechando as portas.",
 "O presidente da empresa admitiu que não havia um plano para esse tipo de ataque. Uma porta aberta travou um oleoduto inteiro.",
 "Esse é só um dos muitos arquivos que abrimos por aqui.",
 "Se você gosta desse tipo de conteúdo, segue o Operação Sigilo e vem ver os mistérios, as operações secretas e os casos reais que tentaram esconder.",
]
ROT_BETS = [(*e, n) for e, n in zip(ROT_BETS, NARR_BETS)]
ROT_STUXNET = [(*e, n) for e, n in zip(ROT_STUXNET, NARR_STUXNET)]
ROT_COLONIAL = [(*e, n) for e, n in zip(ROT_COLONIAL, NARR_COLONIAL)]
ROT = {"ataque": ROT_ATAQUE, "hacker": ROT_HACKER, "bets": ROT_BETS, "stuxnet": ROT_STUXNET, "colonial": ROT_COLONIAL}.get(os.environ.get("ROTEIRO"), ROT_V5)
BONUS = float(os.environ.get('BONUS', '0'))
def clean(t): return re.sub(r"[*_|]", "", t).replace("  ", " ").strip()

def silences():
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", AUDIO, "-af", "silencedetect=noise=-33dB:d=" + os.environ.get("SILD", "0.3"), "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUDIO]))
    return list(zip(st, en[:len(st)])), dur

def syl(text):
    t = clean(text).lower(); n = 0
    for tok in t.split():
        tok = tok.strip(".,:;!?…")
        if tok.isdigit(): n += {"2026": 7, "2021": 7, "30": 2, "4": 2, "5": 2}.get(tok, 3); continue
        n += max(1, len(re.findall(r"[aeiouáéíóúâêôãõà]+", tok)))
    return max(1, n)

def envelope():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", AUDIO, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    import numpy as np
    a = np.frombuffer(raw, dtype=np.int16).astype(float); n = 160
    e = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)); db = 20 * np.log10(e + 1)
    k = np.ones(3) / 3; db = np.convolve(db, k, mode="same")
    vs = []
    for i in range(8, len(db) - 8):
        win = db[i - 15:i + 16]
        if db[i] == db[i - 6:i + 7].min() and win.max() - db[i] > 7: vs.append(i / 100)
    return vs

def auto_cuts(rot, sil, dur):
    n = len(rot); sl = [s for s in sil if s[1] - s[0] >= .25]
    speech = []; prev = 0.0
    for a_, b_ in sl: speech.append((prev, a_)); prev = b_
    speech.append((prev, dur)); T = sum(b - a for a, b in speech)
    def absf(x):
        for a, b in speech:
            if x <= b - a: return a + x
            x -= b - a
        return dur
    sy = [sum(syl(t.lstrip("~")) for t in e[2]) for e in rot]; tot = sum(sy); acc = 0; pred = []
    for i in range(n - 1): acc += sy[i]; pred.append(absf(acc / tot * T))
    m = len(sl); INF = 1e12
    dp = [[INF] * (m + 1) for _ in range(n)]; bp = [[0] * (m + 1) for _ in range(n)]; dp[0][0] = 0
    for i in range(1, n):
        last = clean(rot[i - 1][2][-1].lstrip("~")); bonus = 7 if re.search(r"[.?!…:][\"”)]*$", last) else 3
        for j in range(i, m + 1):
            best, arg = INF, 0
            for k in range(i - 1, j):
                if dp[i - 1][k] < best: best, arg = dp[i - 1][k], k
            mid = (sl[j - 1][0] + sl[j - 1][1]) / 2
            dp[i][j] = best + abs(pred[i - 1] - mid) ** 1.5 - bonus * (sl[j - 1][1] - sl[j - 1][0]); bp[i][j] = arg
    j = min(range(n - 1, m + 1), key=lambda j: dp[n - 1][j]); cuts = []
    for i in range(n - 1, 0, -1): cuts.append((sl[j - 1][0] + sl[j - 1][1]) / 2); j = bp[i][j]
    return cuts[::-1]

def main():
    sil, dur = silences()
    sil = [s for s in sil if s[0] > .3 and s[1] < dur - .1]
    vs = envelope()
    rot = [(e[0], e[1] if len(e) >= 3 and isinstance(e[1], str) else "", e[2] if len(e) >= 3 and isinstance(e[1], str) else e[1]) for e in ROT]
    narr = [(e[3] if len(e) == 4 else None) for e in ROT]
    n = len(rot); sl = [s for s in sil if s[1] - s[0] >= .25]
    speech = []; prev = 0.0
    for a_, b_ in sl: speech.append((prev, a_)); prev = b_
    speech.append((prev, dur)); T = sum(b - a for a, b in speech)
    def absf(x):
        for a, b in speech:
            if x <= b - a: return a + x
            x -= b - a
        return dur
    sy = [[syl(t.lstrip("~")) for t in e[2]] for e in rot]
    scene_sy = [syl(narr[i]) if narr[i] else sum(sy[i]) for i in range(n)]; G = sum(scene_sy)
    cum = {}; acc = 0
    for i in range(n):
        c_ = 0
        for j in range(len(rot[i][2])): cum[(i, j)] = acc + scene_sy[i] * c_ / max(1, sum(sy[i])); c_ += sy[i][j]
        acc += scene_sy[i]
    anchors = [(i, j) for i in range(n) for j in range(len(rot[i][2])) if (j == 0 and i > 0) or (j > 0 and rot[i][2][j].startswith("~"))]
    A, M = len(anchors), len(sl); INF = 1e12
    dp = [[INF] * (M + 1) for _ in range(A + 1)]; bt = [[None] * (M + 1) for _ in range(A + 1)]
    for m in range(M + 1): dp[0][m] = 0
    for a_i in range(1, A + 1):
        i, j = anchors[a_i - 1]; pred = absf(cum[(i, j)] / G * T)
        prev_txt = clean(rot[i][2][j - 1].lstrip("~")) if j > 0 else clean(rot[i - 1][2][-1].lstrip("~"))
        bonus = 7 if re.search(r"[.?!…:][\"”)]*$", prev_txt) else 3; SK = 400 if j == 0 else 14
        for m in range(M + 1):
            best, how = dp[a_i - 1][m] + SK, ("skip", m)
            if m > 0 and dp[a_i][m - 1] < best: best, how = dp[a_i][m - 1], ("sil", m - 1)
            if m > 0:
                mid = (sl[m - 1][0] + sl[m - 1][1]) / 2; c = dp[a_i - 1][m - 1] + abs(pred - mid) ** 1.5 - bonus * (sl[m - 1][1] - sl[m - 1][0])
                if c < best: best, how = c, ("match", m - 1)
            dp[a_i][m] = best; bt[a_i][m] = how
    match = {}; a_i, m = A, M
    while a_i > 0:
        how = bt[a_i][m]
        if how[0] == "match": match[anchors[a_i - 1]] = sl[m - 1]; a_i -= 1; m -= 1
        elif how[0] == "sil": m -= 1
        else: a_i -= 1
    cuts = []
    for i in range(1, n):
        s = match.get((i, 0)); cuts.append(round((s[0] + s[1]) / 2, 3) if s else round(absf(cum[(i, 0)] / G * T), 3))
    for k in range(1, len(cuts)):  # monotonia
        if cuts[k] <= cuts[k - 1] + 1.2: cuts[k] = cuts[k - 1] + 1.2
    if os.environ.get("CUTS"): cuts = [float(x) for x in os.environ["CUTS"].split(",")]
    assert len(cuts) == n - 1
    bounds = [0.0] + cuts + [dur]
    STY = ['redbold', 'noir', 'split', 'datarain', 'radar', 'blueprint']; TRN = ['glitch', 'zoom', 'flash', 'punch']; CAM = ['push', 'pan', 'pull', 'rot']; TPS = ['top', 'bottom', 'top', 'bottom', 'top', 'top', 'bottom']; TAN = ['slam', 'pop', 'slide', 'drop']
    cenas = []; new_style = os.environ.get('ROTEIRO') in ('bets', 'stuxnet', 'colonial')
    for idx, (kind, etext, chunks) in enumerate(rot):
        s_, e_ = bounds[idx], bounds[idx + 1]
        segs = [(max(a_, s_), min(b_, e_)) for a_, b_ in speech if b_ > s_ and a_ < e_ and min(b_, e_) - max(a_, s_) > .08] or [(s_, e_)]
        on, off = segs[0][0], segs[-1][1]
        def seg_between(t0, t1, frac):
            ss = [(max(a_, t0), min(b_, t1)) for a_, b_ in speech if b_ > t0 and a_ < t1 and min(b_, t1) - max(a_, t0) > .05] or [(t0, t1)]
            TT = sum(b - a for a, b in ss); x = frac * TT
            for a_, b_ in ss:
                if x <= b_ - a_: return a_ + x
                x -= b_ - a_
            return t1
        ws = [on]; tot_sy = sum(sy[idx])
        for j in range(1, len(chunks)):
            m_ = match.get((idx, j))
            if chunks[j].startswith("~") and m_ and ws[-1] + .35 < m_[1] < off - .2: ws.append(m_[1]); continue
            # intervalo local: do último tempo conhecido até o próximo âncora casado (ou fim da cena)
            nxt = off
            for jj in range(j + 1, len(chunks)):
                mm = match.get((idx, jj))
                if chunks[jj].startswith("~") and mm: nxt = mm[1]; break
            pos0 = sum(sy[idx][:j]) - sum(sy[idx][:len(ws)]); span = sum(sy[idx][len(ws) - 1:jj if nxt != off else len(chunks)]) or 1
            frac = (sum(sy[idx][:j]) - sum(sy[idx][:len(ws) - 1])) / span
            p = seg_between(ws[-1], nxt, min(.95, max(.05, frac))); prev_t = ws[-1] + .35
            cand = [(abs(v - p), v) for v in vs + [b2 for a2, b2 in sil] if abs(v - p) < .45 and prev_t < v < off - .2]
            ws.append(min(cand)[1] if cand else max(p, prev_t))
        chs = []
        for j, t in enumerate(chunks):
            end = ws[j + 1] if j + 1 < len(ws) else off
            chs.append(dict(start=round(s_ if j == 0 else ws[j] - .06, 2), wstart=round(ws[j], 2), wdur=round(max(.3, end - ws[j] - .05), 2), text=t.lstrip('~')))
        sc = dict(kind=kind, start=round(s_, 2), dur=round(e_ - s_, 2), chunks=chs)
        if new_style: sc.update(etext=etext, cfg=[STY[(idx * 5) % 6], TRN[(idx * 3 + 1) % 4], CAM[idx % 4], TPS[idx % len(TPS)], TAN[(idx * 3) % 4]])
        cenas.append(sc)
        print(f"{idx+1:2d} {kind:10s} {s_:6.1f}-{e_:6.1f} ({e_-s_:4.1f}s) " + " ".join(f"{c['wstart']:.1f}" for c in chs) + "  " + clean(chunks[0].lstrip("~"))[:28])
    json.dump(cenas, open(os.path.join(HERE, CENAS_OUT), "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main()
