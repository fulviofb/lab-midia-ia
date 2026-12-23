"""Cena mínima de Blender por código: para, continua e rende quadros de prova. Copie e troque o personagem.

blender -b --factory-startup --python-exit-code 1 -P cena_base.py -- PASTA LARGURA AMOSTRAS QUADROS
QUADROS: tudo (pula os prontos) | meio2 (2 quadros espalhados por plano) | 40,90 (quadros escolhidos)
"""
import bpy, os, sys
from math import pi, sin
from mathutils import Vector as V

PASTA, W, AMOSTRAS, QUAIS = sys.argv[sys.argv.index('--') + 1:][:4]; W = int(W); FPS = 24
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene

def ss(a, b, t): t = max(0, min(1, (t - a) / (b - a))); return t * t * (3 - 2 * t)      # entrada e saída suaves
def mat(nome, cor):
    m = bpy.data.materials.new(nome); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*cor, 1); return m
def bola(nome, raio, loc, cor, pai=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=raio, segments=48, ring_count=24); o = bpy.context.object
    o.name = nome; o.data.shade_smooth(); o.data.materials.append(mat(nome, cor)); o.parent = pai; o.location = loc; return o
def luz(loc, forca, cor, tam=4):
    d = bpy.data.lights.new('luz', 'AREA'); d.energy = forca; d.color = cor; d.size = tam; o = bpy.data.objects.new('luz', d); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (V((0, 0, .6)) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_glossy = False

# ---------- elenco, cenário e luz (principal, preenchimento, contraluz) ----------
corpo = bola('corpo', .6, (0, 0, .6), (.95, .60, .35))
for x in (-.2, .2): bola('olho', .08, (x, -.55, .15), (.03, .02, .02), corpo)
bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(mat('chao', (.93, .75, .62)))
sc.world = bpy.data.worlds.new('ceu'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (1, .85, .75, 1)
luz((-4, -5, 5), 600, (1, .90, .78)); luz((5, -3, 2), 200, (1, .75, .70), 5); luz((3, 5, 5), 1200, (1, .75, .45), 2)

# ---------- planos: início (s), câmera de → até, alvo, lente em mm. Tempos do filme inteiro: a cena 2 começa onde a 1 acaba ----------
PLANOS = [(0, (0, -7, 1.6), (0, -6.4, 1.5), (0, 0, .8), 50), (2, (1.6, -4.2, 1.1), (1.3, -3.9, 1.1), (0, 0, .8), 60)]; FIM = 4

def pose(t):
    """Só depende de t. Antecipa (agacha), pula, assenta."""
    antes = ss(.6, .9, t) * (1 - ss(.95, 1.05, t)); ar = sin(pi * (t - 1) / .6) if 1 < t < 1.6 else 0; assenta = sin(pi * (t - 1.6) / .25) if 1.6 < t < 1.85 else 0
    k = 1 - .18 * antes + .08 * ar - .12 * assenta; corpo.scale = (2 - k, 2 - k, k); corpo.location.z = .6 * k + .7 * ar

# ---------- animação: uma chave por quadro, no quadro certo ----------
INI = [round(p[0] * FPS) + 1 for p in PLANOS] + [round(FIM * FPS) + 1]; cams = []
for p in PLANOS:
    c = bpy.data.cameras.new('cam'); c.lens = p[4]; o = bpy.data.objects.new('cam', c); sc.collection.objects.link(o); cams.append(o)
plano = lambda f: max(i for i in range(len(PLANOS)) if f >= INI[i])
for f in range(INI[0], INI[-1]):
    pose((f - 1) / FPS); [corpo.keyframe_insert(c, frame=f) for c in ('location', 'scale')]
    i = plano(f); _, a, b, alvo, _ = PLANOS[i]; o = cams[i]; o.location = V(a).lerp(V(b), ss(INI[i], INI[i + 1] - 1, f))
    o.rotation_euler = (V(alvo) - o.location).to_track_quat('-Z', 'Y').to_euler(); [o.keyframe_insert(c, frame=f) for c in ('location', 'rotation_euler')]

# ---------- render ----------
pr = bpy.context.preferences.addons['cycles'].preferences; sc.render.engine = 'CYCLES'; c = sc.cycles
for tipo in ('OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'):                                  # primeira placa disponível; senão, processador
    try: pr.compute_device_type = tipo; pr.get_devices()
    except TypeError: continue
    if any(d.type == tipo for d in pr.devices):
        c.device = 'GPU'
        for d in pr.devices: d.use = d.type == tipo
        break
c.samples = int(AMOSTRAS); c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 7
r = sc.render; r.resolution_x = W; r.resolution_y = W * 9 // 16; r.fps = FPS; r.use_persistent_data = True; r.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'Khronos PBR Neutral'; os.makedirs(PASTA, exist_ok=True)
if QUAIS == 'tudo': fila = range(INI[0], INI[-1])
elif QUAIS.startswith('meio'): n = int(QUAIS[4:] or 1); fila = [int(INI[i] + (INI[i + 1] - INI[i]) * (j + .5) / n) for i in range(len(PLANOS)) for j in range(n)]
else: fila = [int(x) for x in QUAIS.split(',')]
for f in fila:
    p = os.path.abspath(os.path.join(PASTA, f'f_{f:04d}.png'))
    if QUAIS == 'tudo' and os.path.exists(p): continue
    r.use_motion_blur = f not in INI and f + 1 not in INI                                 # sem borrão nos dois lados do corte
    sc.camera = cams[plano(f)]; sc.frame_set(f); r.filepath = p; bpy.ops.render.render(write_still=True); print('PRONTO', f, flush=True)
