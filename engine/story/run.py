import base64,json,os,subprocess,sys,wave
import numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));E=os.path.dirname(H)
D=json.load(open(sys.argv[1]));out=sys.argv[2];FPS=30;still=os.environ.get('STILL')
vo=out+'.vo.wav';subprocess.run(['python3',H+'/vo.py',sys.argv[1],vo],check=True);M=json.load(open(vo+'.json'))
t=open(H+'/story.html').read().replace('/*CREST_JS*/',open(E+'/crest.js').read()).replace('__FONT__','data:font/ttf;base64,'+base64.b64encode(open(E+'/fonts/BigShoulders-Bold.ttf','rb').read()).decode()).replace('__LOGO__','data:image/png;base64,'+base64.b64encode(open(E+'/logo.png','rb').read()).decode()).replace('__DATA__',json.dumps(D)).replace('__TL__',json.dumps(M['tl']))
L=M['total'];n=int(L*FPS)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',e))
  pg.set_content(t);pg.wait_for_timeout(500)
  if still:
    for s in still.split(','): pg.evaluate(f'setT({s})');pg.screenshot(path=f'{out}_{s}.jpg',type='jpeg',quality=85)
    print('tl',[round(x[0],2) for x in M['tl']],'total',round(L,1));b.close();sys.exit()
  ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',out+'.v.mp4'],stdin=subprocess.PIPE)
  for f in range(n): pg.evaluate(f'setT({f/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=90))
  ff.stdin.close();ff.wait();b.close()
# mix: music bed (ducked), boom on slams, riser before
SR=44100
def rd(f):
  w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16);ch=w.getnchannels();sr=w.getframerate();x=x.reshape(-1,ch)[:,0]/32768.0
  if sr!=SR: x=np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x)
  return x
a=np.zeros(int(SR*L)+SR)
v=rd(vo);a[:len(v)]+=v*1.0
bed=rd(os.path.join(E,'sounds',D.get('sound','tension')+'.wav'));bed=np.tile(bed,int(np.ceil(len(a)/len(bed))))[:len(a)]
duck=np.ones(len(a))*0.32
for (s,d) in M['tl']: duck[int(s*SR):int((s+d)*SR)]=0.16
from scipy.ndimage import uniform_filter1d
a+=bed*uniform_filter1d(duck,4000)
for ln,(s,d) in zip(D['lines'],M['tl']):
  if ln.get('v',{}).get('slam'):
    x=np.arange(int(SR*1.6))/SR;boom=np.sin(2*np.pi*(40+80*np.exp(-x*12))*x)*np.exp(-x*2.2)*0.9+np.random.randn(len(x))*np.exp(-x*6)*0.25
    i=int(s*SR);a[i:i+len(boom)]+=boom[:len(a)-i]
    r=np.arange(int(SR*1.2))/SR;rise=np.random.randn(len(r))*(r/1.2)**3*0.25;j=max(0,i-len(rise));a[j:i]+=rise[-(i-j):]
a=np.tanh(a*1.1);a=a/np.max(np.abs(a))*0.95
s=(a*32767).astype(np.int16);ww=wave.open(out+'.wav','wb');ww.setnchannels(1);ww.setsampwidth(2);ww.setframerate(SR);ww.writeframes(s.tobytes());ww.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'.v.mp4','-i',out+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
for f in [out+'.v.mp4',out+'.wav',vo,vo+'.json']: os.remove(f)
print('ok',out,round(L,1))
