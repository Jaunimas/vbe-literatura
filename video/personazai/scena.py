# Veikėjų lapas: python kodas/kadrai.py personazai t 0  -> personazai/test/0000.jpg ir personazai.blend (veikėjai be miesto, atsidaro „Blender“ programoje)
import sys,os
K0=os.path.join(W,'..');sys.path.insert(0,K0+'/rasiklis')
exec(compile(open(K0+'/rasiklis/scene_p.py',encoding='utf8').read().split('# ---- where he is')[0],'rasiklis','exec'),globals())   # raudonasis rašiklis: PEN, penat()
sc.render.resolution_x=1600;sc.render.resolution_y=900;cam.sensor_fit='HORIZONTAL'
def setup():
    zipreset();crowdset(False,False,lambda c:True);wallrest();on(*[o for o,_ in PEN],patch,*BIRD);nar.show('f_smile');boy.show('f_sad');girl.show('f_glhappy');poet.show('f_stone')
def kadras(t):
    y=-62;look((.7,y-31,6.6),(.7,y,5.6),.64)
    nar.pose(pos=(-7.6,y,0),h=-.15,head=(0,0,.02),hR=(1.8,-.4,1.6));boy.pose(pos=(-3.4,y,0),h=-.05,tor=(0,0,.12),head=(.06,0,.12))
    girl.pose(pos=(.6,y,0),h=.05,hL=(-1.0,-.4,-.2),hR=(1.0,-.4,-.2));poet.pose(pos=(4.7,y,0),h=.1);penat(tl_(8.6,y+1,0)@rz(.18),'f_angry');bird((2.7,y-1.6,0),.3)
def pabaiga():   # veikėjai atskirame faile
    keep={o.name for h in HERO for o in h.objs()}|{o.name for o,_ in PEN}|{patch.name}|{o.name for o in PF.values()}|{o.name for o in BIRD}|{'s','c'}
    sc.frame_set(0)
    for o in list(bpy.data.objects):
        if o.name not in keep:bpy.data.objects.remove(o)
        else:o.animation_data_clear()
    bpy.ops.outliner.orphans_purge(do_recursive=True);bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=W+'/personazai.blend',compress=True)
