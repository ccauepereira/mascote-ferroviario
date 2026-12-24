"""Generate only standalone CAD-00 fixtures in an explicit output directory."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

CONFIG = Path(__file__).with_name("cad00_parameters.json")


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = 'MILLIMETERS'
    bpy.context.preferences.filepaths.save_version = 0


def box(name, dims, at):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def scene_render(name, path, view, center, span):
    scene = bpy.context.scene
    data = bpy.data.cameras.new(name)
    camera = bpy.data.objects.new(name, data)
    scene.collection.objects.link(camera)
    camera.location = Vector(center) + Vector(view).normalized() * span * 2
    camera.rotation_euler = (Vector(center) - camera.location).to_track_quat('-Z', 'Y').to_euler()
    data.type = 'ORTHO'
    data.ortho_scale = span
    data.clip_end = 2000
    scene.camera = camera
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.light = 'STUDIO'
    scene.display.shading.color_type = 'SINGLE'
    scene.display.shading.show_shadows = True
    scene.display.shading.show_cavity = True
    scene.render.resolution_x = 800
    scene.render.resolution_y = 480
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def config():
    params = json.loads(CONFIG.read_text())
    if params["version"] != 1 or params["unit"] != "mm" or params["material"] != "PLA":
        raise ValueError("Contrato exige versão 1, mm e PLA")
    for field in ("pin_height", "base_height", "socket_depth", "density_g_cm3",
                  "key_width", "key_extension", "d_flat", "plaque_height",
                  "glyph_height", "glyph_relief", "base_side", "key_diameter", "key_clearance"):
        value = params[field]
        if not isinstance(value, (float, int)) or not math.isfinite(value) or value <= 0:
            raise ValueError(f"Dimensão inválida: {field}")
    for field in ("diameters", "radial_clearances", "recess_depths",
                  "plaque_clearances", "strokes"):
        values = params[field]
        if not isinstance(values, list) or not values or any(
            type(x) not in (float, int) or not math.isfinite(x) or x <= 0 for x in values
        ):
            raise ValueError(f"Lista inválida: {field}")
    if not 0 < params["socket_depth"] < params["base_height"]:
        raise ValueError("Alojamento cego exige fundo positivo")
    if params["validation_status"] != "experimental_no_physical_test":
        raise ValueError("Configuração CAD-00 exige marcação experimental")
    if len(params["plaque_size"]) != 2 or any(
        type(x) not in (int, float) or not math.isfinite(x) or x <= 0
        for x in params["plaque_size"]
    ):
        raise ValueError("Dimensões da plaquinha inválidas")
    if any(depth >= params["base_height"] for depth in params["recess_depths"]):
        raise ValueError("Rebaixo exige fundo positivo")
    if any(type(angle) is not int or angle < 0 or angle >= 360
           for angle in params["orientations_deg"]):
        raise ValueError("Orientação deve ser inteira em graus entre 0 e 359")
    return params


def bounds(obj):
    vertices = [obj.matrix_world @ v.co for v in obj.data.vertices]
    return [max(v[i] for v in vertices) - min(v[i] for v in vertices) for i in range(3)]


def probe(out):
    reset()
    expected = (20, 15, 5)
    box("CAD00_PROBE", expected, (0, 0, 2.5))
    path = out / "blender/parts/cad00/cad00_primitives.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(path))
    assert all(abs(a-b) < 1e-5 for a,b in zip(bounds(bpy.data.objects["CAD00_PROBE"]), expected))
    print("CAD00_PROBE", bounds(bpy.data.objects["CAD00_PROBE"]))
    scene_render("CAD00_PROBE_CAMERA", out / "fabrication/tests/cad00/renders/probe.png",
                 (1,-1,1), (0,0,2), 30)



def boolean(obj, tool, operation):
    bpy.context.view_layer.objects.active = obj
    mod = obj.modifiers.new("CAD operation", 'BOOLEAN')
    mod.operation = operation
    mod.solver = 'EXACT'
    mod.object = tool
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(tool, do_unlink=True)


def catalog(p):
    for diameter in p["diameters"]:
        for gap in p["radial_clearances"]:
            yield f"R_D{diameter}_C{round(gap*100):03}", "R", diameter, gap, 0
    for kind in ("D", "K"):
        for angle in p["orientations_deg"]:
            yield f"{kind}_A{angle}", kind, p["key_diameter"], p["key_clearance"], angle
    for depth in p["recess_depths"]:
        for gap in p["plaque_clearances"]:
            yield f"P_Z{round(depth*100):03}_C{round(gap*100):03}", "P", depth, gap, 0
    for stroke in p["strokes"]:
        yield f"T_S{round(stroke*100):03}", "T", stroke, 0, 0


def profile(p, kind, diameter, gap, x, z, height, angle):
    radius = diameter / 2
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius+gap,
                                       depth=height, location=(x,0,z))
    obj = bpy.context.object
    if kind == "D":
        max_x = radius-p["d_flat"]+gap
        clip = box("clip", (20,20,height+2), (x+max_x+10,0,z))
        boolean(obj, clip, 'DIFFERENCE')
    if kind == "K":
        width = radius+p["key_extension"]+gap
        key = box("key", (width,p["key_width"]+2*gap,height), (x+width/2,0,z))
        boolean(obj, key, 'UNION')
    obj.rotation_euler.z = math.radians(angle)
    return obj


def lettering(p, name, stroke, offset):
    # Single-stroke Cartesian block lettering, defined in-house for the coupon.
    glyphs = [
        [((0,0),(0,1)),((0,1),(1,1)),((0,.55),(.75,.55))],
        [((0,0),(.5,1)),((.5,1),(1,0)),((.23,.46),(.77,.46))],
        [((1,1),(0,1)),((0,1),(0,0)),((0,0),(1,0))],
    ]
    height = p["glyph_height"]
    width = height * .58
    pitch = width + 2.4
    base = box(name, (pitch*3+3,height+3,2), (offset,0,1))
    for i, glyph in enumerate(glyphs):
        origin = offset + (i-1)*pitch - width/2
        for (ax,ay),(bx,by) in glyph:
            dx,dy = (bx-ax)*width,(by-ay)*(height-stroke)
            z = p["glyph_relief"]
            at = (origin+(ax+bx)*width/2, ((ay+by)/2-.5)*(height-stroke),2+z/2-.1)
            part = box("bar", (math.hypot(dx,dy)+stroke,stroke,z+.2), at)
            part.rotation_euler.z = math.atan2(dy,dx)
            boolean(base,part,'UNION')
    return [base]


def build_variant(p, spec, offset):
    identifier, kind, size, gap, angle = spec
    name = "CAD00_"+identifier
    if kind == "T":
        return lettering(p,name,size,offset)
    base_z = p["base_height"]
    if kind == "P":
        w,h = p["plaque_size"]
        plate = box(name+"_INSERT", (w,h,p["plaque_height"]), (offset-9,0,p["plaque_height"]/2))
        seat = box(name+"_SEAT", (w+4,h+4,base_z), (offset+9,0,base_z/2))
        cutter = box("recess", (w+2*gap,h+2*gap,size+1), (offset+9,0,base_z-size/2+.5))
        boolean(seat,cutter,'DIFFERENCE')
        return [plate,seat]
    male = box(name+"_PIN", (p["base_side"],p["base_side"],base_z), (offset-7,0,base_z/2))
    female = box(name+"_SOCKET", (p["base_side"],p["base_side"],base_z), (offset+7,0,base_z/2))
    pin_h = p["pin_height"]
    pin = profile(p,kind,size,0,offset-7,base_z+pin_h/2-.1,pin_h+.2,angle)
    boolean(male,pin,'UNION')
    depth = p["socket_depth"]
    tool = profile(p,kind,size,gap,offset+7,base_z-depth/2+.5,depth+1,angle)
    boolean(female,tool,'DIFFERENCE')
    return [male,female]


DEMO = ("R_D4_C020", "D_A0", "K_A90", "P_Z120_C020",
        "T_S060", "T_S080", "T_S100", "T_S120")


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--out", type=Path, required=True)
    args.add_argument("--probe", action="store_true")
    args.add_argument("--variant")
    options = args.parse_args(sys.argv[sys.argv.index("--")+1:])
    out = options.out.resolve()
    if options.probe:
        probe(out)
        return
    p = config()
    variants = {s[0]:s for s in catalog(p)}
    reset()
    chosen = [options.variant] if options.variant else DEMO
    for i,name in enumerate(chosen):
        objects = build_variant(p, variants[name], (i%2)*41)
        for obj in objects:
            obj.location.y += (i//2)*16
    if options.variant:
        # Individual runs use a distinct output name.
        path = out / "blender/parts/cad00" / f"{options.variant}.blend"
    else:
        path = out / "blender/parts/cad00/cad00_coupons.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    if not options.variant:
        bpy.ops.wm.open_mainfile(filepath=str(path))
        for name,view in [("three_quarters",(1,-1.4,1.5)),("top",(0,0,1)),("side",(0,-1,.03))]:
            scene_render("CAD00_"+name,out / f"fabrication/tests/cad00/renders/{name}.png",
                         view,(19,24,2),112)


if __name__ == "__main__":
    main()
