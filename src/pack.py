from config import work
import numpy as np,pickle,gzip,base64,json,math
from pathlib import Path
model,mats=pickle.load(open(work/'model.dat','rb'))
inst=pickle.load(open(work/'inst.dat','rb'))
ranges={};buf=bytearray()
for name,(v,f,m)in sorted(model.items(),key=lambda a: ('江水'in a[0],a[0])):
 p=v[f];a,b,c=p.transpose(1,0,2);n=np.cross(b-a,c-a)
 n/=np.maximum(.000001,np.linalg.norm(n,axis=1)[:,None])
 data=np.zeros((len(f),3,20),'u1')
 data[:,:,:12]=p.copy(order='C').view('u1')
 data[:,:,12:15]=np.round(n[:,None,:]*127).astype('i1')
 data[:,:,16:20]=np.array(mats,'u1')[m,None,:]
 ranges[name]=[len(buf)//20,len(f)*3,*np.round((v.max(0)+v.min(0))*.5,2).tolist(),float(np.linalg.norm(np.ptp(v,axis=0))*.5)]
 buf.extend(data.tobytes())
rig=[]
for group,first,torso,arms,wrists,end,x,y,z,a,h,step,jog in json.loads((work/'walkers.json').read_text('utf8')):
 start=ranges[group][0];a0=start+first*3;a1=start+end*3
 rig.append([[x,y,z,a],[h,step,float(jog),y*1.51+x*3.18],[a0,start+3*torso,start+3*arms,start+3*wrists]])
 buf[20*a0+15:20*a1:20]=bytes([len(rig)])*(a1-a0)
(work/'gait.json').write_text(json.dumps(rig),'utf8')
(work/'raw.bin').write_bytes(buf)
s=base64.b64encode(gzip.compress(buf,3)).decode()
print(len(s))
(work/'buffer.txt').write_text(s)
(work/'data.json').write_text(json.dumps([ranges,[[n,*[round(q,4)for q in p]]for n,*p in inst]],separators=(',',':')))

