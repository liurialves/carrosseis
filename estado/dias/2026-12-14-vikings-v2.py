import sys; sys.path.insert(0,'/home/claude/carrosseis/scripts')
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import os
R='/home/claude/carrosseis'; U='/root/.claude/uploads/c7e511cf-77b8-51a1-8b2a-56c50432e7ce/'
W,H=1080,1350; OUT=f'{R}/posts/2026-12-14/kenia-2100-vikings'
GOLD=(214,172,98); CREME=(240,230,212)
def F(n,t,w):
    f=ImageFont.truetype(f'{R}/assets/fonts/{n}.ttf',t); ax=f.get_variation_axes()
    f.set_variation_by_axes([w] if len(ax)==1 else [72,w,0,0]); return f
def fundo(p, foco=0.5, esc=0.55):
    im=ImageOps.fit(Image.open(p).convert('RGB'),(W,H),Image.LANCZOS,centering=(0.5,foco))
    im=Image.blend(im, Image.new('RGB',(W,H),(8,8,10)), esc)
    g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
    for y in range(H//3,H): d.line((0,y,W,y),fill=int(215*((y-H/3)/(H*2/3))**1.2))
    im.paste(Image.new('RGB',(W,H),(6,6,8)),(0,0),g); return im
def linhas(d,txt,f,mw):
    ls,cur=[],''
    for p in txt.split(' '):
        t=(cur+' '+p).strip()
        if d.textlength(t,font=f)<=mw: cur=t
        else: ls.append(cur); cur=p
    ls.append(cur)
    if len(ls)>1 and len(ls[-1].split(' '))==1: a=ls[-2].split(' '); ls[-2],ls[-1]=' '.join(a[:-1]),a[-1]+' '+ls[-1]
    return ls
def bloco(im,y,txt,f,cor,gap=1.2,mw=940):
    d=ImageDraw.Draw(im); ls=linhas(d,txt,f,mw); lay=Image.new('L',(W,H),0); dl=ImageDraw.Draw(lay); pos=[]
    for l in ls:
        x=(W-d.textlength(l,font=f))/2; pos.append((x,y,l)); dl.text((x+2,y+5),l,font=f,fill=230,stroke_width=4,stroke_fill=230); y+=int(f.size*gap)
    im.paste(Image.new('RGB',(W,H),(0,0,0)),(0,0),lay.filter(ImageFilter.GaussianBlur(9)))
    for x,yy,l in pos: d.text((x,yy),l,font=f,fill=cor)
    return y
def orn(im,y):
    d=ImageDraw.Draw(im); d.line((W/2-190,y,W/2-24,y),fill=GOLD,width=2); d.line((W/2+24,y,W/2+190,y),fill=GOLD,width=2)
    d.regular_polygon((W/2,y,10),4,rotation=45,fill=GOLD)
def slide(bg,foco,tit,txt,n,tot,esc=0.55,extra=None):
    im=fundo(bg,foco,esc); ft=F('Cinzel',80,800); fb=F('Fraunces',50,500)
    d=ImageDraw.Draw(im); nt=len(linhas(d,tit,ft,940)); nb=len(linhas(d,txt,fb,920)) if txt else 0
    alt=nt*int(80*1.2)+40+nb*int(50*1.3)+(150 if extra else 0); y=H-150-alt
    y=bloco(im,y,tit,ft,GOLD); orn(im,y+14); y+=52
    if txt: y=bloco(im,y,txt,fb,CREME,1.3,920)
    if extra:
        fe=F('Nunito',46,900); tw=d.textlength(extra,font=fe)
        d.rounded_rectangle(((W-tw)/2-60,y+40,(W+tw)/2+60,y+140),50,fill=GOLD); d.text(((W-tw)/2,y+64),extra,font=fe,fill=(20,16,12))
    fr=F('Nunito',26,800); t=f'@liurialves  ·  {n}/{tot}'; d.text(((W-d.textlength(t,font=fr))/2,H-62),t,font=fr,fill=(190,160,110))
    return im
S=[('c168af38',0.6,'Eles não eram só guerreiros.','Eram comerciantes. E sabiam cobrar melhor do que você.'),
   ('1ab15334',0.5,'1. Iam até onde estava o dinheiro.','Os barcos subiam rios rasos e chegavam a mercados onde ninguém chegava. Você fica esperando o cliente bater na porta.'),
   ('de2342f4',0.3,'2. Pesavam a prata na hora.','Sem promessa e sem fiado. Você trabalha fiado e ainda dá desconto.'),
   ('e8129c5c',0.5,'3. Cobravam para não atacar.','Reis ingleses pagavam tributo só para eles irem embora. Quem não tem medo de perder o cliente define o preço.'),
   ('/home/claude/fotos-kenia/IMG_9149.jpg',0.2,'Eu já estive do outro lado.','Precisava de 900 € por mês e recebia 700 €. Em outubro, 252 € em anúncios viraram 1.755 € em atendimentos.'),
   ('/home/claude/fotos-kenia/IMG_9331.jpg',0.25,'Salva este post.','Lê de novo no dia em que você for subir o preço.'),
   ('/home/claude/fotos-kenia/IMG_9149.jpg',0.15,'Viking não dava desconto.','Você também não deveria.')]
tot=8
for i,(b,fo,t,x) in enumerate(S):
    p=b if b.startswith('/') else U+b+'-image.webp'
    im=slide(p,fo,t,x,i+2,tot,0.62 if i in (4,6) else (0.5 if i==5 else 0.55),'Comente CLIENTES' if i==6 else None)
    im.save(f'{OUT}/v2-fatia-{i+1}.jpg',quality=92)
ims=[Image.open(f'{OUT}/CAPA-dono.jpg')]+[Image.open(f'{OUT}/v2-fatia-{i}.jpg') for i in range(1,8)]
sh=Image.new('RGB',(4*370,2*460),'white')
for k,m in enumerate(ims): sh.paste(m.resize((360,450)),((k%4)*370,(k//4)*460))
sh.save(f'{OUT}/prancha-v2.jpg',quality=88); print('ok')
