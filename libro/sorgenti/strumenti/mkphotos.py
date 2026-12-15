import sys; sys.path.insert(0,'.')
from crop import crop
from PIL import Image, ImageDraw
P={ # out name: (heif base, aspect, pad)
 'c_sed1':('PAG 54 IN POSIZIONE SEDUTA(1)',0.8,0.06),'c_sed2':('PAG 54 IN POSIZIONE SEDUTA',0.8,0.06),
 'c_rot1':('PAGINA 54',1.4,0.12),'c_rot2':('PAGINA 54 ROT LOMBOSACRALE',1.4,0.12),'c_rot3':('PAGINA 54 ROT LOMBOSACRALE(1)',1.4,0.12),
 'c_gat1':('PAG 54 GATTO CAMMELLO_(1)',1.5,0.06),'c_gat2':('PAG 54 GATTO CAMMELLO_',1.5,0.06),
 'c_fle1':('PAG 55 ES PER FLESSORI DELL_ANCA(2)',0.78,0.05),'c_fle2':('PAG 55 ES PER FLESSORI DELL_ANCA(1)',0.78,0.05),'c_fle3':('PAG 55 ES PER FLESSORI DELL_ANCA',0.78,0.05),
 'c_cos1':('PAG 56 ES MUSCOLI POSTERIORI COSCIA(1)',0.85,0.05),'c_cos2':('PAG 56 ES MUSCOLI POSTERIORI COSCIA',0.85,0.05),
 'c_neu1':('pag 74 antiversione',1.8,0.16),'c_neu2':('pag 74 neutra',1.8,0.16),'c_neu3':('pag 74 retroversione',1.8,0.16),
 'c_tfl':('pag 75 test mobilita base(2)',0.8,0.06),'c_tes':('pag 75 test mobilita base(1)',1.6,0.06),'c_tro':('pag 75 test mobilita base',1.1,0.06),
 'c_tap':('pa 75 teset mobilita base apertura anca',0.8,0.06),'c_tca':('pa 75 teset mobilita base mobilità caviglia',0.8,0.06),
 'c_bd1':('PAG 79 BIRD DOG(3)',1.6,0.06),'c_bd2':('PAG 79 BIRD DOG(2)',1.6,0.05),
 'c_bde1':('PAG 79 BIRD DOG ERRORI',1.6,0.05),'c_bde2':('PAG 79 BIRD DOG',1.6,0.1),
 'c_bdr1':('PAG 79 BIRD DOG CON ROWING PROGRESSIONE(1)',1.6,0.06),'c_bdr2':('PAG 79 BIRD DOG CON ROWING PROGRESSIONE(2)',1.6,0.05),
 'c_rt1':('PAG 81 rotazione toracica(6)',0.72,0.06),'c_rt2':('PAG 81 rotazione toracica(4)',0.72,0.06),'c_rt3':('PAG 81 rotazione toracica(5)',0.72,0.06),
 'c_rtp1':('PAG 81 rotazione toracica(2)',1.25,0.07),'c_rtp2':('PAG 81 rotazione toracica',1.25,0.05),
 'c_es1':('pag 81 allungamento estensori lombari(1)',1.6,0.12),'c_es2':('pag 81 allungamento estensori lombari',1.6,0.12),
 'c_db1':('pag 82 dead bug(1)',1.8,0.11),'c_db2':('pag 82 dead bug(2)',1.8,0.11),'c_db3':('pag 82 dead bug',1.8,0.11),
 'c_su1':('PAG 84 SUPERMAN',2.6,0.04),'c_su2':('PAG 84 SUPERMAN(1)',2.6,0.04),'c_su3':('PAG 84 SUPERMAN(2)',2.6,0.04),
 'c_su4':('PAG 84 SUPERMAN(4)',2.6,0.04),'c_su5':('PAG 84 SUPERMAN(3)',2.6,0.04),
 'c_pl1':('PAG 85 PLANK LATERALE',1.5,0.1),'c_pl2':('PAG 85 PLANK LATERALE(4)',1.5,0.1),'c_pl3':('PAG 85 PLANK LATERALE(3)',1.5,0.1),
 'c_pl4':('PAG 85 PLANK LATERALE(1)',1.5,0.1),'c_pl5':('PAG 85 PLANK LATERALE(2)',1.5,0.1),
 'c_ws1':('PAG 86 WALLSIT',0.62,0.05),'c_ws2':('PAG 86 WALL SIT',0.62,0.05),
 'c_cl1':('PAG 86_87(4)',1.9,0.05),'c_cl2':('PAG 86_87(3)',1.9,0.05),'c_cl3':('PAG 86_87(1)',1.9,0.05),'c_cl4':('PAG 86_87',1.9,0.05),
}
th=[]
for k,(n,asp,pad) in P.items():
    im=crop(n,asp,pad=pad,out=f'w/fig/{k}.jpg',size=1300)
    t=im.copy(); t.thumbnail((300,220)); c=Image.new('RGB',(300,240),'white'); c.paste(t,(0,18)); ImageDraw.Draw(c).text((2,2),k,fill='red'); th.append(c)
S=Image.new('RGB',(300*9,240*6),'#999')
for i,c in enumerate(th): S.paste(c,((i%9)*300,(i//9)*240))
S.save('chk.png')
print(len(P))
