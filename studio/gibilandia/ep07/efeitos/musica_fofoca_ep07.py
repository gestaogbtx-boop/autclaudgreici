def musica_fofoca(n):
    """Trilha de fofoca: cordas beliscadas na ponta dos pés (pizzicato), baixo andando e estalo de dedos
    no 2 e no 4. Ré menor, 104 bpm, com a melodia descendo de mansinho em semitons, como quem espia."""
    a = np.zeros(n + SR * 2, np.float32)
    beat = 60 / 104
    rng = np.random.default_rng(9)

    def poe(s, t0, g):
        i0 = int(t0 * SR)
        if i0 < len(a):
            a[i0:i0 + len(s)] += g * s[: len(a) - i0]

    estalo = rng.standard_normal(int(0.05 * SR))
    estalo = np.diff(estalo, prepend=0) * np.exp(-np.arange(len(estalo)) / SR * 120)
    estalo = (estalo / np.abs(estalo).max()).astype(np.float32)
    # baixo: 4 semínimas por compasso
    baixo = [(38, 45, 41, 45), (38, 45, 41, 44), (43, 50, 46, 50), (45, 52, 49, 45),
             (38, 45, 41, 45), (43, 46, 50, 46), (45, 49, 52, 49), (38, 45, 38, None)]
    N = None
    mel = [74, N, 77, N, 81, N, 80, N, 79, N, N, 77, N, 74, N, N,
           74, N, 77, N, 81, N, 80, N, 79, 78, 77, 76, 77, N, N, N,
           79, N, 82, N, 86, N, 85, N, 84, N, N, 82, N, 79, N, N,
           81, N, 80, N, 79, N, 78, N, 77, N, 76, N, 73, N, N, N,
           74, N, 77, N, 81, N, 80, N, 79, N, N, 77, N, 74, N, N,
           79, N, 82, N, 79, N, 77, 76, 74, N, N, N, 70, N, N, N,
           73, N, 76, N, 79, N, 82, N, 81, 80, 79, 77, 76, N, 73, N,
           74, N, N, 69, N, N, 74, N, N, N, N, N, N, N, N, N]
    ciclo = 8 * 4 * beat
    t0 = 0.0
    while t0 < n / SR:
        for b, nb in enumerate(baixo):
            for q, m in enumerate(nb):
                tq = t0 + (b * 4 + q) * beat
                if q in (1, 3):
                    poe(estalo, tq, 0.18)
        for k, m in enumerate(mel):
            if m:
                poe(corda(m, 0.3), t0 + k * beat / 2 + 0.008 * abs(rng.standard_normal()), 0.13)
        t0 += ciclo
    return a[:n]
