"""Gera as maquetes documentais D14 a partir de TELAS-D14.json. Não é UI do runtime."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json, sys
P=Path(__file__).resolve().parent
spec=json.loads((P/'TELAS-D14.json').read_text())
def mockup(s,index):
    W,H=1440,860
    im=Image.new("RGB",(W,H),"#0a1423")
    d=ImageDraw.Draw(im)
    fontdir=Path('/usr/share/fonts/truetype/dejavu')
    def font(sz,b=False):return ImageFont.truetype(str(fontdir/('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf')),sz)
    def text(x,y,t,sz=22,col='#e3edf9',b=False):
        d.text((x,y),t,font=font(sz,b),fill=col)
    def fit(x,y,t,w,sz=22,col='#e3edf9',b=False):
        while sz>16 and d.textlength(t,font=font(sz,b))>w:sz-=1
        text(x,y,t,sz,col,b)
    def rr(box,fill,outline='#293c53',r=13,width=1):d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
    acc=spec["accent"]
    d.rectangle((0,0,W,79),fill='#102135')
    d.ellipse((25,20,64,59),outline=acc,width=3);d.ellipse((36,31,53,48),fill=acc)
    text(82,20,spec["name"],27,b=True); text(82,53,'Projeto de interface D14 · dados ilustrativos',15,col='#a0b6cc')
    rr((1169,19,1415,61),'#172c40',acc);text(1186,29,'CANDIDATO D13',19,acc,True)
    # navigation
    d.rectangle((0,80,251,H),fill='#0f1d2f')
    text(25,111,'ÁREAS DE TRABALHO',15,'#a0b6cc',True)
    for i,q in enumerate(spec['screens'][:3]):
        y=151+i*76;selected=(i==index or index==3 and i==0)
        if selected:rr((10,y-7,241,y+54),'#17354a',acc)
        fit(24,y+3,q['name'],205,22,acc if selected else '#d8e6f7',selected)
    d.line((22,402,229,402),fill='#31465a',width=1)
    fit(24,431,spec['screens'][3]['name'],204,18,acc if index==3 else '#adc0d2',index==3)
    text(24,761,'Perfil de laboratório',17,'#adc0d2')
    text(24,792,'Sem homologação',17,'#adc0d2')
    # header
    fit(280,103,s['name'],1125,34,b=True)
    fit(280,151,s['purpose'],1125,23,'#b1c3d6')
    gap=16;wide=365
    for j,(label,val) in enumerate(s['metrics']):
        x=280+j*(wide+gap);rr((x,199,x+wide,304),'#14263a')
        fit(x+18,216,label,wide-36,18,'#a9bdd1')
        fit(x+18,249,val,wide-36,28,acc,True)
    # left and right panels
    x1,x2=280,946
    rr((x1,325,928,742),'#112337')
    rr((x2,325,1422,742),'#14283d',acc if index==3 else '#34495f',r=12,width=2)
    fit(x1+20,345,s['left'][0],600,25,b=True)
    fit(x2+20,345,s['right'][0],432,25,b=True)
    rows=s['left'][1]; stride=80 if len(rows)==4 else 101
    if index==1 and spec['name'] in ('ÍMPETO','EXEGESE'):
        # Canvas DAG: predecessor on top; branches point to authorized dependents.
        def connector(x1,y1,x2,y2,label=None):
            d.line((x1,y1,x1,(y1+y2)//2,x2,(y1+y2)//2,x2,y2-7),fill=acc,width=3)
            d.polygon([(x2-7,y2-10),(x2+7,y2-10),(x2,y2)],fill=acc)
        def node(box,row):
            x,y,xe,ye=box
            name,state,desc=row
            rr(box,'#182d42',acc if state in ('Pronta','Ambígua') else '#54718b',r=10,width=2)
            fit(x+16,y+13,name,xe-x-32,24,b=True)
            fit(x+16,y+48,state,xe-x-32,20,'#ffc278' if state=='Ambígua' else '#75d5ae' if state=='Verificado' else acc,True)
            if ye-y>=117:fit(x+16,y+80,desc,xe-x-32,18,'#b1c3d6')
        if spec['name']=='ÍMPETO':
            connector(604,510,443,562);connector(604,510,765,562)
            node((432,390,776,510),rows[0]);node((304,562,585,692),rows[1]);node((623,562,904,692),rows[2])
            text(500,526,'Depende de T1',17,'#b1c3d6')
        else:
            connector(603,491,603,545)
            node((390,388,816,491),rows[0]);node((390,545,816,663),rows[1])
            fit(307,697,'Catálogo: 7 capacidades somente leitura',590,20,'#b1c3d6',True)
        rows=[]
    for j,(name,state,desc) in enumerate(rows):
        y=393+j*stride
        # graph inspections represent dependencies for first 2 rows where relevant; list cards still show data
        rr((x1+17,y,x1+631,y+stride-11),'#182d42','#30475d',r=9)
        fit(x1+30,y+9,name,359,23,b=True)
        statecol='#75d5ae' if state in ['Verificado','Disponível','Confirmado','Canônico'] else ('#ffc278' if state in ['Ambígua','Bloqueada','Incerto','Pausada','Não homologado'] else acc)
        sw=min(222,int(d.textlength(state,font=font(17,True)))+24)
        rr((x1+620-sw,y+10,x1+620,y+42),'#0d1d2d',statecol,r=7)
        fit(x1+631-sw,y+16,state,sw-17,17,statecol,True)
        fit(x1+30,y+43,desc,580,20,'#afc2d6')
    for j,(label,val) in enumerate(s['right'][1]):
        y=393+j*83
        fit(x2+20,y+2,label,425,18,'#a9bdd1')
        fit(x2+20,y+31,val,425,23,'#e6f0fa',True)
        if j<3:d.line((x2+20,y+72,1402,y+72),fill='#31495f')
    # actual semantic buttons (illustrative only)
    w=250
    for j,label in enumerate(s['actions']):
        x=1422-w*(2-j)-14*(1-j)
        rr((x,766,x+w,823),acc if j==1 else '#13283d',acc,r=10)
        fw=font(20,True);tw=d.textlength(label,font=fw)
        fit(x+max(12,(w-tw)/2),783,label,w-24,20,'#0b1724' if j==1 else acc,True)
    fit(280,780,'Maquete estática — não é uma tela em execução',580,17,'#9eb1c6')
    return im
for idx,s in enumerate(spec['screens']):
    mockup(s,idx).quantize(colors=128,method=Image.Quantize.MEDIANCUT).save(P/f'D14-tela-{idx+1:02d}.png',optimize=True)
