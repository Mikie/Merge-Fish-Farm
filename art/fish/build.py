"""blender -b --python art/fish/build.py -- <out_dir> [old_models/fish dir]"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fishkit import *; import guppy,megalodon
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; old=a[1] if len(a)>1 else None
rep={}
for mod,oldname in ((guppy,'01_Guppy.glb'),(megalodon,'30_CosmicMegalodon.glb')):
    bpy.ops.wm.read_factory_settings(use_empty=True); cam=stage(); f=mod.make(); objs,r=finish(f,out); rep[f.name]=r
    export(objs,os.path.join(out,f.name)); pic=os.path.join(out,'pics'); os.makedirs(pic,exist_ok=True)
    far=dict(dist=12.8 if f.name=='Guppy' else 15.2)
    for k,d in VIEWS.items(): shot(cam,os.path.join(pic,f'{f.name}_{k}.png'),d,**far)
    if old:
        [setattr(o,'hide_render',True) for o in objs]; bpy.ops.import_scene.gltf(filepath=os.path.join(old,oldname))
        shot(cam,os.path.join(pic,f'{f.name}_old.png'),VIEWS['threeq'],**far)
json.dump(rep,open(os.path.join(out,'report.json'),'w'),indent=1); print('REPORT',json.dumps(rep))
