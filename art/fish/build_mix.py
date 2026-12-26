"""blender -b --python art/fish/build_mix.py -- <out_dir> <fish>|pond"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mixkit import *; import importlib
KEYS='guppy bowbetta coolcarp tophattrout toasterfish partypuffer chefsalmon kingkoi discodory astroangelfish wizardwrasse roboray icecreameel megalodon vikingpike pirateperch cowboycod ninjanemo djdolphin burgerbass rockettuna goldengoldfish galaxyguppy lavasnapper unicorntuna ghostgrouper dragonfish alienangler crystalcarp kingkrakenfish gingerbreadguppy elfeel reindeerray snowmanpuffer santasalmon'.split()
MODS={k:importlib.import_module(k+'_mix') for k in KEYS}
out,key=sys.argv[sys.argv.index('--')+1:][:2]; pic=os.path.join(out,'pics'); os.makedirs(pic,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); cam=stage(); AIM=(0,.2,1.2 if key in('megalodon','tophattrout','chefsalmon','kingkoi','discodory','wizardwrasse','lavasnapper','unicorntuna','dragonfish','alienangler','crystalcarp','kingkrakenfish','elfeel','reindeerray','snowmanpuffer','santasalmon') else .7)
if key!='pond':
    mod=MODS[key]; f=mod.make(); objs,r=finish_mix(f,out,mod.SCALE); export(objs,os.path.join(out,f.name))
    for k,d in dict(VIEWS,behind=(.5,.95,.8)).items(): shot(cam,os.path.join(pic,f'{f.name}_{k}.png'),d,dist=17,target=AIM)
    # shape test: the fish as one black outline
    m=bpy.data.materials.new('K'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0
    for o in objs: o.data.materials[0]=m
    shot(cam,os.path.join(pic,f.name+'_shape.png'),VIEWS['threeq'],size=350,dist=17,target=AIM)
    json.dump(r,open(os.path.join(out,f.name+'_report.json'),'w'),indent=1); print('REPORT',f.name,json.dumps(r))
else:
    # a crowded pond, seen from the bank the way a player would. Water height is a guess
    import random,tempfile; random.seed(9); sets=[]
    for m in MODS.values(): sets.append(finish_mix(m.make(),tempfile.mkdtemp(),m.SCALE)[0])
    order=[4,8,1,3,0, 5,13,10,12,2, 6,11,7,9,13, 1,12,8,10,0]; turn=[.4,2.6,-.5,.6,3.5, 3.0,-.7,.2,.3,5.4, -.4,3.4,2.8,.5,2.9, -.3,.4,.2,2.5,.3]
    for n,(k,a) in enumerate(zip(order,turn)):
        r,c=divmod(n,5); x,y=c*8.8+(4.4 if r%2 else 0)-19,17-r*8.2
        x+=random.uniform(-.6,.6); y+=random.uniform(-.6,.6)
        for o in sets[k]:
            q=o.copy(); q.matrix_world=M.Translation((x,y,0))@M.Rotation(a,4,'Z')@o.matrix_world; bpy.context.scene.collection.objects.link(q)
    for g in sets:
        for o in g: o.hide_render=True
    bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,-.75)); w=bpy.context.object; m=bpy.data.materials.new('Water'); m.use_nodes=True
    b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=tuple(c**2.2 for c in rgb('#2ba3e0'))+(1,); b.inputs['Roughness'].default_value=.6; w.data.materials.append(m)
    shot(cam,os.path.join(pic,'pond.png'),(-.1,-1,.72),size=1400,target=(.5,5.5,0),dist=62,fov=33)
