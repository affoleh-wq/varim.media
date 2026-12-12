import base64,json,math,subprocess,sys,os
from playwright.sync_api import sync_playwright
E='/home/claude/varim.media/engine'
t=open(''+os.path.dirname(os.path.abspath(__file__))+'/reel.html').read().replace('/*CREST_JS*/',open(E+'/crest.js').read()).replace('__FONT__','data:font/ttf;base64,'+base64.b64encode(open(E+'/fonts/BigShoulders-Bold.ttf','rb').read()).decode()).replace('__LOGO__','data:image/png;base64,'+base64.b64encode(open(E+'/logo.png','rb').read()).decode())
R=os.environ.get('REELDIR','/tmp/reel');os.makedirs(R,exist_ok=True)
D=json.load(open(sys.argv[1]));out=sys.argv[2];FPS=30
durs={1:4.2,2:4.6,3:4.4,4:4.4}
for k in D.get('skip',[]): durs.pop(k,None)
only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for s,du in durs.items():
        if only and s not in only: continue
        pg=br.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',e))
        D['scene']=s;D['dur']=du;D['last']=s==4;pg.set_content(t.replace('__DATA__',json.dumps(D)));pg.wait_for_timeout(500)
        if os.environ.get('STILL'):
            for tt in [float(x) for x in os.environ['STILL'].split(',')]:
                pg.evaluate(f'setT({tt})');pg.screenshot(path=f'{R}/st{s}_{tt}.jpg',type='jpeg',quality=85)
            pg.close();continue
        tmp=f'{R}/sc{s}.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
        for i in range(int(du*FPS)):
            pg.evaluate(f'setT({i/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0;os.rename(tmp,f'{R}/sc{s}.mp4');pg.close()
    br.close()
