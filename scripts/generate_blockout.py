"""Gerador histórico do blockout V1. O destino é obrigatório e nunca a V1 ou a V2.

V01_OUT=/caminho/copia.blend blender -b --python-exit-code 1 -P scripts/generate_blockout.py

V01_VIEWS muda a pasta dos renders; o padrão é uma pasta ao lado do BLEND gerado.
"""
import math
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from protected_blend import safe_output

BLEND = safe_output(os.environ.get("V01_OUT"))
VIEWS = Path(os.environ.get("V01_VIEWS") or BLEND.parent / (BLEND.stem + "_renders")).resolve()
if VIEWS == ROOT / "inspection/blockout_v01":
    raise SystemExit("Recusado: inspection/blockout_v01 guarda os renders aprovados da V1.")
BLEND.parent.mkdir(parents=True, exist_ok=True)
VIEWS.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = .001
scene.unit_settings.length_unit = 'MILLIMETERS'


def collection(name):
    group = bpy.data.collections.new(name)
    scene.collection.children.link(group)
    return group


def clay(name, gray):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (gray, gray, gray, 1)
    material.use_nodes = True
    shader = material.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = material.diffuse_color
    shader.inputs['Roughness'].default_value = .74
    return material


skin = clay("Argila · pele", .29)
cloth = clay("Argila · tecido", .49)
sole = clay("Argila · chuteiras e base", .18)
recess = clay("Argila · recessos", .065)
eye = clay("Argila · olhos", .52)
base = collection("01 · Escudo")
body = collection("02 · Tronco e pelve")
arms = collection("03 · Membros superiores")
legs = collection("04 · Membros inferiores")
head = collection("05 · Cabeça e pescoço")
tail = collection("06 · Cauda")
studio = collection("07 · Inspeção")


def mesh(name, verts, faces, group, mat, subdivision=2):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    group.objects.link(obj)
    obj.data.materials.append(mat)
    for face in data.polygons:
        face.use_smooth = True
    if subdivision:
        mod = obj.modifiers.new("Interpolação da malha-base", 'SUBSURF')
        mod.levels = mod.render_levels = subdivision
    return obj


def shell(name, rings, group, mat, sub=2):
    n = len(rings[0])
    faces = [tuple(reversed(range(n)))]
    for k in range(len(rings)-1):
        for i in range(n):
            j = (i+1) % n
            faces.append((k*n+i, k*n+j, (k+1)*n+j, (k+1)*n+i))
    faces.append(tuple(range((len(rings)-1)*n, len(rings)*n)))
    return mesh(name, [v for ring in rings for v in ring], faces, group, mat, sub)


ANGLES = [2*math.pi*i/32 for i in range(32)]


def power(x, p):
    return math.copysign(abs(x)**p, x)


def upright(name, rows, group, mat, side=1, exponent=1, shape=None):
    # Each section has its own center and two radii. Mirror angular offsets
    # along with the center so the muscle planes mirror anatomically.
    rings = []
    for z, x, y, rx, ry in rows:
        ring = []
        for a in ANGLES:
            c, s = math.cos(a), math.sin(a)
            rad, dz = shape(a, z) if shape else (1, 0)
            ring.append((side*(x+rx*power(c, exponent)*rad),
                         y+ry*power(s, exponent)*rad, z+dz))
        rings.append(ring if side == 1 else ring[::-1])
    return shell(name, rings, group, mat)


def foreaft(name, rows, group, mat, side=1, lift=0):
    # Cross sections run from occiput to nose along Y. Lateral elevation
    # shapes the smile line without incising an arbitrary flat slot.
    rings = []
    for y, x, z, rx, rz in rows:
        ring = [(side*(x+rx*math.cos(a)), y,
                 z-rz*math.sin(a)+lift*(math.cos(a)**2)*min(1,rx/10))
                for a in ANGLES]
        rings.append(ring if side == 1 else ring[::-1])
    return shell(name, rings, group, mat)


def sweep(name, rows, group, mat):
    rings = []
    for i, (p, w, h) in enumerate(rows):
        tangent = (Vector(rows[min(i+1,len(rows)-1)][0]) -
                   Vector(rows[max(0,i-1)][0])).normalized()
        if i == 0:
            guide = Vector((0,0,1)) if abs(tangent.z)<.85 else Vector((1,0,0))
        else:
            guide = u
        u = (guide-tangent*guide.dot(tangent)).normalized()
        v = tangent.cross(u)
        rings.append([Vector(p)+w*math.cos(a)*u+h*math.sin(a)*v for a in ANGLES])
    return shell(name, rings, group, mat)


outline = [(-54,-34),(-45,-46),(45,-46),(54,-34),(54,5),
           (42,22),(0,54),(-42,22),(-54,5)]
shield = shell("Escudo", [[(x,y,z) for x,y in outline] for z in (0,12)], base, sole, 0)
bev = shield.modifiers.new("Aresta suavizada", 'BEVEL')
bev.width, bev.segments = 1.2, 3
shield.modifiers.new("Normais das faces", 'WEIGHTED_NORMAL')
for f in shield.data.polygons:
    f.use_smooth = False

# Broad rib cage tapering into a short waist; lower edge doubles as shirt hem.
def pectoral(a,z):
    front = max(0,math.sin(a))
    lateral = abs(math.cos(a))
    return (1+.12*math.exp(-((z-132)/12)**2)*front*lateral,
            -2.1*front*math.exp(-((z-150)/5)**2))

upright("Camisa • caixa torácica", [
 (95,0,0,25,17),(95.5,0,0,26,18),(98,0,0,26,18),(106,0,-1,25,18),
 (117,0,-1,31.5,21),(129,0,0,36,23),(138,0,-1,40,23),
 (145,0,-2,42,20),(150,0,-2,35,17),(153,0,-1,24,15),
 (156,0,-1,16,12)],body,cloth,exponent=.88,shape=pectoral)

def muscle(a,z):
    # Helical bias of the forearm extensor mass and medial biceps belly.
    return (1+.105*math.cos(2*a-(z-92)*.055)*math.exp(-((z-103)/10)**2)
            +.09*math.sin(a)*math.exp(-((z-124)/9)**2), 0)

for side, label in [(1,"D"),(-1,"E")]:
    upright("Manga "+label,[(126,37,0,8,12),(126.5,37,0,9,13),
        (129,37,-1,10,13),(135,36,-2,10.5,15),(142,34,-3,11,15),
        (147,31,-3,10,13),(150,28,-2,8,11),(151,25,-2,5,8)],
        arms,cloth,side,shape=lambda a,z:(1,3.4*math.cos(a)))
    upright("Braço "+label,[(82,42,7,5,6),(89,43,7,6,7),
        (96,44,5,7.8,9),(103,44,2,9.2,11),(109,44,-1,8.8,10),
        (114,43,-3,7.2,8.5),(119,42,-2,8.5,10.5),
        (125,40,0,9.8,12),(132,38,-1,9.5,11),(137,36,-2,7,9)],
        arms,skin,side,shape=muscle)
    upright("Punho fechado "+label,[(75,41,10,4,5),(76,41,10,7,7),
        (80,42,10,8.8,9),(86,42.5,9,9.2,9.4),(91,43,7,7.5,7.2),
        (94,43,6,6,6)],arms,skin,side,.71)
    sweep("Polegar "+label,[((side*x,y,z),w,h) for x,y,z,w,h in
        [(41,13,89,3,3),(38,15,87,4,3.4),(36,15,84,3.8,3),
         (36,14,81,3,2.6),(38,13,80,1.6,1.7)]],arms,skin)
    upright("Perna "+label,[(21,26,0,6,7),(28,26,-1,6.5,7.8),
        (34,25,-2,8,9.4),(41,24,-3,10.2,11.4),(47,23,-1,10.5,10.8),
        (52,22,1,9.3,10),(57,21,2,10,11.5),(61,19.4,1,10.3,11.6),
        (66,17.8,0,10.2,12),(72,16,0,9.8,11.8)],legs,skin,side)
    upright("Meião "+label,[(23,26,0,6.5,7.7),(28,26,-1,6.8,8.4),
        (34,25,-2,8.6,10),(42,24,-3,11,12.3),(46,23,-1.5,11.1,11.6),
        (47.2,23,-1.3,11.1,11.6),(48,23,-1.1,10.7,11.3)],
        legs,cloth,side)
    # Sole loops are coplanar and rotate through toe-out, keeping broad support.
    rings=[]
    for z,dx,y,rx,ry in [(12,0,0,10.5,22),(12,0,0,11.5,23),
            (12.5,0,0,12,23.7),(15,0,0,12.5,24.5),(18,0,-1,12,23),
            (21,0,-4,10.4,19),(24,0,-9,8.3,13),(27,0,-9,7.5,10),
            (29,0,-8,6.8,8)]:
        ring=[]
        for a in ANGLES:
            x=rx*power(math.cos(a),.91)
            yy=y+ry*math.sin(a)
            ring.append((side*(28+x+.16*yy),yy,z))
        rings.append(ring if side==1 else ring[::-1])
    shell("Chuteira "+label,rings,legs,sole)

# Pair of shorts with one continuous saddle at the crotch. Each thigh loop
# extends up to its own half of a common waist perimeter.
def shorts():
    verts, faces, seams, outer = [], [], {}, []
    for side in (1,-1):
        for row, (level, mix) in enumerate([(63,0),(64,.01),(69,.10),(75,.45),(85,1)]):
            ids=[]
            for i,a in enumerate(ANGLES):
                c,s=math.cos(a),math.sin(a)
                # The half-ellipse outside the thigh meets a shared median
                # inseam from front to back; its central point is the lowest.
                x=(1-mix)*(16+14*c)+mix*28*max(c,0)
                y=(15+4*mix)*s-1
                z=level+min(c,0)*11*mix
                if mix==1 and 8<=i<=24 and side==-1:
                    ids.append(seams[i])
                else:
                    ids.append(len(verts))
                    verts.append((side*x,y,z))
                    if mix==1 and 8<=i<=24:
                        seams[i]=ids[-1]
            if row==0:
                faces.append(tuple(ids[::-1] if side==1 else ids))
            else:
                for i in range(32):
                    j=(i+1)%32
                    face=(prev[i],prev[j],ids[j],ids[i])
                    faces.append(face if side==1 else face[::-1])
            prev=ids
        outer.append(ids)
    prev=outer[0][24:]+outer[0][:9]+outer[1][7::-1]+outer[1][:24:-1]
    for z,rx,ry in [(91,28,19),(96,26,18),(99,25,17)]:
        ids=[]
        for i in range(32):
            a=ANGLES[i]-math.pi/2
            ids.append(len(verts))
            verts.append((rx*math.cos(a),ry*math.sin(a)-1,z))
        for i in range(32):
            j=(i+1)%32
            faces.append((prev[i],prev[j],ids[j],ids[i]))
        prev=ids
    faces.append(tuple(prev))
    return mesh("Shorts • pelve e coxas",verts,faces,body,cloth)

shorts()

upright("Pescoço",[(145,0,-3,13,12),(149,0,-4,19,16),
    (155,0,-5,20,17),(163,0,-7,17,17),(174,0,-7,12,13)],head,skin)
# Single head cage. Successive rings turn inward at the lower lip and
# outward at the upper lip to form the oral recess in the same skin surface.
# The gape opens anteriorly and converges on the two cheek hinges.
def shark_head():
    rows=[
        # height, half-width, front, back, rise of smile at the cheeks
        (150,8,12,-10,0),(151,12,19,-13,1),(153,15,26,-15,2),
        (153.8,17,30,-16,6),(155.5,18.2,32,-17,8.5),(156.8,18.5,32,-18,10.5),
        (157.8,18.7,27,-18.6,10.2),(159.5,18.8,15,-19,8.4),
        (163.7,19,14,-20,5.8),(166.2,19.2,25,-21,4.3),
        (167.2,19.5,33,-21.6,4),(169,19.5,36,-22,3.8),
        (172.2,19.2,37,-23.7,2.8),(175,19,34.5,-24,2),
        (178.5,18.8,27,-23,1),(182,18.1,21.5,-21,0),
        (186,16,16,-19,0),(189.5,12,11,-17,0),(191,7,6,-14,0)]
    rings=[]
    for z,rx,front,back,rise in rows:
        ring=[]
        for a in ANGLES:
            c,s=math.cos(a),math.sin(a)
            cheek=abs(c)**1.65 * max(0, min(1,(s+.28)/.6))
            # Concentrate the retraction in the anterior portion, leaving
            # a fleshy wall at each commissure.
            y=front*max(s,0)**.86 + back*max(-s,0)**.96
            if 157.8<=z<=166.2:
                y+=(32-front)*max(s,0)**.86*(1-max(s,0)**3)
            ring.append((rx*power(c,.91),y,z+rise*cheek))
        rings.append(ring)
    obj=shell("Cabeça • focinho e mandíbula",rings,head,skin)
    obj.data.materials.append(recess)
    for k in range(6,10):
        for i,a in enumerate(ANGLES):
            if math.sin(a+math.pi/32)>.48:
                obj.data.polygons[1+k*32+i].material_index=1
shark_head()
for side,label in [(1,"D"),(-1,"E")]:
    foreaft("Olho "+label,[(12,13,179.8,3,3),(15.8,13.4,179.8,4.4,3.3),
        (19,13.3,179.7,4.5,3),(21.8,12.6,179.7,3.1,2.6),(22.4,12.4,179.6,1.4,1.3)],head,eye,side)
    foreaft("Pupila "+label,[(20.5,12.9,179.7,1.8,2),(22.3,12.8,179.8,1.8,2),
        (22.8,12.7,179.8,1.4,1.7)],head,recess,side)
    sweep("Supercílio "+label,[((side*x,y,z),w,h) for x,y,z,w,h in
        [(5,23,180.4,1.8,1.6),(8,22.5,180.6,3.1,2.4),(12.8,20,182.1,4,2.6),
         (15.8,15.8,184,3.7,2.6),(17,10,184.5,2,2),(16,7,183,1,1)]],head,skin)
    foreaft("Narina "+label,[(30.7,7.8,173.8,2,1.3),(33,7.8,173.8,2,1.3),
        (34.3,7.5,173.7,1.4,.95)],head,recess,side)
# Swept fin with inclined leading edge and long occipital insertion.
upright("Crista",[(174,0,-13,5.4,11),(181,0,-12,5.8,14),
    (186,0,-11,5.4,15),(190,0,-8,4.3,10),(194,0,-9,3.4,7),
    (198,0,-12,2,4),(200,0,-14,.8,1.4),(200,0,-14,.6,.8)],head,skin)
sweep("Cauda",[
 ((0,-12,97),8,9),((-3,-18,92),9,10),((-7,-25,82),9.3,10.5),
 ((-11,-30,65),8.8,10),((-17,-35,48),8,9),
 ((-24,-41,36),7.8,8.6),((-32,-47,32),7,8),
 ((-40,-51,35),6.4,7.4),((-46,-53,43),5.6,6.6),
 ((-49,-52,54),4.3,5.3),((-49,-49,65),2.4,3.2),
 ((-47,-47,72),.7,.85)],tail,skin)

def aim(obj,target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()


def camera(name,position,perspective=False):
    data=bpy.data.cameras.new(name)
    obj=bpy.data.objects.new(name,data)
    studio.objects.link(obj)
    obj.location=position
    aim(obj,(0,-2,99))
    data.type='PERSP' if perspective else 'ORTHO'
    data.ortho_scale=236
    data.lens=75
    data.clip_end=2000
    return obj


cameras=[camera("01_frontal",(0,480,99)),camera("02_traseira",(0,-482,99)),
         camera("03_lateral_esquerda",(-480,-2,99)),camera("04_lateral_direita",(480,-2,99)),
         camera("05_tres_quartos",(-278,405,209),True)]
for name,pos,size,power_w in [
    ("Principal",(-165,270,340),230,1900000),("Preenchimento",(210,100,220),200,1150000),
    ("Recorte",(0,-240,305),180,1800000)]:
    data=bpy.data.lights.new(name,'AREA')
    data.energy, data.shape, data.size=power_w,'DISK',size
    obj=bpy.data.objects.new(name,data)
    studio.objects.link(obj)
    obj.location=pos
    aim(obj,(0,0,95))
scene.world=bpy.data.worlds.new("Estúdio neutro")
scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.25,.25,.25,1)
scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.65
scene.render.engine='CYCLES'
scene.cycles.samples=64
scene.cycles.use_denoising=False
scene.render.resolution_x,scene.render.resolution_y=640,720
scene.render.resolution_percentage=100
scene.render.image_settings.color_mode='RGB'
scene.camera=cameras[-1]
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.region_3d.view_perspective='CAMERA'
        area.spaces.active.overlay.show_overlays=False
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(BLEND),compress=True)
# Reopen the delivered file before rendering any inspection image.
bpy.ops.wm.open_mainfile(filepath=str(BLEND))
scene=bpy.context.scene
for cam in sorted((o for o in scene.objects if o.type=='CAMERA'), key=lambda o:o.name):
    scene.camera=cam
    scene.render.filepath=str(VIEWS/(cam.name+'.png'))
    bpy.ops.render.render(write_still=True)
