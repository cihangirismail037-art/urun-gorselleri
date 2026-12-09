import json,os,zipfile
from PIL import Image
H=os.environ['HOME']
n=json.load(open(H+'/tr_need.json',encoding='utf-8'))
z=zipfile.ZipFile(H+'/mnt/kilif_gorselleri/_to_delete/tr_800.zip','w',zipfile.ZIP_STORED)
def sq(p):
    im=Image.open(p); im.load()
    if im.mode in ('RGBA','LA','P'):
        im=im.convert('RGBA'); bg=Image.new('RGB',im.size,'white'); bg.paste(im,mask=im.split()[-1]); im=bg
    else: im=im.convert('RGB')
    w,h=im.size
    if w!=h:
        s=max(w,h); bg=Image.new('RGB',(s,s),'white'); bg.paste(im,((s-w)//2,(s-h)//2)); im=bg
    if im.size!=(800,800): im=im.resize((800,800),Image.LANCZOS)
    return im
import io
for i,f in enumerate(n['K']):
    b=io.BytesIO(); sq(H+'/mnt/kilif_gorselleri/'+f).save(b,'JPEG',quality=88); z.writestr(f'K/{f}',b.getvalue())
for f in n['G']:
    b=io.BytesIO(); sq(H+'/mnt/gorseller/'+f).save(b,'JPEG',quality=90); z.writestr(f'G/{f}',b.getvalue())
z.close(); print('ok',len(n['K']),len(n['G']))
