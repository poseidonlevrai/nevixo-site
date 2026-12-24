# Scène « rue commerçante » (SVG) du site Nevixo : boutiques, repères Google et fenêtres de site
import random
random.seed(7)
W,G=1600,905  # largeur, ligne du trottoir
AW=["#2563eb","#e0614f","#0f8f86","#d49a1c","#7b4fd6","#2563eb","#e0614f","#0f8f86"]
SHOPS=[("BOULANGERIE",0),("COIFFURE",1),("GARAGE",2),("FLEURS",3),("ÉPICERIE",4),("INSTITUT",5),("RESTAURANT",6),("PLOMBERIE",7)]
out=[]
def r(x,y,w,h,f,extra=""): out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" {f} {extra}/>')
# bâtiments
x=-20; i=0; pins=[]
order=[0,1,2,3,4,5,6,7]
widths=[205,190,240,180,215,185,230,200]
tops=[690,640,705,660,650,700,630,675]
for k in order:
    name,ci=SHOPS[k]; w=widths[k]; top=tops[k]
    wall='style="fill:var(--h1)"' if k%2==0 else 'style="fill:var(--h2)"'
    out.append('<g>')
    r(x,top,w,G-top,wall)
    # corniche / toit
    if k%3==0:
        out.append(f'<path d="M{x-6} {top}L{x+w/2} {top-46}L{x+w+6} {top}z" style="fill:var(--h2)" opacity=".9"/>')
    else:
        r(x-5,top-10,w+10,12,'style="fill:var(--h3)"','opacity=".35" rx="2"')
    # fenêtres d'étage
    cols=3 if w>200 else 2
    gap=w/(cols+1)
    for row in range(2 if G-top>300 else 1):
        wy=top+26+row*70
        if wy+44>766: break
        for c in range(cols):
            wx=x+gap*(c+1)-17
            r(wx,wy,34,42,'style="fill:var(--win)"','rx="3"')
            r(wx,wy+19,34,2,'style="fill:var(--h3)"','opacity=".25"')
    # devanture
    fy=790
    r(x+8,fy,w-16,G-fy,'style="fill:var(--h3)"','opacity=".55" rx="3"')
    r(x+20,fy+34,w-86,G-fy-40,'style="fill:var(--win)"','rx="3"')
    r(x+w-58,fy+34,34,G-fy-34,'style="fill:var(--h3)"','opacity=".7" rx="2"')
    out.append(f'<circle cx="{x+w-30}" cy="{fy+70}" r="2.5" fill="#fff" opacity=".7"/>')
    # enseigne
    r(x+18,fy-38,w-36,26,'fill="#fff"','opacity=".92" rx="5"')
    out.append(f'<text x="{x+w/2:.0f}" y="{fy-19}" text-anchor="middle" class="sign">{name}</text>')
    # store à festons
    col=AW[ci]; n=max(6,int((w-16)/24)); sw=(w-16)/n
    d=f'M{x+8} {fy}'
    stripes=[]
    for s in range(n):
        sx=x+8+s*sw
        stripes.append(f'<path d="M{sx:.1f} {fy}h{sw:.1f}v26a{sw/2:.1f} {sw/2:.1f} 0 0 1-{sw:.1f} 0z" fill="{col if s%2==0 else "#fff"}"/>')
    out.append('<g opacity=".95">'+"".join(stripes)+'</g>')
    out.append('</g>')
    pins.append((x+w/2,top))
    x+=w+6
scene_b="".join(out)
# lampadaires
lamps=[]
for lx in [222,640,1050,1460]:
    lamps.append(f'<g><rect x="{lx-3}" y="770" width="6" height="{G-770}" style="fill:var(--h3)"/><path d="M{lx-18} 772h36l-6-14h-24z" style="fill:var(--h3)"/><circle cx="{lx}" cy="780" r="46" fill="url(#lampg)" class="glow"/><circle cx="{lx}" cy="774" r="7" style="fill:var(--lamp)"/></g>')
# repères + fenêtres de site flottantes
fl=[]
picks=[(pins[4],"a"),(pins[5],"b"),(pins[6],"c"),(pins[7],"d")]
for (px,py),cls in picks:
    fl.append(f'<g class="pin {cls}"><g transform="translate({px:.0f} {py-70})"><path d="M0 34C-14 18-22 8-22-4a22 22 0 0 1 44 0c0 12-8 22-22 38z" fill="#fff"/><circle cy="-4" r="9" fill="#2563eb"/><ellipse cy="52" rx="14" ry="4" fill="#0e1220" opacity=".18"/></g></g>')
cards=[(1250,120,"c"),(905,175,"b")]
for cx,cy,cls in cards:
    fl.append(f'''<g class="win {cls}"><g transform="translate({cx} {cy})"><rect width="190" height="122" rx="12" fill="#fff" opacity=".93"/><rect width="190" height="24" rx="12" fill="#fff"/><circle cx="16" cy="12" r="4" fill="#e0614f"/><circle cx="30" cy="12" r="4" fill="#d49a1c"/><circle cx="44" cy="12" r="4" fill="#0f8f86"/><rect x="62" y="7" width="112" height="10" rx="5" fill="#0e1220" opacity=".08"/><rect x="16" y="40" width="96" height="12" rx="4" fill="#0e1220" opacity=".8"/><rect x="16" y="60" width="150" height="7" rx="3.5" fill="#0e1220" opacity=".18"/><rect x="16" y="73" width="124" height="7" rx="3.5" fill="#0e1220" opacity=".18"/><rect x="16" y="92" width="62" height="18" rx="9" fill="#2563eb"/><rect x="124" y="40" width="50" height="50" rx="8" fill="#2563eb" opacity=".16"/></g></g>''')
# curseur
fl.append('<g class="cur"><g transform="translate(1180 270)"><path d="M0 0l0 30 8-7 6 13 6-3-6-12 11-1z" fill="#0e1220" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></g></g>')

svg=f'''<svg id="scene" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--s1)"/><stop offset=".62" style="stop-color:var(--s2)"/><stop offset="1" style="stop-color:var(--s3)"/></linearGradient>
  <radialGradient id="sun"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".12" stop-color="#fff3d8" stop-opacity=".9"/><stop offset=".4" style="stop-color:var(--s3)" stop-opacity=".55"/><stop offset="1" style="stop-color:var(--s3)" stop-opacity="0"/></radialGradient>
  <radialGradient id="lampg"><stop offset="0" style="stop-color:var(--lamp)" stop-opacity=".75"/><stop offset="1" style="stop-color:var(--lamp)" stop-opacity="0"/></radialGradient>
 </defs>
 <rect width="1600" height="1000" fill="url(#sky)"/>
 <g class="stars" fill="#fff"><circle cx="120" cy="90" r="1.6"/><circle cx="260" cy="170" r="1.2"/><circle cx="420" cy="70" r="1.8"/><circle cx="610" cy="140" r="1.1"/><circle cx="760" cy="60" r="1.5"/><circle cx="930" cy="120" r="1.3"/><circle cx="1080" cy="50" r="1.7"/><circle cx="1230" cy="150" r="1.2"/><circle cx="1380" cy="80" r="1.6"/><circle cx="1520" cy="190" r="1.1"/><circle cx="340" cy="260" r="1"/><circle cx="1160" cy="260" r="1"/></g>
 <circle cx="1150" cy="470" r="400" fill="url(#sun)"/>
 <g fill="#fff"><path opacity=".22" d="M90 210c60-34 118-20 150-8 40-34 124-30 158 6 46-10 92 4 118 24H40c10-14 28-22 50-22z"/><path opacity=".16" d="M940 150c70-30 150-22 190 0 50-22 128-14 160 16 40-6 80 6 100 22H880c12-20 32-34 60-38z"/></g>
 <g class="hills" style="fill:var(--h1)" opacity=".5"><path d="M0 680h80v-40h60v-30h50v40h70v-60h40v-20l20-16 20 16v20h40v70h90v-50h60v60h70v-26h40v-100l6-12 4-110 2-30 2 30 4 110 6 12v100h40v30h80v-44h70v40h60v-70h50v50h90v-30h60v50h90v-60h70v40h80v-30h90v50h80V1000H0z"/></g>
 <g class="hills">{scene_b}</g>
 <g class="hills">{"".join(lamps)}<rect x="0" y="{G}" width="1600" height="{1000-G}" style="fill:var(--h3)"/><rect x="0" y="{G}" width="1600" height="6" fill="#fff" opacity=".12"/></g>
 <g class="float">{"".join(fl)}</g>
</svg>'''
SCENE=svg
