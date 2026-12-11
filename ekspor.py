"""Blender -> GLB utk panggung LIVE. blender -b --factory-startup --python ekspor.py"""
import bpy, sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE),'bolo-kit'))
from kit import core as C, kiyo as K
from kit import toon as T
from kit.toon import *
OUT=os.path.join(HERE,'web','model')
WARNA={'sepatu_bolo':'#6C34DC','topi_bolo':'#7637DC','cek_topi':'#7637DC','bolo_wajah':'#CC8C58','cewek_wajah':'#FBCFB6'}
LIM={'kepala':16000,'rambut':60000,'topi':20000,'badan':14000,'jaket':16000,'hand':2600,'tudung':8000}
def polos(m):
    n='x_'+m.name
    if n in bpy.data.materials: return bpy.data.materials[n]
    q=bpy.data.materials.new(n); q.use_nodes=True; b=princ(q); a=princ(m) if any(x.type=='BSDF_PRINCIPLED' for x in m.node_tree.nodes) else None
    if m.name in WARNA: b.inputs['Base Color'].default_value=(*lin(WARNA[m.name]),1)
    elif a and not a.inputs['Base Color'].is_linked: b.inputs['Base Color'].default_value=a.inputs['Base Color'].default_value
    if a:
        b.inputs['Roughness'].default_value=a.inputs['Roughness'].default_value if not a.inputs['Roughness'].is_linked else .5
        b.inputs['Metallic'].default_value=a.inputs['Metallic'].default_value
        e=a.inputs['Emission Strength'].default_value
        if e and not a.inputs['Base Color'].is_linked: b.inputs['Emission Color'].default_value=b.inputs['Base Color'].default_value; b.inputs['Emission Strength'].default_value=e
    return q
def ekspor(nama):
    bpy.context.view_layer.update(); info=[]
    for o in list(bpy.data.objects):
        o.animation_data_clear()
        if '_hand_' in o.name: o.scale=(1,1,1)
        if o.type=='EMPTY' and any(x in o.name for x in ('_arm','_elbow','_hand','_nod','_head','_torso','_antenna','_leg','_knee')) and '_foot' not in o.name: o.rotation_euler=(0,0,0)
        o['hook']=''
        for md in list(o.modifiers):
            if md.type=='HOOK': o['hook']=md.object.name; o['hg']=md.vertex_group
            if md.type in('HOOK','CORRECTIVE_SMOOTH'): o.modifiers.remove(md)
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); tot=0
    src=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
    for o in src:
        ev=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(ev, preserve_all_data_layers=True, depsgraph=dg)
        lim=next((v for k,v in LIM.items() if k in o.name),7000); nt=sum(len(p.vertices)-2 for p in me.polygons)
        mats=[polos(s.material) for s in o.material_slots if s.material] or [polos(m) for m in me.materials if m]
        n=o.name; q=bpy.data.objects.new('tmp',me); bpy.context.scene.collection.objects.link(q)
        for g in o.vertex_groups: q.vertex_groups.new(name=g.name)
        if nt>lim:
            d=q.modifiers.new('d','DECIMATE'); d.ratio=lim/nt; bpy.context.view_layer.update(); dg2=bpy.context.evaluated_depsgraph_get()
            me=bpy.data.meshes.new_from_object(q.evaluated_get(dg2),preserve_all_data_layers=True,depsgraph=dg2); q.modifiers.clear(); q.data=me
        me.materials.clear(); [me.materials.append(m) for m in mats[:1]]
        for p in me.polygons: p.use_smooth=True if nt>60 else p.use_smooth; p.material_index=0
        if o['hook']:
            gi=q.vertex_groups[o['hg']].index; at=me.attributes.new('_w','FLOAT','POINT')
            for v in me.vertices: at.data[v.index].value=sum(g.weight for g in v.groups if g.group==gi)
            q['hook']=o['hook']
        q.vertex_groups.clear(); q.parent=o.parent; q.matrix_parent_inverse=o.matrix_parent_inverse.copy(); q.matrix_basis=o.matrix_basis.copy(); tot+=sum(len(p.vertices)-2 for p in me.polygons)
        bpy.data.objects.remove(o); q.name=n
    for o in list(bpy.data.objects):
        if o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,nama+'.glb'),export_format='GLB',export_yup=False,export_attributes=True,export_extras=True,export_animations=False,export_apply=False,export_skins=False)
    print('EKSPOR',nama,tot,'tris',os.path.getsize(os.path.join(OUT,nama+'.glb'))//1024,'KB')
META={}
def bersih():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    for c in (bpy.data.meshes,bpy.data.curves,bpy.data.materials):
        for x in list(c): c.remove(x)
    C.MATS.clear()
C.setup(end=2)
from kit.bolo import Bolo
from kit.cewek import Cewek
import kit.kamar_bolo as R
for cls,n,kw in ((Bolo,'bolo',{}),(Cewek,'cewek',{'bag':False})):
    bersih(); k=cls(name=n,**kw)
    META[n]=dict(poses={p:list(v) for p,v in pose_table(k).items()},atlas=json.load(open(os.path.join(C.TEX,f'{n}_atlas.json'))),W={'bolo':1.14,'cewek':1.0}[n],fz={'bolo':.38,'cewek':.44}[n],BR=k.BR,
      brow={S:dict(home=list(b['home']),yaw=b['yaw'],tilt=b['tilt']) for S,b in k.brow.items()}, neckz=k.nod.location.z)
    ekspor(n)
META['BROW']=BROW; META['EXPR']=K.EXPR; META['NO_BLINK']=sorted(K.NO_BLINK)
bersih(); R.tampilan(); R.set_belajar(); ekspor('kamar')
json.dump(META,open(os.path.join(OUT,'meta.json'),'w')); print('SELESAI')
