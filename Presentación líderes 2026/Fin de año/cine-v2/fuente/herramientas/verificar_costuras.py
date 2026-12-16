import sys, subprocess, numpy as np
FF='/opt/homebrew/bin/ffmpeg'; v=sys.argv[1]
p=subprocess.Popen([FF,'-v','error','-i',v,'-vf','scale=320:180','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
sz=320*180; prev=None; d=[]
while True:
    b=p.stdout.read(sz)
    if len(b)<sz: break
    a=np.frombuffer(b,np.uint8).astype(np.float32)
    if prev is not None: d.append(float(np.abs(a-prev).mean()))
    prev=a
d=np.array(d); print('cuadros',len(d)+1,'mediana %.2f p99 %.2f max %.2f'%(np.median(d),np.percentile(d,99),d.max()))
for s in range(250,3000,250):
    i=s-1; print('costura',s,'dif %.2f (vecinos %.2f %.2f)'%(d[i],d[i-1],d[i+1]))
top=np.argsort(d)[-8:][::-1]; print('picos',[(int(i+1),round(float(d[i]),1)) for i in top])
