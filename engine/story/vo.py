# Narration per line with Kokoro (offline). Models: /tmp/kokoro.onnx, /tmp/kv.bin (github release model-files-v1.0)
import json,sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
D=json.load(open(sys.argv[1]));out=sys.argv[2]
k=Kokoro('/tmp/kokoro.onnx','/tmp/kv.bin');SR=24000;parts=[];tl=[];t=D.get('lead',0.6)
parts.append(np.zeros(int(SR*t)))
for ln in D['lines']:
    a,sr=k.create(ln['say'],voice=D.get('voice','am_michael'),speed=ln.get('speed',D.get('speed',1.05)),lang='en-us')
    d=len(a)/sr;tl.append([t,d]);parts+= [a,np.zeros(int(SR*ln.get('pause',0.35)))];t+=d+ln.get('pause',0.35)
sf.write(out,np.concatenate(parts),SR);json.dump({'tl':tl,'total':t+D.get('tail',1.8)},open(out+'.json','w'))
print('vo',round(t,2))
