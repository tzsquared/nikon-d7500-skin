"""Menu a riquadri. Lavora su una copia in memoria: `new` e' il modulo modificato, `zone` le parti che puo' toccare."""
import html, io, os, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from fw import BASE as B, IMG as RT, U, orig, png, text, uri

HERE = os.path.dirname(os.path.abspath(__file__))
new = bytearray(orig)
zone = []
def W(o,v): struct.pack_into('<I',new,o,v);zone.append((o,o+4))
RT=0x121f460
pal=[orig[0x869200+4*i:0x869204+4*i][::-1] for i in range(761)]
def near(h): x=bytes.fromhex(h);return min((sum((a-c)**2 for a,c in zip(x,v[:3])),i) for i,v in enumerate(pal) if v[3]==255)[1]
TILE,FOC,INK,GREY,DIM,YEL=near('11171a'),near('1f282d'),near('ecebe4'),near('97a3aa'),near('5a6066'),near('ffd21f')
HN='/System/Library/Fonts/HelveticaNeue.ttc'
F=lambda z,bold=0: ImageFont.truetype(HN,z,index=bold)
# ---- pagine: ordine, etichette, forma
WW,SS='W','s'
STD='WWssssWW'
SEC={ 'foto':(0x16f0710,1229,1,STD,[5,6,13,14,17,23,8,9, 10,4,16,15,22,21,3,20, 7,12,18,19,2,1,11,0]),
 'fuoco':(0x16ed968,448,3,'D',[3,2,8,4,0,1,5,6]+[7,9]+list(range(10,41))),
 'video':(0x16f3cd4,1230,2,STD,[3,4,15,16,17,5,13,6, 7,2,10,11,12,14,8,9, 1,0]),
 'sistema':(0x16ef900,650,4,'D',[5,3,28,27,24,17,0,35]+[i for i in range(36) if i not in(5,3,28,27,24,17,0,35)]),
 'rivedi':(0x16ef600,226,0,STD,[0,10,2,9,8,6,1,3, 4,5,7]),
 'ritocco':(0x16ee0e8,756,5,'D',[0,1,6,5,2,3,4,11]+[7,8,9,10]+list(range(12,20)))}
REN=dict(x.split('=') for x in '''MENU RIPRODUZIONE=RIVEDI
MENU DI RIPRESA FOTO=FOTO
MENU DI RIPRESA FILMATO=VIDEO
MENU PERSONALIZZAZIONI=CUSTOM
MENU IMPOSTAZIONI=IMPOSTAZIONI
MENU DI RITOCCO=RITOCCO
Qualità dell'immagine=FORMATO
Dimensione dell'immagine=DIMENSIONE
D-Lighting attivo=Luce ombre
NR su esposizioni lunghe=Pose lunghe
Controllo distorsione auto=Distorsione
Riprese intervallate=Intervalli
Impostazioni sensibilità ISO=SENSIBILITÀ ISO
Bilanciamento del bianco=BIANCO
Imposta Picture Control=STILE COLORE
Scegli area immagine=AREA IMMAGINE
Controllo vignettatura=Angoli scuri
NR su ISO elevati=Rumore ISO
HDR (high dynamic range)=HDR
Esposizione multipla=Multipla
Controllo flash=FLASH
Opzioni auto bracketing=BRACKETING
Registrazione NEF (RAW)=OPZIONI RAW
Spazio colore=SPAZIO COLORE
Riduzione dello sfarfallio=Sfarfallio
Modo comando a dist. (ML-L3)=Telecom.
Cartella di memorizzazione=Cartella
Gestisci Picture Control=GESTISCI STILI
Reset menu di ripresa foto=RIPRISTINA FOTO
Reset menu di ripresa filmato=Ripristina
Numero di punti AF=PUNTI AF
Focus Tracking + Lock-On=INSEGUIMENTO
Illuminatore AF incorporato=Luce AF
Mem. punti con orientam.=Orienta
Selezione priorità AF-C=AF-C
Selezione priorità AF-S=AF-S
Attivazione AF=Attiva
Inclusione punti AF=Accendi
Dimens./freq. fotogrammi=RISOLUZIONE
Qualità filmato=QUALITÀ
Attenuazione vento=Taglia vento
VR elettronico=Stabilizza
Ripresa time-lapse=Time-lapse
Tipo file filmato=Tipo file
Sensibilità microfono=MICROFONO
Risposta in frequenza=Voce/Ampia
Luminosità del monitor=LUMINOSITÀ
Lingua (Language)=LINGUA (LANGUAGE)
Modalità aereo=Modo aereo
Opzioni segnale acustico=Suoni
Formatt. card di memoria=FORMATTA SCHEDA
Versione firmware=FIRMWARE
Cancella=CANCELLA
Selez. per invio a smart device=INVIA AL TELEFONO
Nascondi immagine=Nascondi
Classificazione=Voto
Slide show=Slide show
Rotazione auto immagine=Ruota
Ruota foto verticali=Verticali
Cartella di riproduzione=CARTELLA
Opzioni di visualizz. in riprod.=INFO SULLE FOTO
Elaborazione NEF (RAW)=ELABORA RAW
Rifila=RITAGLIA
Raddrizzamento=Raddrizza
Correzione occhi rossi=Occhi rossi
Ridimensiona=Ridimens.
Ritocco rapido=RITOCCO RAPIDO
Monocromatico=BIANCO E NERO
Ripristina impostazioni utente=Ripristina utente
Bilanciamento colore monitor=Colore monitor
Visualizzazione informazioni=Schermata info
Autospegnim. visualizz. info=Autospegni info
Foto di riferimento "Dust off"=Foto "Dust off"
Funz. pulsante Fn telec. (WR)=Fn telecomando (WR)
Pulisci sensore di immagine=Pulisci sensore
Invia a smart device (automatico)=Invio automatico
Blocco scatto con slot vuoto=Blocco senza scheda
Ripristina tutte le impostazioni=Ripristina tutto
Anello messa a fuoco man. AF=Anello manuale AF
Valore increm. sens. ISO=Passi ISO
Step EV in esposizione=Passi EV
Comp. agevolata esposiz.=EV rapida
Regolaz. fine esposimetro=Taratura espos.
Area ponderata centrale=Area centrale
Pulsante di scatto AE-L=Scatto blocca AE
Ritardo autosp. monitor=Spegni monitor
Tempo attesa telecom. (ML-L3)=Attesa telecom.
Vel. scatto modo seq. CL=Velocità CL
Otturat. a prima tend. elettr.=Tendina elettronica
Numerazione sequenza file=Numerazione file
Mostra reticolo mirino=Reticolo mirino
Compens. esposizione flash=Compens. flash
Controllo automatico \ue55a ISO=Auto \ue55a ISO
Assegnaz. contr. personalizz.=Assegna pulsanti
Personalizzazione ghiere=Ghiere
Press. pulsante uso ghiera=Pulsante + ghiera
Esposizione posticipata=Posa ritardata
Limite scatto continuo=Limite raffica
Sovrapposizione immagini=Sovrapponi'''.split('\n'))
# ---- spazio immagini: icone delle schede e linee di sezione, tutte ridisegnate qui sotto
slots={U(orig,0x86c76c+24*c+o) for c in range(8) for o in(0,4,8,12,16)}|{U(orig,0x86c72c+8*c+o) for c in range(8) for o in(0,4)}
fr=sorted((U(orig,RT+20*i+12)-B,len(png(orig,i))) for i in slots);ext=[]
for a,n in fr:
    new[a:a+n]=bytes(n);zone.append((a,a+n))
    if ext and ext[-1][0]+ext[-1][1]==a: ext[-1][1]+=n
    else: ext.append([a,n])
room=sum(n for _,n in ext);jobs=[]
def alloc(n,al=1):
    for e in sorted(ext,key=lambda e:e[1]):
        s=-e[0]%al
        if e[1]>=n+s: a=e[0]+s;e[0]+=n+s;e[1]-=n+s;return a
    raise SystemExit(f'spazio finito per {n}, liberi {sorted(e[1] for e in ext)[-5:]}')
def enc(im,mode):
    f=io.BytesIO()
    if mode=='1':
        a=im.convert('L').point(lambda v:1 if v>110 else 0);p=Image.new('P',im.size,0);p.putpalette([255,255,255,0,0,0]);p.paste(1,mask=a.point(lambda v:255*v));p.save(f,'PNG',optimize=True,bits=1,transparency=bytes([0,255]))
    else: im.save(f,'PNG',optimize=True)
    return f.getvalue()
def job(i,im,mode): jobs.append((i,enc(im,mode)))
sh=Image.open(os.path.join(HERE,'icons.png')).convert('RGBA')
for c in range(8):
    for s,o in enumerate((0,4,8,12,16)): job(U(orig,0x86c76c+24*c+o),sh.crop((c*58,s*56,c*58+58,s*56+56)),'A')
    for o in(0,4):
        i=U(orig,0x86c72c+8*c+o);job(i,Image.new('RGBA',Image.open(io.BytesIO(png(orig,i))).size,(0,0,0,0)),'A')
# 221 e' il segno "--" delle voci con un sottomenu: diventa una freccia, stessa misura 36x36
def mask(w,h,fn): im=Image.new('L',(w*4,h*4),0);fn(ImageDraw.Draw(im));return im.resize((w,h),Image.LANCZOS)
job(221,mask(36,36,lambda d:d.line((12,32,56,76,12,120),fill=255,width=11)),'1')
names=[c+str(k) for c,m in zip('abcdef',(13,7,4,10,8,2)) for k in range(1,m+1)];assert len(names)==44
for k,q in enumerate(names):
    for base,st in((1859,''),(1925,'*')):
        im=Image.new('L',(144,144),0);ImageDraw.Draw(im).text((0,72),q+st,font=F(80),fill=255,anchor='lm');job(base+k,im.resize((36,36),Image.LANCZOS),'1')
# interruttori ON/OFF: cerchio pieno / vuoto, stessa misura 72x36
job(216,mask(72,36,lambda d:d.ellipse((4,16,112,124),fill=255)),'1')
job(215,mask(72,36,lambda d:d.ellipse((8,20,108,120),outline=255,width=8)),'1')
for i,z in sorted(jobs,key=lambda j:-len(j[1])):
    a=alloc(len(z));new[a:a+len(z)]=z;W(RT+20*i,len(z));W(RT+20*i+12,a+B)
# ---- temi dei riquadri: indici 16 (largo) e 9 (piccolo), non usati da nessuna pagina
for idx,lab in((16,GREY),(9,INK)):
    a,c=U(orig,0x86c474+8*idx),U(orig,0x86c478+8*idx)
    for k in range(30):
        v=(lab,DIM)[k%2] if k<6 else (FOC if (k-6)%6 in(2,3,4,5) else TILE) if k<18 else ((YEL if k in(20,22) else 711) if k<24 else 711)
        W(0x869ec4+240*a+8*k,0);W(0x869ec4+240*a+8*k+4,v)
    for k in range(6): W(0x86b454+96*c+8*k,0);W(0x86b454+96*c+8*k+4,(INK,DIM)[k%2])
# ---- geometria
X=lambda c:72+round(c*139.333);RW=(56,194,332);CW=133;RH=131
def cells(shape):
    if shape=='D': return [(X(c),56+r*103,272-(c>0),98) for r in range(4) for c in(0,2)]
    return [(X(0),RW[0],272,RH),(X(2),RW[0],271,RH)]+[(X(c),RW[1],CW,RH) for c in range(4)]+[(X(0),RW[2],272,RH),(X(2),RW[2],271,RH)]
for nm,(pgo,title,cur,shape,order) in SEC.items():
    n=U(orig,pgo+20)&0xffff;assert sorted(order)==list(range(n)),(nm,n,sorted(set(range(n))^set(order)))
    items,par=U(orig,pgo+12)-B,U(orig,pgo+16)-B
    rows=[orig[items+28*i:items+28*i+28] for i in order];ps=[orig[par+4*i:par+4*i+4] for i in order]
    g=[];zone+=[(items,items+28*n),(par,par+4*n)]
    lay=alloc(16+24*8,4);W(pgo+4,lay+B)
    for j,v in enumerate((8,lay+16+B,lay+80+B,lay+144+B)): W(lay+4*j,v)
    for r in range(n):
        x,y,w,h=cells(shape)[r%8];small=w==CW;plain=small or shape=='D';row=bytearray(rows[r])
        struct.pack_into('<I',row,12,9 if plain else 16)
        new[items+28*r:items+28*r+28]=row;new[par+4*r:par+4*r+4]=ps[r]
        lab=(x+10,y+h-42,x+w-4,y+h-10) if small else (x+10,y+8,x+w-24,y+40)
        if r>7: continue   # 8 righe come Nikon: con di piu' il firmware legge fuori tabella dalla seconda pagina
        val=(x+12,y+14,x+84,y+50) if small else (x+12,y+h-56,x+84,y+h-20)
        for j,q in enumerate(((x,y,x+w,y+h),lab,val)): o=lay+16+64*j+8*r;struct.pack_into('<4H',new,o,*q);zone.append((o,o+8))
# ---- testi e stile piccolo
t,s0=U(orig,0xf8c03c+20)-B,U(orig,0xf8c0cc+20)-B;N=(s0-t)//4-1;E=[U(orig,t+4*i) for i in range(N+1)];out=b'';offs=[0];done=set()
for i in range(N):
    q=orig[s0+E[i]:s0+E[i+1]].decode('utf-16le')
    if q in REN: done.add(q);q=REN[q]
    out+=q.encode('utf-16le');offs.append(len(out))
assert len(out)<=E[-1] and set(REN)==done,set(REN)-done
new[s0:s0+E[-1]]=out+bytes(E[-1]-len(out));zone.append((t,s0+E[-1]))
for i,v in enumerate(offs): struct.pack_into('<I',new,t+4*i,v)
sty=U(orig,0xf8c15c+20)-B
for nm,(pgo,title,*_) in SEC.items():
    n=U(orig,pgo+20)&0xffff;it_=U(orig,pgo+12)-B
    for i in [title]+[U(new,it_+28*k)&0xffff for k in range(n)]: new[sty+i]=28;zone.append((sty+i,sty+i+1))
new=bytes(new)
df=np.where(np.frombuffer(orig,'u1')!=np.frombuffer(new,'u1'))[0];mk=np.zeros(len(orig),bool)
for a,e in zone: mk[a:e]=1
assert not (df<0x7c0000).any() and mk[df].all() and len(new)==len(orig)
bad=[i for i in range(4132) if not (lambda i:Image.open(io.BytesIO(png(new,i))).load() or 1)(i)]
assert not bad
print('menu: byte cambiati',len(df),'%.2f%%'%(100*len(df)/len(orig)),'| nel codice',int((df<0x7c0000).sum()),'byte | immagini rotte',bad,'| spazio usato %d di %d'%(room-sum(e[1] for e in ext),room))
# ---- render dai byte
def paint(base,size,th,k): return '#%08x'%U(new,0x869200+4*U(new,base+size*th+8*k+4))
LIVE={('foto',0):608,('foto',1):613,('fuoco',0):702,('fuoco',1):705,('fuoco',2):216,('fuoco',3):215,('fuoco',4):697,('fuoco',5):697,('fuoco',6):216,('fuoco',7):216,('video',2):216,('video',3):215,('sistema',4):215,('foto',8):4028,('video',14):4028,('foto',15):709,('rivedi',6):208,('sistema',14):216,('sistema',15):216}
TXT={('foto',20):'DSC',('foto',21):'D7500',('video',16):'DSC'}
seen=set()
def screen(nm,sel=0,first=0):
    pgo,title,cur,_,_=SEC[nm];lp,it_=U(new,pgo+4)-B,U(new,pgo+12)-B;n=U(new,lp);n=U(new,pgo+20)&0xffff;A=[U(new,lp+4*j)-B for j in(1,2,3)];o=[]
    for c in range(7): o.append(f'<img src="{uri(png(new,U(new,0x86c76c+24*c+(12 if c==cur else 16))))}" style="left:4px;top:{55+c*60}px">')
    o.append(f'<b style="left:{116 if nm=="fuoco" else 78}px;top:8px;line-height:40px;font-size:20px;color:#fff">{html.escape(text(new,title))}</b>')
    if nm=='fuoco': o.append(f'<i style="left:78px;top:8px;width:36px;height:36px;background:#fff;-webkit-mask:url({uri(png(new,1433))})"></i>')
    for r in range(n):
        g=F(20).getlength(text(new,U(new,it_+28*r)&0xffff))+(36 if U(new,it_+28*r+16)&0x800 else 0);e=struct.unpack_from('<4H',new,A[1]+8*(r%8))
        if g>e[2]-e[0] and (nm,r) not in seen: seen.add((nm,r));print('ETICHETTA LARGA',nm,r,text(new,U(new,it_+28*r)&0xffff),round(g),e[2]-e[0])
    for r in range(first,min(n,first+8)):
        k=it_+28*r;ti=U(new,k+12);a,c=U(new,0x86c474+8*ti),U(new,0x86c478+8*ti);st=2 if r==sel else 0
        q=[struct.unpack_from('<4H',new,A[j]+8*(r%8)) for j in range(3)];(x0,y0,x1,y1),(a0,b0,a1,b1),(v0,w0,v1,w1)=q
        lab=text(new,U(new,k)&0xffff);dx=0
        o.append(f'<i style="left:{x0}px;top:{y0}px;width:{x1-x0}px;height:{y1-y0}px;background:{paint(0x869ec4,240,a,6+st)};box-shadow:inset 0 0 0 2px {paint(0x869ec4,240,a,18+st)}"></i>')
        if U(new,k+16)&0x800:
            dx=36;z=png(new,1859+(lambda k:k if k<10 else k+3)(SEC[nm][4][r]));o.append(f'<i style="left:{a0}px;top:{b0-2}px;width:36px;height:36px;background:{paint(0x869ec4,240,a,st)};-webkit-mask:url({uri(z)})"></i>')
        if (nm,r) in TXT: o.append(f'<b style="left:{v0}px;top:{w0}px;line-height:36px;font-size:28px;color:#ecebe4">{TXT[nm,r]}</b>')
        o.append(f'<b style="left:{a0+dx+2}px;top:{b0}px;line-height:{b1-b0}px;font-size:20px;color:{paint(0x869ec4,240,a,st)}">{html.escape(lab)}</b>')
        im=LIVE.get((nm,r),U(new,k+20))
        if 0<im<4132:
            z=png(new,im);w,h=struct.unpack('>II',z[16:24]);pos=f'left:{v0}px;top:{w0}px;width:{w}px;height:{h}px'
            if w>v1-v0 or h>w1-w0: print('IMMAGINE LARGA',nm,lab,im,(w,h))
            o.append(f'<i style="{pos};background:{paint(0x86b454,96,c,st)};-webkit-mask:url({uri(z)})"></i>' if z[24]==1 else f'<img src="{uri(z)}" style="{pos}">')
    return '<div class=s>'+''.join(o)+'</div>'
css='*{margin:0}body{background:#2b3033}.s{position:relative;width:640px;height:480px;background:#000;overflow:hidden;font-family:"Helvetica Neue"}.s *{position:absolute;font-weight:400;white-space:nowrap}.b{display:grid;gap:30px;padding:30px;grid-template-columns:repeat(3,640px)}'
