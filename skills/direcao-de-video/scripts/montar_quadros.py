"""Confere uma pasta de quadros PNG e só então monta o vídeo. Falta, sobra ou erro = para, sem gerar arquivo.

Montar:  python montar_quadros.py PASTA som.m4a saida.mp4 [--fps 24] [--quadros 3972] [--fonte cena05.py:1200-1368 ...]
Folha:   python montar_quadros.py PASTA --folha folha.jpg [12,340,900]      (sem lista: até 12 quadros espalhados)

Quadros: f_0001.png em diante. Total esperado = duração do som x fps, ou --quadros.
--fonte: acusa quadro mais antigo que o arquivo da cena (sobra de versão anterior).
Precisa de ffmpeg; a folha precisa de Pillow. Não apaga nem altera os quadros.
"""
import argparse, os, re, struct, subprocess, sys
from pathlib import Path

def faixas(ns):
    s = []
    for n in sorted(ns):
        if s and n == s[-1][1] + 1: s[-1][1] = n
        else: s.append([n, n])
    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in s)

def tamanho(p):
    """(largura, altura), ou None se o PNG está cortado ou não é PNG"""
    with open(p, "rb") as f:
        ini = f.read(24)
        if len(ini) < 24 or ini[:8] != b"\x89PNG\r\n\x1a\n": return None
        f.seek(-12, 2)
        return struct.unpack(">II", ini[16:24]) if f.read()[4:8] == b"IEND" else None

def duracao(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration:format=duration",
                        "-of", "default=nw=1:nk=1", p], capture_output=True, text=True)
    v = [float(x) for x in r.stdout.split() if x != "N/A"]
    return v[0] if v else sys.exit(f"Não li a duração de {p}: {r.stderr.strip()}")

def folha(Q, saida, lista):
    from PIL import Image, ImageDraw
    todos = sorted(Q); ns = [int(x) for x in lista.split(",")] if lista else [todos[int((i + .5) * len(todos) / min(12, len(todos)))] for i in range(min(12, len(todos)))]
    if set(ns) - set(Q): sys.exit(f"Quadros que não existem: {faixas(set(ns) - set(Q))}")
    ims = [Image.open(Q[n]).convert("RGB") for n in ns]; L = 480; h = max(round(i.height * L / i.width) for i in ims); c = min(3, len(ims))
    F = Image.new("RGB", (c * L, -(-len(ims) // c) * (h + 18)), "white"); d = ImageDraw.Draw(F)
    for k, (n, i) in enumerate(zip(ns, ims)):
        x, y = k % c * L, k // c * (h + 18); d.text((x + 4, y + 3), f"quadro {n}", fill="black"); F.paste(i.resize((L, round(i.height * L / i.width))), (x, y + 18))
    F.save(saida, quality=90); print(f"Folha com {len(ims)} quadros: {saida}")

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("pasta"); a.add_argument("som", nargs="?"); a.add_argument("saida", nargs="?")
    a.add_argument("--fps", type=int, default=24); a.add_argument("--quadros", type=int); a.add_argument("--fonte", action="append", default=[])
    a.add_argument("--folha", nargs="+", metavar=("ARQUIVO", "LISTA")); a = a.parse_args()
    Q = {int(m[1]): p for p in Path(a.pasta).glob("f_*.png") if (m := re.fullmatch(r"f_(\d{4})\.png", p.name))}
    if not Q: sys.exit(f"Nenhum f_0001.png em {a.pasta}")
    if a.folha: return folha(Q, a.folha[0], a.folha[1] if len(a.folha) > 1 else None)
    if not (a.som and a.saida): sys.exit(__doc__)

    seg = duracao(a.som); N = a.quadros or round(seg * a.fps); erros = []
    if abs(N / a.fps - seg) > 1 / a.fps: erros.append(f"{N} quadros = {N / a.fps:.3f} s, mas o som tem {seg:.3f} s")
    if f := set(range(1, N + 1)) - set(Q): erros.append(f"faltam {len(f)}: {faixas(f)}")
    if s := set(Q) - set(range(1, N + 1)): erros.append(f"sobram {len(s)} fora de 1-{N}: {faixas(s)}")
    T = {n: tamanho(p) for n, p in Q.items()}
    if r := [n for n, t in T.items() if t is None]: erros.append(f"PNG cortado: {faixas(r)}")
    if len(t := {t for t in T.values() if t}) > 1: erros.append(f"tamanhos misturados: {sorted(t)}")
    for fonte in a.fonte:
        arq, _, fx = fonte.rpartition(":"); i, _, j = fx.partition("-"); m = os.path.getmtime(arq)
        if v := [n for n in range(int(i), int(j or i) + 1) if n in Q and Q[n].stat().st_mtime < m]: erros.append(f"mais antigos que {arq}: {faixas(v)}")
    if erros: sys.exit("NÃO MONTEI:\n- " + "\n- ".join(erros))

    saida = Path(a.saida); tmp = saida.with_name(saida.stem + ".parcial" + saida.suffix)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps), "-i", str(Path(a.pasta) / "f_%04d.png"), "-i", a.som,
                        "-map", "0:v", "-map", "1:a", "-frames:v", str(N), "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
                        *(["-c:a", "copy"] if a.som.lower().endswith((".m4a", ".aac")) else ["-c:a", "aac", "-b:a", "192k"]), "-movflags", "+faststart", str(tmp)])
    if r.returncode: tmp.unlink(missing_ok=True); sys.exit("O ffmpeg falhou; nada foi trocado.")
    os.replace(tmp, saida); print(f"Pronto: {saida} · {N} quadros · {N / a.fps:.3f} s · som {seg:.3f} s")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8"); main()
