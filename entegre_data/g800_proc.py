import json,gzip,base64,os,sys,zipfile,io
from PIL import Image
H=os.environ['HOME']
lst=json.loads(gzip.decompress(base64.b64decode(open(H+'/lst.b64').read())))
K=H+'/mnt/kilif_gorselleri/'; U=H+'/mnt/ENTEGRE/ULUTAŞ/GÖRSELLER/Yeni görsel isimleri/'
out=H+'/g800/'; os.makedirs(out,exist_ok=True)
import time; t=time.time(); n=err=0
for fol,name,o in lst:
    if os.path.exists(out+o): continue
    if time.time()-t>150: break
    try:
        im=Image.open((K if fol=='K' else U)+name); im.load()
        if im.mode in ('RGBA','LA','P'):
            im=im.convert('RGBA'); bg=Image.new('RGB',im.size,'white'); bg.paste(im,mask=im.split()[-1]); im=bg
        else: im=im.convert('RGB')
        w,h=im.size
        if w!=h:
            s=max(w,h); bg=Image.new('RGB',(s,s),'white'); bg.paste(im,((s-w)//2,(s-h)//2)); im=bg
        im=im.resize((800,800),Image.LANCZOS)
        im.save(out+o,'JPEG',quality=88,optimize=True); n+=1
    except Exception as e:
        err+=1; open(H+'/g800_err.txt','a').write(f"{name}\t{e}\n")
print('yapılan',n,'hata',err,'toplam',len(os.listdir(out)),'/',len(lst))
