"""Schermata di scatto. Parte dal modulo gia' modificato da menu.py."""
from menu import *
from fw import PANELS as OB, r2f

base=new;new=bytearray(base);Z=[]
def put(o,d): new[o:o+len(d)]=d;Z.append((o,o+len(d)))
H=lambda o:struct.unpack_from('<H',base,o)[0]
# --- 1. posizioni: spostamento di interi pannelli + poche voci singole (solo rettangolo A = schermo foto)
MOVE={5:(232,-92),7:(234,-92),8:(230,-92),16:(-130,68),17:(-130,68),20:(170,88),14:(170,88),31:(170,88),26:(168,-8),32:(216,-8),33:(154,-8),40:(198,-8),41:(0,-12),19:(-130,24),12:(46,-30),28:(46,-30),35:(19,-30)}
def ent(p,k): return r2f(U(base,OB[p]+8))+32*k+6
def rect(p,k,r): put(ent(p,k),struct.pack('<4H',*r))
for p,(dx,dy) in MOVE.items():
    for k in range(base[OB[p]+1]):
        r=struct.unpack_from('<4H',base,ent(p,k))
        if any(r): rect(p,k,(r[0]+dx,r[1]+dy,r[2]+dx,r[3]+dy))
SZ=78   # massimo usato da Nikon; piu' grande non e' dimostrato che funzioni
num=lambda x,w:(x,110,x+w,110+SZ)
ONE={2:{0:(0,)*4,1:(24,42,240,96),2:(24,48,66,90),3:(66,46,80,62),4:(70,68,92,86)},
 3:{0:num(24,328),6:(116,206,152,242),9:(86,208,114,236),10:num(24,88),11:num(112,128),12:num(24,88),13:num(112,51),14:num(24,88),15:num(112,102),16:num(24,88),17:num(112,153),18:num(24,88),19:num(112,204),20:num(24,178),21:num(24,102),22:num(24,153),23:num(24,254)},
 4:{0:num(488,128),1:(0,)*4,2:(560,50,582,82),3:(526,52,554,80)},
 6:{0:(28,336,68,360),1:(28,336,130,360),2:(32,372,154,412),9:(80,336,154,360)},
 15:{0:(0,)*4,1:(24,292,56,324),2:(24,292,56,324),3:(58,294,92,314),4:(94,286,148,306),5:(94,306,148,326),6:(94,286,148,306),7:(94,306,148,326),8:(152,294,186,314),9:(188,286,230,304),10:(188,306,230,324)},
 21:{2:(82,250,154,286),3:(160,250,232,286)},
 23:{0:(0,)*4,2:(368,372,440,408)},
 25:{0:(0,)*4,3:(494,372,586,412),4:(499,372,531,412),5:(531,372,563,412),6:(563,372,595,412),7:(596,380,616,410),9:(494,372,586,412)},
 27:{0:(24,246,72,290),1:(72,246,80,260)}}
for p,q in ONE.items():
    for k,r in q.items(): rect(p,k,r)
# --- 2. dimensione dei testi: stili usati solo da questa schermata
STY=r2f(0x4008dcac);NEWS={0x2c:SZ,0x2d:SZ,0x2e:SZ,0x31:36,0x33:20,0x34:20,0x37:36,0x32:20}
for s,px in NEWS.items():
    put(STY+12*s+1,bytes([px]))
# --- 3. colori: tema 1 (scuro), 3 (video scuro); slot 26/27 = diaframma e cursore dell'esposizione
TH=0x86e864;AMB=near('8a6a00');LGREY=near('565e63')
for t in (1,3):
    for k,c in {13:INK,14:DIM,15:INK,16:DIM,17:GREY,18:DIM,26:YEL,27:GREY}.items(): put(TH+62*t+2*k,struct.pack('<H',c))
for t in (0,2):
    for k,c in {17:LGREY,26:AMB,27:LGREY}.items(): put(TH+62*t+2*k,struct.pack('<H',c))
code2=[]
def slot(a,old,nw):   # ldrh rX,[rY,#2*slot], forma corta o lunga
    h,k=H(a),H(a+2)
    if h>>11==17: assert (h>>6&31)==old,hex(a);put(a,struct.pack('<H',h&~(31<<6)|nw<<6))
    else: assert h&0xfff0==0xf8b0 and (k&0xfff)==2*old,(hex(a),hex(h),hex(k));put(a+2,struct.pack('<H',k&0xf000|2*nw))
    code2.append(a)
AP=(0x2622b4,0x2622ea,0x26231c,0x262370,0x2623e8,0x26240e,0x262460,0x2686a0,0x26873a,0x268770,0x2687ac)
for a in AP: slot(a,15,26)
for a in (0x261afe,0x261b0e,0x261b72,0x261b86,0x261c22,0x261c62): slot(a,10,15)
for a in (0x262eaa,0x262f2c,0x262f74,0x262fb4,0x262fe6,0x263020,0x263060,0x2630a0,0x263532,0x263598,0x263994,0x2639b0,0x263a24,0x263b20,0x263c80,0x263ce2,0x263d30,0x263e18): slot(a,17,15)
slot(0x262700,15,27)
# --- 4. immagini: nuovi sfondi + nomi dei modi, tutti dentro lo spazio dei due sfondi originali
area=[(U(base,RT+20*i+12)-B,len(png(base,i))) for i in(4023,4024)]
for a,n in area: put(a,bytes(n))
free2=[list(x) for x in area]
def setpng(i,z):
    for e in free2:
        s=-e[0]%4
        if e[1]>=len(z)+s: a=e[0]+s;e[0]+=len(z)+s;e[1]-=len(z)+s;break
    else: raise SystemExit('spazio finito')
    put(a,z);put(RT+20*i,struct.pack('<I',len(z)));put(RT+20*i+12,struct.pack('<I',a+B))
MONO='/System/Library/Fonts/SFNSMono.ttf'
def lab(d,x,y,t,c,sz=17,anchor='lm',sp=1,wt='Medium'):
    f=ImageFont.truetype(MONO,sz);f.set_variation_by_name(wt);w=sum(d.textlength(ch,f)+sp for ch in t)-sp
    if anchor=='rm': x-=w
    for ch in t: d.text((x,y),ch,font=f,fill=c,anchor='lm');x+=d.textlength(ch,f)+sp
    return w
# etichette disegnate nelle immagini: tempo, diaframma, tre riquadri, poi i modi P S A M e P flessibile
WORDS={'it':['TEMPO','DIAFRAMMA','FORMATO','BIANCO','RESTANO','PROGRAMMA AUTO','PRIORITÀ TEMPI','PRIORITÀ DIAFRAMMA','MANUALE','PROGRAMMA FLEX'],
 'en':['SHUTTER','APERTURE','QUALITY','WB','SHOTS','PROGRAMMED AUTO','SHUTTER PRIORITY','APERTURE PRIORITY','MANUAL','FLEXIBLE PROGRAM']}[sys.argv[3]]
TILES=[(18,158,None),(164,350,WORDS[2]),(356,480,WORDS[3]),(486,622,WORDS[4])]
def bg(back,tile,ink,bar):
    im=Image.new('RGB',(640,480),back);d=ImageDraw.Draw(im);d.rectangle((0,0,639,43),fill=bar);d.rectangle((0,428,639,479),fill=bar)
    for x0,x1,t in TILES:
        d.rectangle((x0,326,x1-1,423),fill=tile)
        if t: w=lab(d,x0+14,348,t,ink);assert x0+14+w<=x1,t
    lab(d,24,222,WORDS[0],ink);lab(d,616,222,WORDS[1],ink,anchor='rm')
    q=im.quantize(16,dither=0);f=io.BytesIO();q.save(f,'PNG',optimize=True,bits=4);return f.getvalue()
setpng(4023,bg('#040505','#0d1316','#939fa6','#040505'));setpng(4024,bg('#f1f1ee','#dcdedd','#565e63','#000000'))
for i,t in zip((3398,3396,3406,3403,3400),WORDS[5:]):
    m=Image.new('L',(216,54),0);w=lab(ImageDraw.Draw(m),0,19,t,255,wt='Semibold');assert w<=216,(t,w);setpng(i,enc(m,'1'))
for o,v in ((0,4024),(2,4023),(4,4024),(6,4023)): put(0x128b354+o,struct.pack('<H',v))   # anche il video usa gli stessi fondi
new=bytes(new)
# --- controlli
a0,a1=(np.frombuffer(x,'u1') for x in(base,new));df2=np.where(a0!=a1)[0];mk=np.zeros(len(new),bool)
for a,e in Z: mk[a:e]=1
assert mk[df2].all() and len(new)==len(orig)
assert not [i for i in range(4132) if not (Image.open(io.BytesIO(png(new,i))).load() or 1)]
tot=int((np.frombuffer(orig,'u1')!=a1).sum())
print('byte cambiati qui',len(df2),'| nel codice',int((df2<0x7c0000).sum()),'in',len(code2),'costanti | totale skin',tot,'%.2f%%'%(100*tot/len(orig)),'| spazio immagini rimasto',[e[1] for e in free2])
# --- render dai byte
def col(t,k): return '#%08x'%U(new,0x869200+4*struct.unpack_from('<H',new,TH+62*t+2*k)[0])
def rc(p,k): return struct.unpack_from('<4H',new,ent(p,k))
def img(p,k,i,t,sl):
    x0,y0,x1,y1=rc(p,k)
    if x1<=x0 or y1<=y0 or not i or i==65535: return ''
    z=png(new,i);w,h=struct.unpack('>II',z[16:24])
    if w>x1-x0 or h>y1-y0: print('IMMAGINE LARGA',p,k,i,(w,h),(x1-x0,y1-y0))
    return f'<i style="left:{x0}px;top:{y0}px;width:{w}px;height:{h}px;background:{col(t,sl)};-webkit-mask:url({uri(z)})"></i>' if z[24]==1 else f'<img src="{uri(z)}" style="left:{x0}px;top:{y0}px">'
def txt(p,k,s,st,t,sl,cell=None):
    x0,y0,x1,y1=rc(p,k);px=new[STY+12*st+1];o=''
    if cell is None:   # allineamento per stile, dalla funzione 0x1fbc34 (dedotto: 1 sinistra, 2 destra, 0 centro)
        al='left' if st in(0x2c,0x2e,0x31,0x39,0x3a) else 'right' if st in(0x2f,0x32,0x33,0x34) else 'center'
        return f'<b style="left:{x0}px;top:{y0}px;width:{x1-x0}px;text-align:{al};line-height:{y1-y0}px;font-size:{px}px;color:{col(t,sl)}">{s}</b>'
    x=x0
    for ch in s:
        w=cell*(.5 if ch in '.' else 1);o+=f'<b style="left:{x}px;width:{w}px;text-align:center;top:{y0}px;line-height:{y1-y0}px;font-size:{px}px;color:{col(t,sl)}">{ch}</b>';x+=w
    return o
def shot(t=1,sp='250',ap='2.8',mode=3406,iso='400',left='1240',ev=0):
    o=[f'<img src="{uri(png(new,struct.unpack_from("<H",new,0x128b354+2*t)[0]))}" style="left:0;top:0">']
    o.append(img(24,0,3027,t,13));o.append(img(2,1,mode,t,15))
    n={1:(12,13),2:(14,15),3:(16,17),4:(18,19)}[len(sp)]
    x0,_,x1,_=rc(3,n[1]);o+=[txt(3,n[0],'1/',0x2e,t,15,cell=(rc(3,n[0])[2]-24)/2),txt(3,n[1],sp,0x2c,t,15,cell=(x1-x0)/len(sp))]
    q=rc(4,0);o.append(txt(4,0,ap,0x2c,t,26,cell=(q[2]-q[0])/2.5))
    o+=[img(16,0,struct.unpack_from('<H',new,0x128b676)[0],t,15),img(16,1,2990,t,15),img(16,2,2993,t,15),img(16,3,2995,t,15)]
    ks=[19] if not ev else [19]+list(range(20,20+3*ev))
    for k in ks:
        r=rc(17,k)
        o.append(img(17,k,struct.unpack_from('<H',new,0x128b74a+2*k)[0],t,26) if new[ent(17,k)+18]==1 else f'<i style="left:{r[0]}px;top:{r[1]}px;width:{r[2]-r[0]}px;height:{r[3]-r[1]}px;background:{col(t,26)}"></i>')
    o+=[img(27,0,3254,t,17),img(21,2,struct.unpack_from('<H',new,0x128b8cc+6)[0],t,17),img(21,3,struct.unpack_from('<H',new,0x128c0d8)[0],t,17),img(32,0,3785,t,17),img(33,0,4028,t,17),img(26,2,3743,t,17)]
    o+=[txt(6,0,'ISO',0x33,t,27),txt(6,2,iso,0x31,t,15)]
    o+=[img(19,2,608,t,15),img(19,3,3727,t,15),img(19,4,4018,t,15),img(19,5,3773,t,15),img(23,2,3889,t,15),txt(25,3,left,0x37,t,15)]
    return '<div class=s>'+''.join(o)+'</div>'
