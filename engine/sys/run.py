import base64,json,os,subprocess,sys
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));E=os.path.dirname(H)
t=open(H+'/sys.html').read().replace('/*CREST_JS*/',open(E+'/crest.js').read()).replace('__FONT__','data:font/ttf;base64,'+base64.b64encode(open(E+'/fonts/BigShoulders-Bold.ttf','rb').read()).decode()).replace('__LOGO__','data:image/png;base64,'+base64.b64encode(open(E+'/logo.png','rb').read()).decode())
D=json.load(open(sys.argv[1]));out=sys.argv[2];FPS=30
dur={'QUIZ':10.5,'HOT':10.2,'KIN':D.get('beat',0.85)*len(D.get('cards',[]))+0.6}[D['mode']]
snd=os.path.join(E,'sounds',D.get('sound','phonk')+'.wav')
stills=os.environ.get('STILL')
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',e))
  pg.set_content(t.replace('__DATA__',json.dumps(D)));pg.wait_for_timeout(400)
  if stills:
    for s in stills.split(','):
      pg.evaluate(f'setT({s})');pg.screenshot(path=f'{out}_{s}.jpg',type='jpeg',quality=85)
  else:
    tmp=out+'.v.mp4'
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-i',snd,'-map','0:v','-map','1:a','-af',f'afade=t=out:st={dur-1}:d=1','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    for i in range(int(dur*FPS)):
      pg.evaluate(f'setT({i/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=90))
    ff.stdin.close();assert ff.wait()==0;os.rename(tmp,out)
  b.close()
print('ok',out,dur)
