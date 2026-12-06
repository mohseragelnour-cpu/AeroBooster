import math
K=6.2; CX,CY=430,395   # px per mm, centre
def c(r,fill,stroke="#333",sw=1.2,extra=""): return f'<circle cx="{CX}" cy="{CY}" r="{r*K:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def pt(r,a): return CX+r*K*math.cos(math.radians(a)), CY-r*K*math.sin(math.radians(a))
def arc(r0,r1,a0,a1,fill,stroke="#333"):
    p=[pt(r1,a0),pt(r1,a1),pt(r0,a1),pt(r0,a0)]
    big=1 if a1-a0>180 else 0
    return (f'<path d="M{p[0][0]:.1f},{p[0][1]:.1f} A{r1*K:.1f},{r1*K:.1f} 0 {big} 0 {p[1][0]:.1f},{p[1][1]:.1f} '
            f'L{p[2][0]:.1f},{p[2][1]:.1f} A{r0*K:.1f},{r0*K:.1f} 0 {big} 1 {p[3][0]:.1f},{p[3][1]:.1f} Z" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
g=[]
# rays from mirror below (sunlight reflected upward, converging)
for i,a in enumerate(range(-135,-40,12)):
    x0,y0=pt(56,a); x1,y1=pt(35.5,a)
    g.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#f2a900" stroke-width="2.2" marker-end="url(#ar)"/>')
# top cap (insulated, reflective lining), above glass, rotates with mirror
g.append(arc(38,52,25,155,"url(#ins)"))
g.append(arc(37,38,25,155,"#cfd6dc"))
# glass envelope 70 x 2.5
g.append(c(35,"#d7eef9","#4a90b8",1.5)); g.append(c(32.5,"#f5fbff","#4a90b8",1.2))
# spacer ring (alumina) - lugs, drawn hatched
for a in (90,210,330):
    g.append(arc(21.2,32.5,a-9,a+9,"url(#hat)","#8a6d3b"))
# absorber 42.4 x 2.6 black chrome
g.append(c(21.2,"#1b1b1b","#000",1)); g.append(c(18.6,"#f4c26b","#7a5a14",0.8))  # inner: oil (annulus)
# displacer 33.7 x 1.6 sealed
g.append(c(16.85,"#9aa3ab","#444",1)); g.append(c(15.25,"#ffffff","#444",0.8))
# helical wire 1.6 mm in the annulus (section cuts it at two points shown)
for a in (35,215):
    x,y=pt(17.725,a); g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{0.8*K:.1f}" fill="#555" stroke="#222" stroke-width="0.6"/>')
# dimension: annulus zoom box
body="".join(g)
# labels: (anchor point, text y, en, ar)
labs=[(pt(45,90),110,"Insulated top cap with reflective lining (turns with the mirror)","غطاء علوي معزول ببطانة عاكسة (يدور مع المرآة)"),
      (pt(34,40),190,"Borosilicate glass tube 70 × 2.5 mm (air-filled)","أنبوب زجاج بوروسيليكات 70 × 2.5 مم (مملوء بالهواء)"),
      (pt(27,330),270,"Alumina spacer ring, about every 383 mm","حلقة مباعدة من الألومينا كل 383 مم تقريباً"),
      (pt(20,62),350,"Absorber DN32, 42.4 × 2.6 mm, black chrome","أنبوب ماص DN32، 42.4 × 2.6 مم، كروم أسود"),
      (pt(17.725,10),510,"Hot oil flows in a 1.75 mm annulus","الزيت الساخن يجري في فجوة حلقية 1.75 مم"),
      (pt(17.725,35),430,"1.6 mm helical steel wire (swirl)","سلك فولاذي حلزوني 1.6 مم (لإحداث دوامة)"),
      (pt(12,-20),590,"Sealed DN25 displacer 33.7 × 1.6 mm (empty, no flow)","أنبوب إزاحة DN25 مغلق 33.7 × 1.6 مم (فارغ، بلا تدفق)"),
      (pt(50,-100),690,"Sunlight reflected up from the mirror","أشعة الشمس المنعكسة من المرآة إلى الأعلى")]
lab=""
for (x,y),ty,en,ar in labs:
    hx=900
    lab+=f'<polyline points="{x:.1f},{y:.1f} {hx-30},{ty} {hx},{ty}" fill="none" stroke="#333" stroke-width="0.8"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#c0392b"/>'
    lab+=f'<text x="{hx+8}" y="{ty-4}" class="en">{en}</text><text x="1375" y="{ty+16}" direction="rtl" class="ar">{ar}</text>'
# scale bar 10 mm
sb=f'<line x1="70" y1="760" x2="{70+10*K:.1f}" y2="760" stroke="#222" stroke-width="3"/><text x="70" y="750" class="n">10 mm</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="820" viewBox="0 0 1400 820">
<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#f2a900"/></marker>
<pattern id="hat" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#efe3c8"/><line x1="0" y1="0" x2="0" y2="6" stroke="#8a6d3b" stroke-width="1.2"/></pattern>
<pattern id="ins" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#e9e3d2"/><circle cx="4" cy="4" r="1.3" fill="#b8ad8e"/></pattern></defs>
<style>.en{{font:13.5px DejaVu Sans}} .ar{{font:14.5px 'Noto Naskh Arabic'}} .t{{font:bold 20px DejaVu Sans;fill:#1f4e79}} .ta{{font:bold 20px 'Noto Naskh Arabic';fill:#1f4e79}} .n{{font:11px DejaVu Sans;fill:#555}}</style>
<rect width="1400" height="820" fill="#fbfcfd"/>
<text x="30" y="38" class="t">AeroBooster Rev B — fixed receiver, cross-section (true scale)</text>
<text x="1370" y="66" direction="rtl" class="ta">المستقبل الثابت للمجمّع المتتبع — مقطع عرضي (بمقياس حقيقي)</text>
{body}{lab}{sb}
<text x="30" y="790" class="n">Schematic drawn by computer from drawing TR-04 (not an AI image, not a photograph). Radial dimensions to scale; spacer lugs and wire positions indicative.</text>
<text x="1370" y="808" direction="rtl" class="ar" style="font-size:12px;fill:#555">رسم تخطيطي حاسوبي من اللوحة TR-04، وليس صورة ذكاء اصطناعي ولا صورة فوتوغرافية. الأبعاد القطرية بمقياس حقيقي.</text>
</svg>'''
open('AeroBooster_RevB_Receiver_Section.svg','w').write(svg)
