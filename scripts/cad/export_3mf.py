"""Export the CAD-00 fixture as 3MF Core and independently read it with lib3mf."""
import ctypes
import ctypes.util
import json
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import bpy

CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
MODEL = "3D/3dmodel.model"
REL_TYPE = "http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"
CONTENT_TYPE = "application/vnd.ms-package.3dmanufacturing-3dmodel+xml"
PIECES = [
    ("CAD00_R_D4_C020_PIN","BRANCO","#FFFFFF"),
    ("CAD00_R_D4_C020_SOCKET","PRETO","#171717"),
    ("CAD00_P_Z120_C020_INSERT","VERMELHO","#D71920"),
    ("CAD00_P_Z120_C020_SEAT","AMARELO","#FFCA00"),
]


def export(path):
    scene = bpy.context.scene
    if scene.unit_settings.system != "METRIC":
        raise ValueError("Cena sem unidades métricas")
    factor = scene.unit_settings.scale_length*1000
    if abs(factor-1)>1e-6:
        raise ValueError("CAD-00 exige uma unidade de cena por mm")
    model=ET.Element("model",{"xmlns":CORE,"unit":"millimeter"})
    resources=ET.SubElement(model,"resources")
    palette=ET.SubElement(resources,"basematerials",id="1")
    for _,color,hex_value in PIECES:
        ET.SubElement(palette,"base",name=color,displaycolor=hex_value)
    build=ET.SubElement(model,"build")
    expected={}
    for index,(name,color,_) in enumerate(PIECES):
        obj=bpy.data.objects[name]
        mesh=obj.data
        mesh.calc_loop_triangles()
        points=[tuple(obj.matrix_world@v.co) for v in mesh.vertices]
        faces=[tuple(face.vertices) for face in mesh.loop_triangles]
        object_id=str(index+2)
        item=ET.SubElement(resources,"object",id=object_id,type="model",name=f"{name}_{color}",pid="1",pindex=str(index))
        geometry=ET.SubElement(item,"mesh")
        vertices=ET.SubElement(geometry,"vertices")
        triangles=ET.SubElement(geometry,"triangles")
        for point in points:
            ET.SubElement(vertices,"vertex",dict(zip("xyz",(format(x,".9g") for x in point))))
        for face in faces:
            ET.SubElement(triangles,"triangle",dict(zip(("v1","v2","v3"),map(str,face))))
        ET.SubElement(build,"item",objectid=object_id)
        expected[object_id]=(points,faces)
    with ZipFile(path,"w",compression=ZIP_DEFLATED,allowZip64=False) as z:
        z.writestr("[Content_Types].xml",f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="{CONTENT_TYPE}"/></Types>')
        z.writestr("_rels/.rels",f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/{MODEL}" Id="rel0" Type="{REL_TYPE}"/></Relationships>')
        z.writestr(MODEL,ET.tostring(model,encoding="utf-8",xml_declaration=True))
    return expected


def inspect(path, expected):
    from collections import Counter
    ns="{"+CORE+"}"
    with ZipFile(path) as z:
        assert z.testzip() is None
        rel=ET.fromstring(z.read("_rels/.rels"))[0]
        assert rel.get("Target")=="/"+MODEL and rel.get("Type")==REL_TYPE
        assert CONTENT_TYPE.encode() in z.read("[Content_Types].xml")
        model=ET.fromstring(z.read(MODEL))
    assert model.get("unit")=="millimeter"
    items=model.findall(f"{ns}build/{ns}item")
    assert [i.get("objectid") for i in items]==list(expected)
    summary=[]
    for obj in model.findall(f"{ns}resources/{ns}object"):
        positions=[tuple(float(e.get(k)) for k in "xyz") for e in obj.findall(f".//{ns}vertex")]
        faces=[tuple(int(e.get(k)) for k in ("v1","v2","v3")) for e in obj.findall(f".//{ns}triangle")]
        p0,f0=expected[obj.get("id")]
        assert len(positions)==len(p0) and faces==f0
        assert max(abs(a-b) for p,q in zip(positions,p0) for a,b in zip(p,q))<1e-5
        edges=Counter((a,b) for f in faces for a,b in zip(f,(*f[1:],f[0])))
        assert all(edges[a,b]==edges[b,a]==1 for a,b in edges)
        summary.append({"name":obj.get("name"),"vertices":len(positions),"triangles":len(faces),
                        "size_mm":[round(max(p[i] for p in positions)-min(p[i] for p in positions),5) for i in range(3)]})
    assert len(summary)==4
    return summary


def read_lib3mf(path):
    name=ctypes.util.find_library("3MF")
    if not name:
        return "unavailable"
    lib=ctypes.CDLL(name)
    handle=ctypes.c_void_p
    model,reader=handle(),handle()

    def call(symbol, types, *args):
        function=getattr(lib,"lib3mf_"+symbol)
        function.argtypes=types
        function.restype=ctypes.c_int32
        result=function(*args)
        if result:
            raise RuntimeError(f"lib3mf {symbol}: {result:#x}")

    call("createmodel",[ctypes.POINTER(handle)],ctypes.byref(model))
    try:
        call("model_queryreader",[handle,ctypes.c_char_p,ctypes.POINTER(handle)],
             model,b"3mf",ctypes.byref(reader))
        call("reader_setstrictmodeactive",[handle,ctypes.c_bool],reader,True)
        call("reader_readfromfileutf8",[handle,ctypes.c_char_p],reader,str(path).encode())
        count=ctypes.c_uint32()
        call("reader_getwarningcount",[handle,ctypes.POINTER(ctypes.c_uint32)],reader,ctypes.byref(count))
        assert count.value==0
        return f"{name}: strict read, {count.value} warnings"
    finally:
        if reader.value:
            call("release",[handle],reader)
        call("release",[handle],model)


if __name__=="__main__":
    path=Path(sys.argv[sys.argv.index("--")+1]).resolve()
    result=inspect(path,export(path))
    reader=read_lib3mf(path)
    evidence={"unit":"millimeter","objects":result,"lib3mf":reader}
    print(json.dumps(evidence,indent=2))
    path.with_suffix(".inspection.json").write_text(json.dumps(evidence,indent=2)+"\n")
