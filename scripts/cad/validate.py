"""Validate saved fixtures, all catalog variants, and intentional failures."""
from collections import Counter
import json
from pathlib import Path
import sys
from unittest.mock import patch

import bmesh
import bpy

sys.path.insert(0,str(Path(__file__).resolve().parent))
from build import DEMO, bounds, build_variant, catalog, config, reset


def check(obj):
    bm = bmesh.new()
    try:
        bm.from_mesh(obj.data)
        if not bm.faces or any(not e.is_manifold or not e.is_contiguous for e in bm.edges):
            raise ValueError(f"{obj.name}: malha aberta ou orientação de faces incoerente")
        volume = bm.calc_volume(signed=True)
        if volume <= 0 or any(f.calc_area() < 1e-8 for f in bm.faces):
            raise ValueError(f"{obj.name}: volume/orientação ou área inválidos")
        return volume
    finally:
        bm.free()


def required(name):
    obj = bpy.data.objects.get(name)
    if obj is None or obj.type != "MESH":
        raise ValueError(f"Objeto ausente: {name}")
    return obj


def expect_error(action, msg):
    try:
        action()
    except ValueError as exc:
        if msg not in str(exc):
            raise
    else:
        raise RuntimeError("Esperava falha: "+msg)


def validate_dimensions(p, spec, objects):
    _,kind,size,gap,_ = spec
    if kind in ("R","D","K"):
        base = p["base_height"]
        side = p["base_side"]
        expected = [[side,side,base+p["pin_height"]],[side,side,base]]
    elif kind == "P":
        w,h = p["plaque_size"]
        expected = [[w,h,p["plaque_height"]],[w+4,h+4,p["base_height"]]]
    else:
        height = p["glyph_height"]
        expected = [[(height*.58+2.4)*3+3,height+3,2+p["glyph_relief"]]]
    for obj,want in zip(objects,expected,strict=True):
        assert max(abs(a-b) for a,b in zip(bounds(obj),want)) < 2e-4, (obj.name,bounds(obj),want)

    if kind in ("R","P"):
        # Identify the interior rim at the mouth to measure its
        # cross-section independently of internal triangulation.
        seat = objects[1]
        verts = [seat.matrix_world @ v.co for v in seat.data.vertices]
        top = p["base_height"]
        interior = [v for v in verts if abs(v.z-top)<1e-4 and
                    abs(v.x-seat.location.x)<bounds(seat)[0]/2-.01 and
                    abs(v.y-seat.location.y)<bounds(seat)[1]/2-.01]
        assert interior, seat.name
        width = max(v.x for v in interior)-min(v.x for v in interior)
        target = size+2*gap if kind=="R" else p["plaque_size"][0]+2*gap
        assert abs(width-target)<2e-4, (seat.name,width,target)
        depth = p["socket_depth"] if kind=="R" else size
        floor = [v for v in verts if abs(v.z-(top-depth))<1e-4]
        assert floor, seat.name


def main():
    root = Path(sys.argv[sys.argv.index("--")+1]).resolve()
    p = config()
    catalog_rows = {row[0]:row for row in catalog(p)}
    assert len(catalog_rows)==32
    assert sum(row[1]=="R" for row in catalog_rows.values())==15
    saved = root/"blender/parts/cad00/cad00_coupons.blend"
    bpy.ops.wm.open_mainfile(filepath=str(saved))
    assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8
    inventory = {}
    for identifier in DEMO:
        spec = catalog_rows[identifier]
        suffixes = {"T":("",),"P":("_INSERT","_SEAT")}.get(spec[1],("_PIN","_SOCKET"))
        objs = [required("CAD00_"+identifier+suffix) for suffix in suffixes]
        validate_dimensions(p,spec,objs)
        for obj in objs:
            volume = check(obj)
            inventory[obj.name] = {"xyz_mm": [round(v,4) for v in bounds(obj)],
                                   "volume_mm3": round(volume,4),
                                   "pla_g": round(volume*p["density_g_cm3"]/1000,4)}
    assert set(inventory)=={obj.name for obj in bpy.context.scene.objects if obj.type=="MESH"}
    reset()
    catalog_evidence = []
    for spec in catalog_rows.values():
        objs=build_variant(p,spec,0)
        validate_dimensions(p,spec,objs)
        identifier, kind, size, gap, angle = spec
        record = {"id":identifier,"type":kind,"angle_deg_about_z":angle,"pieces":[]}
        if kind in ("R","D","K"):
            record.update(diameter_mm=size, radial_clearance_mm=gap,
                          diametral_clearance_mm=round(2*gap,4),
                          circular_envelope_socket_mm=round(size+2*gap,4),
                          depth_mm=p["socket_depth"])
        if kind=="P":
            record.update(recess_depth_mm=size, clearance_per_side_mm=gap,
                          projection_mm=round(p["plaque_height"]-size,4))
        if kind=="T":
            record["nominal_stroke_mm"]=size
        for obj in objs:
            volume=check(obj)
            mass=volume*p["density_g_cm3"]/1000
            assert mass < 10
            record["pieces"].append({"name":obj.name,"size_mm":[round(x,4) for x in bounds(obj)],
                                      "volume_mm3":round(volume,4),"pla_g":round(mass,4)})
            bpy.data.objects.remove(obj,do_unlink=True)
        catalog_evidence.append(record)
    for field,value,message in (("radial_clearances",[-.1],"radial_clearances"),
                                ("diameters",[0],"diameters"),("unit","inch","mm")):
        with patch("build.CONFIG") as cfg:
            cfg.read_text.return_value=json.dumps(dict(p,**{field:value}))
            expect_error(config,message)
    expect_error(lambda:required("NONEXISTENT"),"Objeto ausente")
    bpy.ops.mesh.primitive_plane_add()
    expect_error(lambda:check(bpy.context.object),"malha aberta")
    evidence={"variants_tested":len(catalog_rows),"negative_tests":5,"objects":inventory,"catalog":catalog_evidence}
    print(json.dumps(evidence,indent=2))
    (root/"fabrication/tests/cad00/measurements.json").write_text(json.dumps(evidence,indent=2)+"\n")


if __name__=="__main__":
    main()
