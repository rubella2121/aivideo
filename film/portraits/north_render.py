import sys, os
sys.path.insert(0,os.getcwd())
from north_eyes import *
if stage>=1:from north_groom import *
if stage>=2:from north_mail import *
def cam(n,a,h,loc,span,lens=89):
 d=bpy.data.cameras.new(n);d.lens=lens;d.sensor_fit='HORIZONTAL';d.sensor_width=36
 o=link(n,d,studio)
 r=span*lens/36
 o.location=V(loc)+V((sin(a*pi/180)*r,cos(a*pi/180)*r,h*r))
 o.rotation_euler=(V(loc)-o.location).to_track_quat('-Z','Y').to_euler()
 return o
heroCam=cam('01  •  Storm',-28,-.30,(.541,-.265,-1.51),4.91,74)
frontCam=cam('02  •  North',0,.021,(0,-.34,-.577),3.36)
closeCam=cam('03  •  Glabella',-18,-.102,(0,.14,-.227),1.73)
test=cam('04  •  Head study',angle,-.231,(0,-.018,-.386),2.97,87)
sc.camera=closeCam if stage==0 else frontCam if stage==1 else heroCam
l1=light('01   Window',(-3.97,3.51,4.23),(0,0,-.5),895,3.31,4.1,(1,.849,.724))
l2=light('02   Horizon',(3.44,3.27,.16),(0,0,-.59),295,4.1,4.57,(.66,.811,1))
l3=light('03   Breakwater',(-3.23,-3.18,2.95),(0,-.3,-.16),1335,1.61,3.33,(.65,.81,1))
l4=light('04   Crown',(2.51,-3.47,3.81),(0,0,-.68),847,2.47,2.31,(1,.77,.61))
l5=light('05   Eye light',(-1.24,3.81,.671),(0,0,-.01),26,.34,.39,(1,.969,.925))
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.152,.201,.234,1)
sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.59
sc.view_settings.exposure=-.36
sc.cycles.max_bounces=3;sc.cycles.adaptive_threshold=.084
sc.render.resolution_x=W;sc.render.resolution_y=int(1.25*W)
sc.render.resolution_percentage=100
def portrait(tag):
 sc.view_layers[0].cycles.denoising_store_passes=True
 sc.view_layers[0].use_pass_normal=True;sc.view_layers[0].use_pass_diffuse_color=True
 sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.render.image_settings.color_depth='16';sc.render.image_settings.exr_codec='ZIP'
 sc.render.filepath=str(base/'work'/(tag+'.exr'))
 bpy.ops.render.render(write_still=True)
 sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_depth='8';sc.render.image_settings.color_mode='RGB'
 bpy.data.images['Render Result'].save_render(str(base/'work'/(tag+'.png')),scene=sc)
if stage<3:portrait(tag)
else:exec((base/'north_finish.py').read_text())
