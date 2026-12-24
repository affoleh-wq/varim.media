import base64,json,os,subprocess,sys,wave
import numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));E=os.path.dirname(H)
t=open(H+'/plinko.html').read().replace('/*CREST_JS*/',open(E+'/crest.js').read()).replace('__FONT__','data:font/ttf;base64,'+base64.b64encode(open(E+'/fonts/BigShoulders-Bold.ttf','rb').read()).decode()).replace('__LOGO__','data:image/png;base64,'+base64.b64encode(open(E+'/logo.png','rb').read()).decode())
D=json.load(open(sys.argv[1]));out=sys.argv[2];FPS=30;still=os.environ.get('STILL')
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',e))
  pg.set_content(t.replace('__DATA__',json.dumps(D)));pg.wait_for_timeout(500)
  n=pg.evaluate('NFR');ev=pg.evaluate('EVENTS')
  if still:
    for s in still.split(','): pg.evaluate(f'setF({int(float(s)*FPS)})');pg.screenshot(path=f'{out}_{s}.jpg',type='jpeg',quality=85)
    print('frames',n,'events',len(ev));b.close();sys.exit()
  ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',out+'.v.mp4'],stdin=subprocess.PIPE)
  for f in range(n): pg.evaluate(f'setF({f})');ff.stdin.write(pg.screenshot(type='jpeg',quality=90))
  ff.stdin.close();ff.wait();b.close()
# audio: pentatonic plucks per peg row + thuds on landing + soft bed
SR=44100;L=n/FPS;a=np.zeros(int(SR*L)+SR)
pent=[0,3,5,7,10,12,15,17,19,22,24,27,29];base=440*2**((72-69)/12)
def put(sig,t):
  i=int(t*SR);j=min(len(a),i+len(sig));a[i:j]+=sig[:j-i]
for tt,kind,v in ev:
  if kind=='peg':
    f=base*2**(pent[(12-v)%13]/12);n2=int(SR*0.25);x=np.arange(n2)/SR
    put((np.sin(2*np.pi*f*x)+0.3*np.sin(4*np.pi*f*x))*np.exp(-x*22)*0.05,tt)
  else:
    n2=int(SR*0.12);x=np.arange(n2)/SR;put(np.sin(2*np.pi*(90+60*np.exp(-x*40))*x)*np.exp(-x*35)*0.25,tt)
bed=os.path.join(E,'sounds',D.get('sound','lofi')+'.wav')
if os.path.exists(bed):
  w=wave.open(bed);r=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)[:,0]/32768.0
  r=np.tile(r,int(np.ceil(len(a)/len(r))))[:len(a)];a+=r*0.35
a=np.tanh(a*1.2);a=a/np.max(np.abs(a))*0.9
s=(a*32767).astype(np.int16);ww=wave.open(out+'.wav','wb');ww.setnchannels(1);ww.setsampwidth(2);ww.setframerate(SR);ww.writeframes(s.tobytes());ww.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'.v.mp4','-i',out+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-shortest','-movflags','+faststart',out],check=True)
os.remove(out+'.v.mp4');os.remove(out+'.wav');print('ok',out,L)
