"""blender -b --python art/fish/build_mix.py -- <out_dir> guppy|roboray|megalodon|pond"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mixkit import *; import guppy_mix,roboray_mix,megalodon_mix
MODS=dict(guppy=guppy_mix,roboray=roboray_mix,megalodon=megalodon_mix)
out,key=sys.argv[sys.argv.index('--')+1:][:2]; pic=os.path.join(out,'pics'); os.makedirs(pic,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); cam=stage()
AIM=(0,.3,1.2 if key=='megalodon' else .5)
if key!='pond':
    f=MODS[key].make(); objs,r=finish(f,out); export(objs,os.path.join(out,f.name))
    for k,d in dict(VIEWS,behind=(.5,.95,.8)).items(): shot(cam,os.path.join(pic,f'{f.name}_{k}.png'),d,dist=17,target=AIM)
    # shape test: the fish as one black outline
    m=bpy.data.materials.new('K'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0
    for o in objs: o.data.materials[0]=m
    shot(cam,os.path.join(pic,f.name+'_shape.png'),VIEWS['threeq'],size=350,dist=17,target=AIM)
    json.dump(r,open(os.path.join(out,f.name+'_report.json'),'w'),indent=1); print('REPORT',f.name,json.dumps(r))
else:
    # a crowded pond, seen from the bank the way a player would
    import random; random.seed(4); sets=[]
    for m in MODS.values(): o,_=finish(m.make(),os.path.join(out,'pics','tmp')); sets.append(o)
    spots=[(x*8.6+(4.3 if r%2 else 0)-17,r*7.6-10) for r in range(4) for x in range(5)]
    order=[0,1,2,1,0,2,0,1,2,0,1,2,0,0,1,2,0,1,2,1]
    for (x,y),k in zip(spots,order):
        a=random.uniform(0,6.28); z=random.uniform(-.2,.2)
        for o in sets[k]:
            c=o.copy(); c.matrix_world=M.Translation((x+random.uniform(-.8,.8),y+random.uniform(-.8,.8),z))@M.Rotation(a,4,'Z')@o.matrix_world; bpy.context.scene.collection.objects.link(c)
    for g in sets:
        for o in g: o.hide_render=True
    bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,-.75)); w=bpy.context.object; m=bpy.data.materials.new('Water'); m.use_nodes=True
    b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=tuple(c**2.2 for c in rgb('#38b6ee'))+(1,); b.inputs['Roughness'].default_value=.6; w.data.materials.append(m)
    bpy.context.scene.render.resolution_y=900; shot(cam,os.path.join(pic,'pond.png'),(-.1,-1,.62),size=1400,target=(2,1,0),dist=62,fov=36)
