"""Tomas cinematográficas 1080x1920 del reel · Gilberto Santa Rosa · Estadio Universitario.

Se corre en la Mac con Blender 5.2 o más nuevo, sobre estadio_ucv_santa_rosa_rev28.blend.
No guarda cambios en el .blend: todo lo que crea vive solo mientras Blender está abierto.

Tomas:
  hero     transformación: estadio de día y vacío -> concierto de noche (4,4 s)
  crowd    dentro del público de Campo Back avanzando hacia la tarima (4,2 s)
  noticia  grúa que sube sobre Campo Front con estrobos en la pantalla (4,2 s)

Renderizar (sin abrir la ventana de Blender):
  BL=/Applications/Blender.app/Contents/MacOS/Blender
  $BL -b ../../../blend/estadio_ucv_santa_rosa_rev28.blend -P cine_local.py -- --shot hero
  $BL -b ../../../blend/estadio_ucv_santa_rosa_rev28.blend -P cine_local.py -- --shot crowd --desde 1 --hasta 10

Ver y revisar la toma en la ventana de Blender (sin renderizar):
  $BL ../../../blend/estadio_ucv_santa_rosa_rev28.blend -P cine_local.py -- --shot crowd --ver
  Luego: barra espaciadora para reproducir, numpad 0 para mirar por la cámara,
  y Z > Renderizado (Rendered) para ver luces, niebla y haces.

Opciones:
  --shot hero|crowd|noticia   toma a preparar (obligatoria)
  --ver                       solo prepara la escena para mirarla; no renderiza
  --desde N --hasta M         rango de cuadros (por defecto la toma completa)
  --calidad borrador|final    borrador = rápido para revisar; final = entrega (por defecto)
  --salida RUTA               carpeta de PNG (por defecto ../render_cine/<toma>/)
"""
import bpy, math, os, sys, time
from mathutils import Vector

# ---------- argumentos ----------
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
SHOT = arg('--shot', 'hero')
VER = '--ver' in argv
CALIDAD = arg('--calidad', 'final')
FPS = 24
NFS = {'hero': 106, 'crowd': 101, 'noticia': 101}   # 4,4 s y 4,2 s a 24 fps
if SHOT not in NFS:
    raise SystemExit('--shot debe ser hero, crowd o noticia')
NF = NFS[SHOT]
FR0 = int(arg('--desde', 1)); FR1 = int(arg('--hasta', NF))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = arg('--salida', os.path.join(HERE, '..', 'render_cine', SHOT))

sc = bpy.context.scene
sc.timeline_markers.clear()
def sm(t): t = max(0.0, min(1.0, t)); return t*t*(3-2*t)
def ramp(f, a, b): return sm((f - a) / float(b - a))

# ---------- limpiar etiquetas de planificación ----------
for o in bpy.data.objects:
    if o.type == 'FONT' and not (o.name.startswith('EST_letrero') or o.name.startswith('ENV_flecha')): o.hide_render = True; o.hide_viewport = True
    if o.name.startswith(('LBL', 'ZON_', 'DRN_')): o.hide_render = True; o.hide_viewport = True

# ---------- objetos que "suben" en la transformación ----------
RISE = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(('STG_', 'FOH_', 'MESA_', 'PUB_'))]
base_z = {o.name: o.location.z for o in RISE}
day_lights = [o for o in bpy.data.objects if o.type == 'LIGHT']
day_energy = {o.name: o.data.energy for o in day_lights}

# ---------- luces del show ----------
TMP = []
def spot(name, loc, aim, power, angle, color=(1,1,1), blend=0.3, grp='show'):
    ld = bpy.data.lights.new(name, 'SPOT'); ld.energy = 0; ld.spot_size = math.radians(angle); ld.spot_blend = blend; ld.color = color
    ob = bpy.data.objects.new(name, ld); sc.collection.objects.link(ob); ob.location = loc
    ob['pmax'] = power; ob['grp'] = grp; ob['aim'] = list(aim); TMP.append(ob); return ob
def aim_at(ob, aim):
    ob.rotation_euler = (Vector(aim) - ob.location).to_track_quat('-Z', 'Y').to_euler()
for i, x in enumerate([-9, -4.5, 0, 4.5, 9]):   # 5 haces desde el truss (z 16,3)
    spot(f'CINE_haz{i}', (x, 100, 16.3), (x*3, 40+i*6, 0), 320000, 8, (0.9,0.55,1.0) if i % 2 else (0.45,0.65,1.0), 0.15, 'beam')
spot('CINE_cielo1', (-11, 100, 16.3), (-60, -40, 120), 150000, 6, (0.8,0.8,1.0), 0.1, 'beam')
spot('CINE_cielo2', (11, 100, 16.3), (60, -40, 120), 150000, 6, (0.8,0.8,1.0), 0.1, 'beam')
spot('CINE_frontal1', (-8, 92, 16), (0, 100, 1.5), 60000, 60, (1.0,0.75,0.6))
spot('CINE_frontal2', (8, 92, 16), (0, 100, 1.5), 60000, 60, (1.0,0.75,0.6))
for i, (x, y) in enumerate([(-88,11), (88,11), (-32,-47), (32,-47), (-58,109), (58,109)]):   # torres de luz reales
    spot(f'CINE_torre{i}', (x, y, 41), (0, 45, 0), 110000, 75, (0.95,0.95,1.0), grp='tower')
for o in TMP: aim_at(o, o['aim'])

# ---------- pantallas LED emisivas ----------
EM = []
def emis(name, col):
    o = bpy.data.objects.get(name)
    if not o: return
    m = bpy.data.materials.new('CINE_' + name); m.use_nodes = True; nt2 = m.node_tree
    for n in list(nt2.nodes): nt2.nodes.remove(n)
    e = nt2.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = col
    o2 = nt2.nodes.new('ShaderNodeOutputMaterial'); nt2.links.new(e.outputs[0], o2.inputs[0])
    o.data.materials.clear(); o.data.materials.append(m); EM.append(e)
emis('STG_fondo_LED', (1.0,0.2,0.6,1)); emis('STG_IMAG_L', (0.2,0.5,1.0,1)); emis('STG_IMAG_R', (0.2,0.5,1.0,1))

# ---------- cielo día -> noche ----------
w = sc.world; w.use_nodes = True; nt = w.node_tree
out = next(n for n in nt.nodes if n.type == 'OUTPUT_WORLD')
for l in list(nt.links):
    if l.to_node == out and l.to_socket.name == 'Volume': nt.links.remove(l)
day_link = next((l for l in nt.links if l.to_node == out and l.to_socket.name == 'Surface'), None)
mix = nt.nodes.new('ShaderNodeMixShader')
night = nt.nodes.new('ShaderNodeBackground'); night.inputs[0].default_value = (0.012,0.018,0.04,1)
if day_link:
    src = day_link.from_socket; nt.links.remove(day_link); nt.links.new(src, mix.inputs[1])
nt.links.new(night.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs['Surface'])

# ---------- niebla en caja (el volumen de mundo deja negro el render aéreo en esta escena) ----------
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 40, 60)); fog = bpy.context.active_object; fog.name = 'CINE_niebla'; fog.scale = (300, 300, 120)
fog.display_type = 'BOUNDS'
fm = bpy.data.materials.new('CINE_niebla'); fm.use_nodes = True; mn = fm.node_tree
for n in list(mn.nodes): mn.nodes.remove(n)
vol = mn.nodes.new('ShaderNodeVolumePrincipled'); vol.inputs['Anisotropy'].default_value = 0.55; vol.inputs['Color'].default_value = (0.6,0.7,0.9,1)
mo = mn.nodes.new('ShaderNodeOutputMaterial'); mn.links.new(vol.outputs[0], mo.inputs['Volume']); fog.data.materials.append(fm)

# ---------- cámara de cine ----------
cam_d = bpy.data.cameras.new('CINE_cam'); cam_d.clip_start = 0.1; cam_d.clip_end = 3000
cam_d.lens = 24 if SHOT == 'hero' else 32
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 4.0 if SHOT == 'hero' else 2.0
cam = bpy.data.objects.new('CINE_cam_' + SHOT, cam_d); sc.collection.objects.link(cam); sc.camera = cam

# ---------- render ----------
r = sc.render
r.engine = 'BLENDER_EEVEE'; r.resolution_x = 1080; r.resolution_y = 1920; r.resolution_percentage = 100
r.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
ee = sc.eevee
ee.taa_render_samples = 16 if CALIDAD == 'final' else 4
ee.use_shadows = CALIDAD == 'final'
ee.volumetric_tile_size = '4' if CALIDAD == 'final' else '8'
ee.volumetric_samples = 32 if CALIDAD == 'final' else 6
ee.volumetric_start = 0.5; ee.volumetric_end = 260
if hasattr(ee, 'use_volumetric_shadows'): ee.use_volumetric_shadows = CALIDAD == 'final'
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
if hasattr(r.image_settings, 'media_type'): r.image_settings.media_type = 'IMAGE'
r.image_settings.file_format = 'PNG'
if hasattr(r, 'use_motion_blur'): r.use_motion_blur = False   # la animación va por script; el desenfoque lo pone el montaje

def shake(f, amp):   # cámara en mano suave
    return Vector((amp*(math.sin(f*0.37)+0.5*math.sin(f*0.91)), 0, amp*(math.sin(f*0.53+1)+0.4*math.sin(f*1.3))))

def setframe(f):
    t = (f-1)/float(NF-1); k = sm(t); tt = f/float(FPS)
    if SHOT == 'hero':   # baja del aire al público mientras cae la noche y sube el montaje
        loc = Vector((0,-170,120)).lerp(Vector((-14,38,7)), k); aim = Vector((0,60,5)).lerp(Vector((0,98,8)), k)
        cam_d.dof.focus_distance = (aim-loc).length
        g = lambda a, b: ramp(f, a*NF/72.0, b*NF/72.0)
        rise, night_k, tower, crowd, show = g(10,34), g(20,46), g(24,40), g(28,52), g(38,58)
        beamk = show; fogd = 0.0009*night_k; exp = 0.2*night_k; led = 6.0*show
    elif SHOT == 'crowd':   # dentro del público de Campo Back, a la altura de un celular en alto
        loc = Vector((-17,8,2.6)).lerp(Vector((-15,30,2.7)), k) + shake(f, 0.03); aim = Vector((0,98,7)) + shake(f+50, 0.25)
        cam_d.dof.focus_distance = 25 + 30*k
        rise = crowd = night_k = show = 1.0; tower = 0.35; beamk = 1.0; fogd = 0.0018; exp = 0.0
        led = 3.2*(0.8 + 0.2*math.sin(tt*2*math.pi*1.6))
    else:   # noticia: grúa desde Campo Front hacia arriba, estrobos en la pantalla
        loc = Vector((-22,46,2.2)).lerp(Vector((-34,14,24)), k) + shake(f, 0.02); aim = Vector((0,98,8)).lerp(Vector((0,82,3)), k)
        cam_d.dof.focus_distance = (Vector((0,98,4))-loc).length
        rise = crowd = night_k = show = 1.0; tower = 0.35; beamk = 1.0; fogd = 0.0018; exp = 0.0
        strobe = 1.0 if (f % 6) < 2 and f > 10 else 0.0
        led = 3.2 + 5.0*strobe
    cam.location = loc; cam.rotation_euler = (aim - loc).to_track_quat('-Z', 'Y').to_euler()
    for o in RISE:
        rr = crowd if o.name.startswith('PUB_') else rise
        o.location.z = base_z[o.name] - 40.0*(1.0-rr); o.hide_render = rr <= 0.001; o.hide_viewport = rr <= 0.001
    for o in day_lights: o.data.energy = day_energy[o.name]*(1.0-0.94*night_k)
    mix.inputs[0].default_value = night_k
    vol.inputs['Density'].default_value = fogd; fog.hide_render = fogd <= 1e-6
    sc.view_settings.exposure = exp
    for i, o in enumerate(TMP):
        g = o['grp']
        o.data.energy = o['pmax']*(tower if g == 'tower' else (beamk if g == 'beam' else show))
        if g == 'beam' and SHOT != 'hero':   # los haces barren
            a = Vector(o['aim']); a.x += 26*math.sin(tt*1.3 + i*1.1); a.y += 14*math.sin(tt*0.9 + i*0.7); aim_at(o, a)
    for e in EM: e.inputs[1].default_value = led

def on_frame(scene, depsgraph=None):
    setframe(scene.frame_current)

if VER:
    bpy.app.handlers.frame_change_pre.append(on_frame)
    sc.frame_set(FR0); setframe(FR0)
    print(f'[cine] Toma {SHOT} lista para revisar: {NF} cuadros a {FPS} fps. Espacio = reproducir, numpad 0 = cámara.')
else:
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    for f in range(FR0, FR1+1):
        fp = os.path.join(OUT, f'f{f:04d}.png')
        if os.path.exists(fp): continue   # permite retomar si se interrumpe
        sc.frame_set(f); setframe(f)
        r.filepath = fp; t1 = time.time()
        bpy.ops.render.render(write_still=True)
        print(f'[cine] {SHOT} cuadro {f}/{NF} en {time.time()-t1:.1f} s')
    print(f'[cine] listo {SHOT}: cuadros {FR0}-{FR1} en {time.time()-t0:.0f} s -> {OUT}')
