from PIL import Image,ImageDraw,ImageFont
from pathlib import Path

W=H=1024
NAVY='#10233d'; INK='#182333'; PAPER='#f6f1e5'; RED='#b62d2f'; GOLD='#e8b949'; BLUE='#8ec5dc'; GREEN='#2f7657'; MUTED='#5f6870'; LINE='#c9c2b2'
im=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(im)
ser='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'; serb='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; sans='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; sansb='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F=lambda p,n:ImageFont.truetype(p,n)
S=F(ser,14); SB=F(serb,20); B=F(sansb,11); X=F(sans,10)

def txt(x,y,s,font=S,fill=INK,anchor=None): d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def fit(x,y,s,w,font,fill=INK,spacing=2,maxlines=2):
 words=s.split(); lines=[]; line=''
 for z in words:
  q=(line+' '+z).strip()
  if d.textlength(q,font=font)<=w: line=q
  else:
   lines.append(line); line=z
 if line: lines.append(line)
 for i,q in enumerate(lines[:maxlines]): txt(x,y+i*(font.size+spacing),q,font,fill)
 return min(len(lines),maxlines)
def tag(x,y,s,color=RED):
 w=d.textlength(s,font=B)+12; d.rounded_rectangle((x,y,x+w,y+19),3,fill=color);txt(x+6,y+3,s,B,'white');return w
def scene(box,kind):
 x,y,w,h=box; d.rectangle((x,y,x+w,y+h),fill='#d8e7e4')
 if kind=='kyiv':
  d.rectangle((x,y+h*.48,x+w,y+h),fill='#243247');d.polygon([(x+20,y+h*.48),(x+60,y+20),(x+100,y+h*.48)],fill='#56616c');d.rectangle((x+130,y+35,x+210,y+h),fill='#d4c4a4');d.rectangle((x+220,y+48,x+280,y+h),fill='#b7aa8d');d.ellipse((x+55,y+25,x+90,y+60),fill='#d65b37');d.line((x+15,y+12,x+120,y+50),fill='white',width=2)
 elif kind=='korea':
  d.rectangle((x,y+h*.7,x+w,y+h),fill='#7c8c70');d.polygon([(x+40,y+h*.7),(x+145,y+23),(x+250,y+h*.7)],fill='#d8bc72');d.rectangle((x+60,y+48,x+230,y+h*.7),fill='#eee6d1');d.rectangle((x+135,y+28,x+145,y+48),fill=RED);d.ellipse((x+250,y+18,x+280,y+48),fill=GOLD)
 elif kind=='climate':
  d.rectangle((x,y,x+w,y+h),fill=NAVY);d.ellipse((x+35,y+16,x+120,y+101),fill='#3989aa',outline='white',width=2);d.ellipse((x+55,y+35,x+82,y+55),fill='#65a45f');d.ellipse((x+86,y+60,x+112,y+83),fill='#65a45f');d.rounded_rectangle((x+205,y+14,x+222,y+88),8,fill='white');d.rectangle((x+210,y+37,x+217,y+82),fill=RED);d.ellipse((x+202,y+75,x+225,y+98),fill=RED)
 elif kind=='boat':
  d.rectangle((x,y+h*.62,x+w,y+h),fill='#397b9c');d.polygon([(x+50,y+50),(x+220,y+50),(x+190,y+83),(x+80,y+83)],fill='#874739');d.rectangle((x+85,y+32,x+175,y+52),fill='#eee6d1');
  for i in range(6): d.ellipse((x+90+i*18,y+39,x+98+i*18,y+47),fill=NAVY)
 elif kind=='space':
  d.rectangle((x,y,x+w,y+h),fill=NAVY)
  for a,b in [(25,20),(65,45),(250,25),(180,70)]: d.ellipse((x+a,y+b,x+a+3,y+b+3),fill='white')
  d.rectangle((x+115,y+35,x+185,y+58),fill='#b7c1c9');d.polygon([(x+115,y+46),(x+65,y+25),(x+65,y+70)],fill='#5078a2');d.polygon([(x+185,y+46),(x+235,y+25),(x+235,y+70)],fill='#5078a2');d.arc((x+28,y+5,x+270,y+108),185,350,fill=GOLD,width=3)
 elif kind=='diplomacy':
  d.rectangle((x,y+h*.70,x+w,y+h),fill='#6e826c');d.rectangle((x+35,y+57,x+205,y+76),fill='#245d42');
  for i in range(6):d.rectangle((x+48+i*25,y+63,x+64+i*25,y+69),fill=PAPER)
  d.polygon([(x+220,y+76),(x+270,y+40),(x+320,y+76)],fill='#c6ab70')
 elif kind=='oil':
  d.rectangle((x,y+h*.65,x+w,y+h),fill='#255c7b');d.polygon([(x+20,y+60),(x+210,y+60),(x+190,y+83),(x+50,y+83)],fill='#34424b');d.rectangle((x+65,y+40,x+165,y+62),fill='#c8d0cf');d.ellipse((x+245,y+20,x+275,y+72),fill=RED)
 elif kind=='india':
  d.rectangle((x,y+h*.68,x+w,y+h),fill='#76967b');d.polygon([(x+40,y+h*.68),(x+155,y+22),(x+270,y+h*.68)],fill='#dfc27c');
  for i in range(7):d.rectangle((x+70+i*25,y+53,x+82+i*25,y+h*.68),fill='#f2ead5')
 elif kind=='gaza':
  d.rectangle((x,y+h*.65,x+w,y+h),fill='#907b64');
  for i in range(4): d.polygon([(x+15+i*72,y+h*.65),(x+48+i*72,y+32),(x+80+i*72,y+h*.65)],fill=['#d7c5a5','#98b3b6'][i%2])
  d.line((x+5,y+18,x+290,y+75),fill='#5884a3',width=5)
 elif kind=='market':
  d.rectangle((x,y,x+w,y+h),fill=NAVY);pts=[(x+10,y+70),(x+65,y+55),(x+115,y+64),(x+170,y+38),(x+220,y+46),(x+285,y+20)];d.line(pts,fill=GOLD,width=5);d.polygon([(x+285,y+20),(x+266,y+18),(x+280,y+35)],fill=GOLD)
 elif kind=='famine':
  d.rectangle((x,y,x+w,y+h),fill='#d58c3c');d.ellipse((x+55,y+48,x+235,y+86),fill=PAPER);d.line((x+35,y+20,x+130,y+70),fill='#5f412c',width=4);d.line((x+265,y+20,x+175,y+70),fill='#5f412c',width=4)
 elif kind=='quake':
  d.rectangle((x,y,x+w,y+h),fill='#c7d6d1');d.polygon([(x+15,y+72),(x+90,y+22),(x+155,y+72)],fill='#788c86');d.rectangle((x+180,y+43,x+275,y+83),fill=PAPER);d.line((x+0,y+88,x+60,y+77,x+100,y+92,x+150,y+72,x+200,y+90,x+300,y+78),fill=RED,width=4)

def card(x,y,w,h,num,kind,kicker,title,desc,badge):
 d.rectangle((x,y,x+w,y+h),outline=LINE,width=1,fill='#fffdf7');scene((x,y,w,92),kind);d.ellipse((x+8,y+8,x+30,y+30),fill=RED);txt(x+19,y+19,str(num),B,'white','mm');txt(x+8,y+98,kicker.upper(),B,RED);fit(x+8,y+115,title,w-16,SB,INK,1,2);fit(x+8,y+160,desc,w-16,X,MUTED,1,3);tag(x+w-d.textlength(badge,font=B)-20,y+h-25,badge,GREEN)

# masthead
d.rectangle((0,0,W,112),fill=NAVY);txt(24,15,'THE WORLD IN ONE DAY',F(sansb,13),GOLD);txt(1000,15,'9 DRAWN · 23 MORE · 11 REGIONS',B,PAPER,'ra');txt(24,35,'Thursday 3 December 2026',F(serb,45),PAPER);txt(24,87,'What happened — or was first reported — on this day, in any time zone',F(ser,13),'#d9d3c5')
# summary strip
d.rectangle((0,112,W,141),fill='#e8dfca');
for i,(a,b) in enumerate([('EUROPE','WAR'),('EAST ASIA','JUSTICE'),('WORLD','CLIMATE'),('AFRICA','MIGRATION'),('SPACE','SCIENCE')]):
 x=20+i*200;txt(x,120,a,B,RED);txt(x+78,120,b,B,NAVY)
# large cards
card(12,150,326,250,1,'kyiv','Europe · war','Russian strikes kill 25 across Ukraine','German embassy in Kyiv damaged; Kharkiv and other cities mourn. BBC · Reuters','CONFIRMED')
card(349,150,326,250,2,'korea','East Asia · justice','Court upholds Kim Keon Hee’s 5-year term','South Korea’s top court finalises the former first lady’s gifts conviction. AP · Yonhap','FINAL')
card(686,150,326,250,3,'climate','World · climate','November: first month above 2°C','Global temperature averaged 2.05°C above pre-industrial levels. DW · Copernicus','REPORTED')
# mids
items=[
(4,'boat','Africa · migration','100+ feared dead off Mauritania','Boat disaster survivors reach shore; toll reports vary. AFP · IOM','DEVELOPING'),
(5,'diplomacy','East Asia · diplomacy','Kim Jong Un ends Beijing visit','First North Korean state visit in 44 years closes with Xi talks. Reuters','THU'),
(6,'oil','Middle East · energy','Oil rises as Gulf attacks spread','Brent near $96 as shipping risks grow. Reuters','MARKETS'),
(7,'gaza','Middle East · weather','Storm batters Gaza tents','Heavy rain puts displaced families at risk. Reuters','HUMANITARIAN'),
(8,'space','Space · science','Europa Clipper skims Earth','Gravity assist due 20:14 UTC en route to Jupiter. NASA JPL','TONIGHT'),
(9,'india','South Asia · politics','India votes on 850-seat bills','Delimitation and women’s reservation measures pass lower house. Reuters','VOTED')]
for j,it in enumerate(items):
 row=j//3;col=j%3;card(12+337*col,410+190*row,326,180,*it)
# Global map and the rest of the day's breadth.
y=794;d.line((12,y,1012,y),fill=NAVY,width=2);txt(14,y+8,'WHERE THE NEWS HAPPENED',B,NAVY);txt(312,y+8,'ALSO ON THURSDAY 3 DECEMBER — 23 MORE STORIES',B,NAVY)
# Deliberately simple map: recognisable continents, not geographic decoration.
mapy=y+31;d.rectangle((12,mapy,294,993),fill='#e3ece5',outline=LINE)
d.polygon([(28,mapy+50),(54,mapy+24),(107,mapy+30),(130,mapy+58),(104,mapy+75),(75,mapy+67),(60,mapy+97),(42,mapy+84)],fill='#9caf96')
d.polygon([(103,mapy+108),(135,mapy+96),(151,mapy+127),(141,mapy+176),(123,mapy+190),(111,mapy+148)],fill='#9caf96')
d.polygon([(151,mapy+40),(190,mapy+20),(254,mapy+29),(270,mapy+58),(238,mapy+67),(221,mapy+91),(189,mapy+81),(171,mapy+57)],fill='#9caf96')
d.polygon([(171,mapy+88),(212,mapy+83),(229,mapy+112),(214,mapy+163),(186,mapy+151),(177,mapy+119)],fill='#9caf96')
d.polygon([(239,mapy+143),(267,mapy+137),(280,mapy+158),(261,mapy+176),(237,mapy+165)],fill='#9caf96')
for n,(px,py) in enumerate([(170,57),(209,47),(185,72),(126,86),(199,101),(230,72),(250,151),(117,137),(64,67)],1):
 d.ellipse((px-8,mapy+py-8,px+8,mapy+py+8),fill=RED);txt(px,mapy+py,str(n),F(sansb,8),'white','mm')
txt(24,974,'Numbered dots mark the nine pictured stories.',F(sans,8),MUTED)
more=[
'US · Nvidia questioned over China-bound AI chips',
'WORLD · OSCE meets amid Ukraine-war deadlock',
'AFRICA · UN raises Somalia, Sudan famine alarm',
'ASIA · Hyundai opens $2bn Korean EV factory',
'NEPAL · August-flood missing declared dead',
'CHINA · Export curbs placed on legged robots',
'S KOREA · Record $610bn budget passes',
'IRAN · Retaliation threatened if energy sites hit',
'SAUDI · Houthi debris injures four in Riyadh',
'AUSTRALIA · M5.3 quake felt near Mackay',
'JAPAN · Birth-rate cash proposal softened',
'VIETNAM · Belarus president welcomed in Hanoi',
'MARKETS · Asian stocks mixed on Nvidia inquiry',
'INDIA · Honda pivots EV growth away from US',
'SPACE · NASA Terra ends science collection',
'NIGERIA · Public-service reform cohort graduates',
'EUROPE · Air-defence shortage shadows talks',
'GULF · Shipping attacks lift supply worries',
'GLOBAL · Dollar holds near multi-month high',
'BANGLADESH · Hasina flight date debated',
'AUSTRALIA · Open begins with McIlroy at 71',
'TAIWAN · African penguin parade draws crowds',
'WORLD · Disability Day marked across regions']
cols=[more[:12],more[12:]]
for c,arr in enumerate(cols):
 xx=312+c*350
 for r,s in enumerate(arr):
  yy=mapy+r*15;txt(xx,yy,f'{r+10+c*12:02d}',F(sansb,8),RED);txt(xx+20,yy,s,F(sans,8),INK)
d.line((12,998,1012,998),fill=LINE);txt(14,1004,'Every story happened, or was first reported, on Thursday 3 December 2026. Scenes are drawn, not photographs.',F(sans,8),MUTED)

im.save(Path(__file__).with_name('entry.png'),optimize=True)
