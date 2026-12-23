"""Folha com os dois lados de cada corte: último quadro do plano que sai, primeiro do que entra.

Uso: python pares_de_corte.py video.mp4 saida.jpg 6.0 11.6 17.3 ...      (tempos dos cortes, em s)
     python pares_de_corte.py video.mp4 saida.jpg --detectar             (acha os cortes secos sozinho)
Só lê o vídeo. Precisa de ffmpeg e Pillow. Acima de 12 cortes, gera saida_1.jpg, saida_2.jpg...
"""
import io, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw

L, POR_FOLHA = 480, 12

def quadro(video, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", video, "-frames:v", "1",
                        "-vf", f"scale={L}:-2", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True)
    if not r.stdout:
        sys.exit(f"Sem quadro em {t:.2f}s: {r.stderr.decode(errors='replace')[:200]}")
    return Image.open(io.BytesIO(r.stdout)).convert("RGB")

def detectar(video):
    r = subprocess.run(["ffmpeg", "-i", video, "-vf", "scale=320:-2,select='gt(scene,0.25)',showinfo",
                        "-an", "-f", "null", "-"], capture_output=True)
    return [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr.decode(errors="replace"))]

def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    video, saida, resto = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
    cortes = detectar(video) if resto == ["--detectar"] else [float(x) for x in resto]
    if not cortes:
        sys.exit("Nenhum corte encontrado.")
    with ThreadPoolExecutor(4) as pool:
        pares = list(pool.map(lambda t: (t, quadro(video, t - 0.10), quadro(video, t + 0.10)), cortes))
    h = pares[0][1].height
    folhas = [pares[i:i + POR_FOLHA] for i in range(0, len(pares), POR_FOLHA)]
    for n, folha in enumerate(folhas):
        linhas = (len(folha) + 1) // 2
        img = Image.new("RGB", (4 * L + 40, linhas * (h + 30)), "white")
        d = ImageDraw.Draw(img)
        for i, (t, a, b) in enumerate(folha):
            x, y = (i % 2) * (2 * L + 30), (i // 2) * (h + 30)
            d.text((x + 4, y + 8), f"corte {n * POR_FOLHA + i + 1}  {t:.2f}s   sai | entra", fill="black")
            img.paste(a, (x, y + 24)); img.paste(b, (x + L + 4, y + 24))
        alvo = saida if len(folhas) == 1 else saida.with_name(f"{saida.stem}_{n + 1}{saida.suffix}")
        img.save(alvo, quality=88)
        print(alvo, f"{len(folha)} cortes")

main()
