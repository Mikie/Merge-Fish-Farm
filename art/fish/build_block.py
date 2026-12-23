"""blender -b --python art/fish/build_block.py -- <out_dir> [guppy|megalodon]"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from blockkit import *; import guppy_block,megalodon_block
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=a[1] if len(a)>1 else None
for key,mod in (('guppy',guppy_block),('megalodon',megalodon_block)):
    if only and only!=key: continue
    bpy.ops.wm.read_factory_settings(use_empty=True); cam=stage(); f=mod.make(); objs,r=finish_block(f,out); export(objs,os.path.join(out,f.name))
    pic=os.path.join(out,'pics'); os.makedirs(pic,exist_ok=True)
    for k,d in dict(VIEWS,behind=(.5,.95,.8)).items(): shot(cam,os.path.join(pic,f'{f.name}_{k}.png'),d,dist=15 if key=='guppy' else 16.5,target=(0,.3,.35))
    json.dump(r,open(os.path.join(out,f.name+'_report.json'),'w'),indent=1); print('REPORT',f.name,json.dumps(r))
