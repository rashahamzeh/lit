G=[ # key, name, title, ep, date
('ali','Ali Matar','Head of LinkedIn MENA',1,'Tue 5 Jan'),
('hanan','Hanan Wehbi','Founder, Maknoon',2,'Tue 12 Jan'),
('nas','Dr. NAS','DNA Health Corp',3,'Tue 19 Jan'),
('moon','Moon Baz','Partnerships Lead, Meta · Middle East, Africa &amp; Turkey',4,'Tue 26 Jan'),
('rodge','DJ Rodge','Roger Saad · Owner, Mix FM Lebanon',5,'Tue 2 Feb'),
('nakache','Anthony Nakache','Google',6,'Tue 9 Feb'),
('neeta','Neeta Bhushan','',7,'Tue 16 Feb'),
('salame','Anthony Salame','Stand-up comedian',8,'Tue 23 Feb'),
('bakri','Adam Bakri','Actor',9,'Tue 2 Mar'),
('riham','Riham Monzer','Clinical psychologist',10,'Tue 9 Mar'),
('badara','Badara Ndiaye','Former basketball player, artist &amp; creative director',11,'Tue 16 Mar'),
]
import os
have=lambda k:os.path.exists(f'img/{k}_portrait.jpg')
css='''
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,800;1,600&family=Instrument+Sans:wght@400;500;600;700&display=swap');
@page{size:1920px 1080px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Instrument Sans',sans-serif;color:#F2EDE4;background:#0B1F17}
.s{width:1920px;height:1080px;position:relative;overflow:hidden;page-break-after:always;background:#0B1F17}
.tag{font-size:22px;letter-spacing:.28em;text-transform:uppercase;color:#F0C96A;font-weight:600}
h1,h2{font-family:'Playfair Display',serif;font-weight:800;line-height:1}
.foot{position:absolute;left:96px;right:96px;bottom:48px;display:flex;justify-content:space-between;font-size:18px;letter-spacing:.2em;text-transform:uppercase;color:#8A9E94}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,31,23,.96) 0%,rgba(11,31,23,.85) 38%,rgba(11,31,23,.2) 75%,rgba(11,31,23,.1) 100%)}
.gold{color:#F0C96A}
'''
def foot(n): return f'<div class="foot"><span>Luca\'s Insight Track · Season 8</span><span>{n:02d}</span></div>'
S=[]
# cover
S.append(f'''<section class="s"><div class="bg" style="background-image:url(img/hanan_wide.jpg)"></div><div class="shade"></div>
<div style="position:absolute;left:96px;top:140px;width:900px">
<div class="tag">Luca's Insight Track</div>
<h1 style="font-size:150px;margin-top:40px">Season 8<br><span class="gold" style="font-style:italic;font-weight:600">is coming.</span></h1>
<p style="font-size:34px;line-height:1.45;margin-top:48px;color:#E8E3D8;max-width:760px">11 new conversations. Every Tuesday from 5 January 2027.<br>The full season is open for sponsorship.</p></div>{foot(1)}</section>''')
# lineup
rows=''.join(f'<div style="display:flex;align-items:baseline;gap:28px;padding:9px 0;border-bottom:1px solid #254D3A"><span class="gold" style="font-family:Playfair Display;font-size:30px;width:70px">{ep:02d}</span><span style="font-size:36px;font-weight:600;width:420px">{n}</span><span style="font-size:24px;color:#B0BDB7;flex:1">{t}</span><span style="font-size:22px;color:#8A9E94;letter-spacing:.08em;text-transform:uppercase">{d}</span></div>' for k,n,t,ep,d in G)
S.append(f'''<section class="s" style="padding:96px"><div class="tag">The line-up</div><h2 style="font-size:84px;margin:20px 0 24px">Who's in the chair</h2>
<div style="width:1600px">{rows}</div>{foot(2)}</section>''')
# guests
for i,(k,n,t,ep,d) in enumerate(G):
    if have(k):
        pics=f'''<div style="position:absolute;left:96px;top:300px;width:820px;height:560px;background:url(img/{k}_portrait.jpg) center/cover;border-radius:6px"></div>
<div style="position:absolute;left:96px;top:876px;font-size:18px;letter-spacing:.2em;text-transform:uppercase;color:#8A9E94">Guest camera</div>
<div style="position:absolute;left:956px;top:300px;width:868px;height:560px;background:url(img/{k}_wide.jpg) center/cover;border-radius:6px"></div>
<div style="position:absolute;left:956px;top:876px;font-size:18px;letter-spacing:.2em;text-transform:uppercase;color:#8A9E94">Wide · with Luca</div>'''
    else:
        ini=''.join(w[0] for w in n.split()[:2])
        pics=f'''<div style="position:absolute;left:96px;top:300px;width:1728px;height:560px;border:2px dashed #3A4A43;border-radius:6px;display:flex;align-items:center;justify-content:center;flex-direction:column;background:#1A3328">
<div style="font-family:Playfair Display;font-size:160px;color:#254D3A">{ini}</div><div style="font-size:24px;letter-spacing:.2em;text-transform:uppercase;color:#8A9E94;margin-top:12px">Stills to follow</div></div>'''
    S.append(f'''<section class="s"><div style="position:absolute;left:96px;top:96px"><div class="tag">Episode {ep:02d} · {d}</div>
<h2 style="font-size:96px;margin-top:22px">{n}</h2><div style="font-size:30px;color:#B0BDB7;margin-top:14px">{t}</div></div>{pics}{foot(i+3)}</section>''')
n=len(S)+1
# numbers
stat=lambda v,l:f'<div style="flex:1;border-top:2px solid #F0C96A;padding-top:22px"><div style="font-family:Playfair Display;font-size:92px;font-weight:800">{v}</div><div style="font-size:22px;letter-spacing:.16em;text-transform:uppercase;color:#B0BDB7;margin-top:10px">{l}</div></div>'
S.append(f'''<section class="s" style="padding:96px"><div class="tag">Season 8 in numbers</div><h2 style="font-size:84px;margin:24px 0 70px">One season. <span class="gold" style="font-style:italic;font-weight:600">Eleven weeks of you.</span></h2>
<div style="display:flex;gap:56px">{stat('11','Full episodes')}{stat('11','Weeks on air · Jan–Mar 2027')}{stat('22','Trailers · landscape + vertical')}{stat('44','Reels + Quickfire clips')}</div>
<div class="tag" style="margin-top:90px;color:#8A9E94">The reach behind the voice · Oct 2026</div>
<div style="display:flex;gap:56px;margin-top:26px">{stat('29M+','Total views &amp; downloads')}{stat('275K+','YouTube subscribers')}{stat('25K+','Avg. views per new episode')}{stat('200+','Countries reached')}</div>{foot(n)}</section>''')
n+=1
inc=['Host-read sponsor message from Luca in all 11 episodes','"Brought to you by" title card and branded lower-third every week','Sponsor credit in the captions of 22 trailers and 44 reels &amp; Quickfire clips','Season-long credit on YouTube, Spotify, Apple Podcasts and all audio platforms','Exclusive category: one sponsor for the whole season']
li=''.join(f'<div style="display:flex;gap:24px;padding:22px 0;border-bottom:1px solid #254D3A;font-size:32px"><span class="gold">—</span><span>{x}</span></div>' for x in inc)
S.append(f'''<section class="s"><div style="position:absolute;top:0;bottom:0;right:0;width:760px;background:url(img/riham_wide.jpg) 62% center/cover"></div><div style="position:absolute;top:0;bottom:0;right:0;width:760px;background:linear-gradient(90deg,#0B1F17 0%,rgba(11,31,23,0) 35%)"></div>
<div style="position:absolute;left:96px;top:96px;width:1020px"><div class="tag">Sponsor the full season</div><h2 style="font-size:84px;margin:24px 0 40px">Own Season 8.</h2>{li}
<p style="font-size:28px;color:#B0BDB7;margin-top:44px;line-height:1.5">Let's build something worth listening to.<br><span style="color:#F2EDE4">info@lucaallam.com · lucaallam.com</span></p></div>{foot(n)}</section>''')
open('index.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>LIT Season 8</title><style>{css}</style></head><body>{"".join(S)}</body></html>')
print(len(S),'slides')
