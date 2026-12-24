def it(rows,cls=''):
    h=f'<ul class="{cls}">'
    for r in rows:
        h+=f'<li><div class=r><b>{r[0]}</b><i></i><span>{r[1]} <small>DA</small></span></div>'+(f'<p>{r[2]}</p>' if len(r)>2 else '')+'</li>'
    return h+'</ul>'
S='Sauce tomate, ';B='Sauce blanche, ';G='gruyère, mozzarella, cheddar'
froid=[('Salade grecque',500),('Salade César',500),('Salade de thon',500),('Salade macédoine',300)]
chaud=[('Hrira',150),('Bourek',150),('Stick camembert pané',150),('Poulet haché au gruyère fondu',300),('Viande hachée au gruyère fondu',400)]
plats=[('Kebab',600,'Kebab, frites, salade, riz'),('Mariné',600,'Poulet mariné, frites, salade, riz'),('Shawarma',700,'Shawarma, frites, sauce, salade, riz'),('Escalope grillée',600,'Escalope, frites, salade, riz'),('Escalope à la crème',700,'Escalope, crème, frites, salade, riz'),('Crispy',1000,'Tenders, frites, sauce fromagère, gruyère, gouda, sauce algérienne'),('Shawarma cheese',800,'Shawarma gratiné au fromage, frites'),('Le Festin Shawarma',2000,'Shawarma, frites, salade, tomate'),('Le Duo Royal',2500,'Shawarma, crispy, frites, salade, tomate'),('Le Maxi Gourmand',3000,'Shawarma, crispy, viande hachée, frites, salade, tomate')]
rouge=[('Marguerite',250,S+'fromage'),('Marguerite Plus',450,S+G),('Poulet haché',400,S+'poulet haché, fromage'),('Pepperoni',450,S+'pepperoni, fromage'),('Thon',450,S+'thon, fromage'),('Végétarienne',500,S+'oignon, tomate, poivron, champignon, maïs, cheddar'),('Kebab',600,S+G),('Mexicaine',700,S+'poulet, oignon, poivron, maïs, '+G),('Viande hachée',600,S+'viande hachée fraîche, gruyère, cheddar, mozzarella'),('Mixte',750,S+'viande hachée fraîche, poulet, '+G),('2 Viandes',700,S+'blanche, 2 viandes au choix, '+G),('4 Saisons',900,S+'blanche, 4 viandes au choix, '+G)]
blanche=[('Champignon',400,B+'champignon, fromage'),('Poulet',600,B+'poulet, '+G),('Poulet crispy',650,B+'poulet crispy, '+G),('Fermière',700,B+'poulet, champignon, '+G),('Tropicale',700,B+'poulet, dinde fumée, '+G),('4 Fromages',700,B+G+', camembert'),('5 Fromages',800,B+G+', camembert, gouda')]
geant=[('Marguerite',1000),('1 Viande',1600),('2 Viandes',2000),('4 Viandes',2500)]
pain=[('Matlou3e',150),('Spécial',250),('Kebab',300),('Mariné',350),('Viande hachée',350),('Kebab 3 fromages',500),('Mariné 3 fromages',500)]
maison=[('Kebab',500,'Poulet, frites, sauce gruyère, gouda'),('Royale',500,'Mix, sauce gruyère, frites, gouda'),('À la crème',500,'Poulet à la crème, sauce gruyère, frites, gouda'),('Buffalo',500,'Viande hachée fraîche, salade, tomate, frites, dinde fumée, gouda, sauce gruyère'),('Crispy',500,'Poulet crispy, sauce gruyère, frites, gouda'),('California',650,'Viande hachée à la crème, oignon caramélisé, champignon, gouda'),('Le Fromagère',650,'Poulet ou viande hachée, sauce gruyère, gouda, camembert, gruyère'),('Le Parisien',650,'Poulet, champignon, sauce gruyère, oignon caramélisé')]

import sys,re
css="""
@font-face{font-family:Exo;src:url(exo.woff2);font-weight:100 900}
@page{size:%(W)smm %(H)smm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Exo;color:#fff;background:#000;-webkit-print-color-adjust:exact}
section{width:%(W)smm;height:%(H)smm;position:relative;overflow:hidden;background:#000;break-after:page;break-inside:avoid}
section:last-child{break-after:auto}
.pg{position:absolute;left:%(B)smm;top:%(B)smm;width:210mm;height:297mm}.pg>*{position:absolute}img{display:block}
svg.g{overflow:visible;display:block}
ul{list-style:none;display:flex;flex-direction:column;justify-content:space-between}
.r{display:flex;align-items:baseline;gap:2.5mm;white-space:nowrap}
.r b{font-weight:650;font-size:6mm}.r i{flex:1;border-bottom:.5mm dotted #4a6fd0}
.r span{font-weight:750;font-size:6.2mm;color:#25dfe0;font-variant-numeric:tabular-nums}.r small{font-size:.62em;font-weight:600}
.s .r b{font-size:5.3mm}
li p{font-size:4.4mm;line-height:1.3;color:#b9c6e4;font-weight:420;margin-top:.6mm;padding-right:16mm;text-wrap:balance}
.t{object-fit:cover;border-radius:0 14mm 0 14mm}
.panel{background:linear-gradient(160deg,#141c4a,#0b2a3c)}
.sub{font-weight:600;letter-spacing:.12em;white-space:nowrap}
.ft{display:flex;gap:7mm;align-items:center;font-size:4mm;font-weight:600;color:#dbe4fa;white-space:nowrap}
.ft span,.ct span{display:flex;align-items:center;gap:2mm}
svg.i{width:1.15em;height:1.15em;fill:#25dfe0;flex:none}
"""
def pos(x,y,w=None,h=None): return f'left:{x}mm;top:{y}mm;'+(f'width:{w}mm;' if w else '')+(f'height:{h}mm;' if h else '')
def el(c,p,t=''): return f'<div class="{c}" style="{p}">{t}</div>'
def im(n,p,c=''): return f'<img src={n} class="{c}" style="{p}">'
def ul(rows,p,c=''): return it(rows,c).replace('<ul ',f'<ul style="{p}" ',1)
N=[0]
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FT=inst(TTFont('w/exo.woff2'),{'wght':800}); GS=FT.getGlyphSet(); CM=FT.getBestCmap(); UPM=FT['head'].unitsPerEm
def ti(t,x,y,size,white=False,w=800):
    N[0]+=1;k=N[0];z=size/UPM;pen=SVGPathPen(GS,lambda v:f'{v:.3f}');cx=0
    for ch in t:
        g=CM[ord(ch)];GS[g].draw(TransformPen(pen,(z,0,0,-z,cx,size*.86)));cx+=GS[g].width*z+size*.012
    fill='#fff' if white else f'url(#g{k})'
    return f'<svg class=g role=img aria-label="{t}" style="{pos(x,y)}width:{cx:.2f}mm;height:{size*1.2}mm" viewBox="0 0 {cx:.2f} {size*1.2}"><defs><linearGradient id=g{k} gradientUnits="userSpaceOnUse" x1=0 y1={size*.12} x2=0 y2={size}><stop stop-color="#6480ee"/><stop offset=1 stop-color="#22e6dc"/></linearGradient></defs><path d="{pen.getCommands()}" fill="{fill}"/></svg>'
def ic(n):
    if n=='tel': return '<svg class=i viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
    return '<svg class=i viewBox="0 0 24 24">'+re.search(r'<path.*?/>',open(f'w/{n}.svg').read())[0]+'</svg>'
TEL='0542 45 37 92'
def foot(x=16,y=284.5): return el('ft',pos(x,y),f'<span>{ic("tel")}{TEL}</span><span>{ic("instagram")}papyfood</span><span>{ic("tiktok")}@papy.food46</span>')
mk=im('mark2.png',pos(16,13)+'height:36mm')
P=[]
P.append(im('logo2.png',pos(50,17,110))+el('sub',pos(0,154,210)+'text-align:center;font-size:6.6mm','Restaurant · Pizzeria · Sandwichs')+
 im('p1.png',pos(20,176,170)))
P.append(mk+ti('Entrées',50,20,20,True)+
 ti('Entrées froides',16,68,8.6)+ul(froid,pos(16,86,84,56),'s')+im('hsalade.jpg',pos(108,62,105,88),'t')+
 ti('Entrées chaudes',16,170,8.6)+ul(chaud,pos(16,188,115,78))+
 im('bourek.jpg',pos(138,170,75,42),'t')+im('hrira.jpg',pos(138,215,36,51),'t')+im('stick.jpg',pos(177,215,36,24),'t')+im('viande.jpg',pos(177,242,36,24)+'object-position:12% 50%','t')+foot())
P.append(mk+ti('Plats',50,14,17)+ti('savoureux',50,30,17)+ul(plats,pos(16,62,118,212))+
 im('hshaw.jpg',pos(146,-3,67,100),'t')+im('hcreme.jpg',pos(146,100,67,97),'t')+im('hcrispy.jpg',pos(146,200,67,100),'t')+foot())
P.append(im('p1.png',pos(113,-32,126))+mk+ti('Pizza',16,53,19,True)+ti('Sauce rouge',16,73,9.5)+
 ul(rouge,pos(16,98,178,177))+foot()+el('sub',pos(120,284,74)+'text-align:right;font-size:4.4mm;letter-spacing:.02em;color:#25dfe0','Pizza… le goût du bonheur !'))
P.append(im('p2.png',pos(118,-30,112))+mk+ti('Pizza',16,53,19,True)+ti('Sauce blanche',16,73,9.5)+
 ul(blanche,pos(16,93,178,100))+el('panel',pos(-3,206,216,94))+im('p1.png',pos(115,203,125))+
 ti('Pizza géante',16,214,13.5,True)+ul(geant,pos(16,237,86,39))+foot().replace('gap:7mm','').replace('style="','style="gap:4mm;font-size:3.7mm;',1))
P.append(im('sand.png',pos(112,6)+'height:70mm')+mk+ti('Sandwichs',16,51,17,True)+el('sub',pos(16.5,71)+'font-size:5mm;letter-spacing:.08em','Panini · Libanais · Matlou3e')+
 el('panel',pos(98,84,115,216)+'border-radius:14mm 0 0 0')+
 ti('Sandwich pain',16,93,8.6)+ul(pain,pos(16,110,74,84),'s')+
 ti('Pain maison',108,93,8.6)+ul(maison,pos(108,110,88,175))+
 ti('Pour vos commandes',16,208,6.6,False,750)+
 el('sub',pos(16,217)+'font-size:10.6mm;font-weight:800;letter-spacing:.01em',TEL)+
 im('qr.png',pos(16,235,36)+'border-radius:3mm')+
 el('ct',pos(56,236)+'font-size:3.9mm;font-weight:600;line-height:1.3;display:grid;gap:3.2mm;white-space:nowrap',
  f'<span>{ic("facebook")}PAPY FOOD</span><span>{ic("instagram")}papyfood</span><span>{ic("tiktok")}@papy.food46</span><span style="color:#b9c6e4;font-size:3.5mm;white-space:normal;width:36mm">Scannez pour nous trouver sur Maps</span>')+
 el('sub',pos(16,276,76)+'font-size:3.9mm;letter-spacing:0;color:#b9c6e4;white-space:normal;line-height:1.35','Toujours vous servir<br>avec le sourire et plaisir'))
for f,B in (('menu',0),('print',3)):
    c=css%dict(W=210+2*B,H=297+2*B,B=B)
    open(f'w/{f}.html','w').write('<!doctype html><html lang=fr><meta charset=utf8><title>Menu Papy Food</title><style>'+c+'</style>'+''.join(f'<section><div class=pg>{p}</div></section>' for p in P))
