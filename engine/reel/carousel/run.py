import base64,json,os
from playwright.sync_api import sync_playwright
E='/home/claude/varim.media/engine'
t=open('/tmp/car/car.html').read().replace('/*CREST_JS*/',open(E+'/crest.js').read()).replace('__FONT__','data:font/ttf;base64,'+base64.b64encode(open(E+'/fonts/BigShoulders-Bold.ttf','rb').read()).decode()).replace('__LOGO__','data:image/png;base64,'+base64.b64encode(open(E+'/logo.png','rb').read()).decode())
D=json.load(open('/tmp/car/wknd.json'));D['total']=len(D['pages']);os.makedirs('/tmp/car/out',exist_ok=True)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
  for i in range(1,D['total']+1):
    pg=b.new_page(viewport={'width':1080,'height':1350});pg.on('pageerror',lambda e:print('ERR',e))
    D['slide']=i;pg.set_content(t.replace('__DATA__',json.dumps(D)));pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/car/out/slide_{i}.jpg',type='jpeg',quality=92);pg.close()
  b.close()
from PIL import Image
n=D['total'];m=Image.new('RGB',(n*432+(n-1)*10,540),'#222')
for i in range(n): m.paste(Image.open(f'/tmp/car/out/slide_{i+1}.jpg').resize((432,540)),(i*442,0))
m.save('/tmp/car/sheet.jpg')
