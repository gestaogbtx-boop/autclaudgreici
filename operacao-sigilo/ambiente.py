"""Garante que o ffmpeg exista (usa o do pacote imageio-ffmpeg se o PC não tiver) e que as pastas estejam no PATH."""
import os, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

def garantir_ffmpeg():
    bindir = os.path.join(AQUI, "bin"); os.makedirs(bindir, exist_ok=True)
    os.environ["PATH"] = bindir + os.pathsep + os.environ.get("PATH", "")
    if shutil.which("ffmpeg"): return
    try:
        import imageio_ffmpeg
        src = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as e:
        sys.exit(f"ffmpeg não encontrado e não consegui obter automaticamente ({e}). Rode INICIAR de novo com internet.")
    dst = os.path.join(bindir, "ffmpeg.exe" if os.name == "nt" else "ffmpeg")
    shutil.copy2(src, dst)
    if os.name != "nt": os.chmod(dst, 0o755)
