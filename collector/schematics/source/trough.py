import math
t=math.radians(15.6); az=math.radians(38); el=math.radians(40)
ca,sa,ce,se=math.cos(az),math.sin(az),math.cos(el),math.sin(el)
A=(math.cos(t),0,math.sin(t)); N=(-math.sin(t),0,math.cos(t)); E=(0,1,0)
def C(s): return (s*math.cos(t), 0, 1050+(s+1125)*math.sin(t))
PHI=math.radians(-30)
E2=tuple(E[i]*math.cos(PHI)+N[i]*math.sin(PHI) for i in range(3)); N2=tuple(-E[i]*math.sin(PHI)+N[i]*math.cos(PHI) for i in range(3))
def P(s,u,v): c=C(s); return tuple(c[i]+u*E2[i]+v*N2[i] for i in range(3))
def proj(p):
    x,y,z=p
    X= x*ca + y*sa
    Y0=-x*sa + y*ca
    Yscr= -(z*ce - Y0*se)
    depth= -(Y0*ce + z*se)   # larger = farther from viewer
    return X,Yscr,depth
S=0.2; OX=700; OY=600
def scr(p):
    X,Y,d=proj(p); return OX+X*S, OY+Y*S, d
polys=[]
def poly(pts,fill,stroke="none",sw=0.6,op=1,depth_bias=0):
    sp=[scr(p) for p in pts]; d=sum(q[2] for q in sp)/len(sp)+depth_bias
    polys.append((d,'<polygon points="%s" fill="%s" stroke="%s" stroke-width="%.1f" opacity="%.2f"/>'%(" ".join("%.1f,%.1f"%(q[0],q[1]) for q in sp),fill,stroke,sw,op)))
def line(pts,stroke,sw,depth_bias=0,dash=""):
    sp=[scr(p) for p in pts]; d=sum(q[2] for q in sp)/len(sp)+depth_bias
    polys.append((d,'<polyline points="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" %s/>'%(" ".join("%.1f,%.1f"%(q[0],q[1]) for q in sp),stroke,sw,('stroke-dasharray="%s"'%dash) if dash else "")))
def segline(pts,stroke,sw,depth_bias=0,dash=""):
    for i in range(len(pts)-1): line([pts[i],pts[i+1]],stroke,sw,depth_bias,dash)
def lerp(a,b,n): return [tuple(a[k]+(b[k]-a[k])*i/n for k in range(3)) for i in range(n+1)]
def box(c,dx,dy,dz,fill,dirs=None):
    # axis-aligned box: c = base centre (x,y,z)
    x,y,z=c; X=[x-dx/2,x+dx/2]; Y=[y-dy/2,y+dy/2]; Z=[z,z+dz]
    faces=[[(X[0],Y[0],Z[1]),(X[1],Y[0],Z[1]),(X[1],Y[1],Z[1]),(X[0],Y[1],Z[1])],
           [(X[0],Y[0],Z[0]),(X[1],Y[0],Z[0]),(X[1],Y[0],Z[1]),(X[0],Y[0],Z[1])],
           [(X[0],Y[0],Z[0]),(X[0],Y[1],Z[0]),(X[0],Y[1],Z[1]),(X[0],Y[0],Z[1])],
           [(X[1],Y[0],Z[0]),(X[1],Y[1],Z[0]),(X[1],Y[1],Z[1]),(X[1],Y[0],Z[1])],
           [(X[0],Y[1],Z[0]),(X[1],Y[1],Z[0]),(X[1],Y[1],Z[1]),(X[0],Y[1],Z[1])]]
    shades=[fill[0],fill[1],fill[1],fill[2],fill[2]]
    for f,sh in zip(faces,shades): poly(f,sh,"#444",0.5)
# ground
g=[(-2200,-1700,0),(2300,-1700,0),(2300,1700,0),(-2200,1700,0)]
sp=[scr(p) for p in g]
ground='<polygon points="%s" fill="#eef0e6" stroke="#cfd3c4"/>'%" ".join("%.1f,%.1f"%(q[0],q[1]) for q in sp)
# posts & footings
for s,lab in ((-1125,'S'),(1125,'N')):
    c=C(s); h=c[2]
    box((c[0],0,-1),500,500,60,["#d9d9d2","#c4c4bc","#b0b0a8"])
    box((c[0],0,59),100,100,h-160,["#9aa3ab","#8a939b","#79828a"])
    # cradle plate
    box((c[0],0,h-260),180,260,20,["#7d868e","#6d767e","#5d666e"])
# mirror surface strips
U=[-800+i*1600/24 for i in range(25)]
Ssec=[-950+i*1900/10 for i in range(11)]
L=(0.3,-0.5,0.8)
for j in range(len(Ssec)-1):
    for i in range(len(U)-1):
        u0,u1=U[i],U[i+1]
        v0,v1=u0*u0/1600-400,u1*u1/1600-400
        pts=[P(Ssec[j],u0,v0),P(Ssec[j],u1,v1),P(Ssec[j+1],u1,v1),P(Ssec[j+1],u0,v0)]
        # surface normal (inner) in local: (-du/dv slope) -> n_local = (-u/800, 1) normalized
        um=(u0+u1)/2; nl=(-um/800,1); m=math.hypot(*nl); nl=(nl[0]/m,nl[1]/m)
        n=tuple(nl[0]*E2[k]+nl[1]*N2[k] for k in range(3))
        b=0.55+0.45*max(0,sum(n[k]*L[k] for k in range(3)))
        r,gg,bb=int(170*b+40),int(195*b+40),int(215*b+35)
        poly(pts,"#%02x%02x%02x"%(min(r,255),min(gg,255),min(bb,255)),"#9fb3c4",0.3,depth_bias=0)
# rim edges
for s in (-950,950):
    line([P(s,u,u*u/1600-400) for u in U],"#56626e",2.2,depth_bias=-5)
for u in (-800,800):
    line([P(-950,u,0),P(950,u,0)],"#56626e",2.2,depth_bias=-5)
# drums (rings) at mirror ends
for s in (-1000,1000):
    pts=[P(s,200*math.cos(a),200*math.sin(a)) for a in [i*2*math.pi/48 for i in range(49)]]
    segline(pts,"#3d4650",7,depth_bias=-5)
    # spokes to rim/vertex
    line([P(s,-800,0),P(s,-200,0)],"#3d4650",3,depth_bias=-30)
    line([P(s,800,0),P(s,200,0)],"#3d4650",3,depth_bias=-30)
    line([P(s,0,-200),P(s,0,-400)],"#3d4650",3,depth_bias=-30)
    # rollers (bottom +-40deg) and keeper (top)
    for a in (math.radians(-90-40),math.radians(-90+40),math.radians(90)):
        c=P(s,236*math.cos(a),236*math.sin(a))
        x,y,d=scr(c); polys.append((d-6,'<circle cx="%.1f" cy="%.1f" r="7" fill="#f0c95a" stroke="#6b5a1d" stroke-width="1"/>'%(x,y)))
# receiver: glass + absorber, fixed, beyond ends
r0,r1=P(-1250,0,0),P(1250,0,0)
segline(lerp(r0,r1,40),"#bfe3f5",9,depth_bias=-8); segline(lerp(r0,r1,40),"#1d1d1d",4.5,depth_bias=-9)
# top cap above glass
segline(lerp(P(-950,0,58),P(950,0,58),30),"#b9c0c6",8,depth_bias=-10); segline(lerp(P(-950,0,66),P(950,0,66),30),"#7f888f",2,depth_bias=-11)
# chain on south drum + motor
pts=[P(-1040,212*math.cos(a),212*math.sin(a)) for a in [math.radians(-200+i*5) for i in range(45)]]
segline(pts,"#222",3,depth_bias=-6)
mc=P(-1100,330,-250); box((mc[0],mc[1],mc[2]-60),140,120,120,["#7fa7cf","#6c93ba","#5a80a6"])
# pipes to kitchen (insulated)
k=(2600,0,0)
line([r1,(r1[0]+300,0,r1[2]),(r1[0]+300,0,900),(2250,900,900)],"#c9b98a",8)
line([r0,(r0[0]-200,0,r0[2]),(r0[0]-200,0,700),(-1500,900,700),(2250,900,700)],"#c9b98a",8)
# kitchen wall stub
box((2400,1150,0),300,800,1500,["#e5dccb","#d9cfbb","#cbbfa8"])
# small PV + controller on S post
cS=C(-1125)
poly([(cS[0]-300,-350,cS[2]+300),(cS[0]+150,-350,cS[2]+300),(cS[0]+150,-350,cS[2]+650),(cS[0]-300,-350,cS[2]+650)],"#2b4a7a","#1a2a44",1,depth_bias=-500)
box((cS[0]-100,-120,cS[2]-700),200,90,260,["#cfd3d6","#bfc3c6","#aeb2b5"])
line([(cS[0]-75,-350,0),(cS[0]-75,-350,cS[2]+300)],"#6d767e",3,depth_bias=-400)
polys.sort(key=lambda q:-q[0])
body=ground+"".join(q[1] for q in polys)
def L2(p): x,y,d=scr(p); return x,y
labs=[(P(0,-560,-200),'L',150,"Deep parabolic mirror, 1.6 × 1.9 m, rim 90°","مرآة قطع مكافئ عميقة 1.6 × 1.9 م"),
      (P(-500,0,0),'L',240,"Fixed receiver on the focal line; the mirror turns around it","مستقبل ثابت على خط البؤرة، والمرآة تدور حوله"),
      ((cS[0]-80,-350,cS[2]+480),'L',330,"PV panel + controller (24 V, battery)","لوح شمسي ومتحكم 24 فولت مع بطارية"),
      (mc,'L',430,"Chain + 24 V self-locking worm motor (south drum)","جنزير ومحرك دودي 24 فولت ذاتي القفل"),
      (P(-1125,0,-600),'L',560,"Short SOUTH post","القائم الجنوبي القصير"),
      (P(300,0,58),'R',120,"Insulated top cap (turns with the mirror)","غطاء علوي معزول يدور مع المرآة"),
      (P(1000,0,200),'R',210,"Ø400 drum on rollers + keeper roller","أسطوانة Ø400 على بكرتين + بكرة علوية"),
      ((C(1125)[0],0,900),'R',330,"Tall NORTH post: axis tilted at the site latitude","القائم الشمالي الطويل: المحور مائل بزاوية خط العرض"),
      ((2400,900,900),'R',470,"Insulated oil pipes to the heat store","أنابيب زيت معزولة إلى المخزن الحراري")]
lab=""
for p,side,ty,en,ar in labs:
    x,y=L2(p)
    if side=='L': tx,anc,hx=24,"start",360
    else: tx,anc,hx=1376,"end",1040
    lab+='<polyline points="%.1f,%.1f %d,%d" fill="none" stroke="#333" stroke-width="0.8"/><circle cx="%.1f" cy="%.1f" r="2.4" fill="#c0392b"/>'%(x,y,hx,ty,x,y)
    lab+='<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#333" stroke-width="0.8"/>'%(hx,ty,tx if side=='L' else tx,ty)
    lab+='<text x="%d" y="%d" text-anchor="%s" class="en">%s</text><text x="%d" y="%d" text-anchor="%s" class="ar">%s</text>'%(tx,ty-5,anc,en,tx,ty+15,anc,ar)
# N arrow along axis
a0=L2((-1900,0,0)); a1=L2((-1400,0,0))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="820" viewBox="0 0 1400 820">
<style>.en{{font:13px DejaVu Sans}} .ar{{font:14px 'Noto Naskh Arabic'}} .t{{font:bold 20px DejaVu Sans;fill:#1f4e79}} .ta{{font:bold 20px 'Noto Naskh Arabic';fill:#1f4e79}} .n{{font:11px DejaVu Sans;fill:#555}}</style>
<rect width="1400" height="820" fill="#fbfcfd"/>
<text x="30" y="38" class="t">AeroBooster Rev B — tracked parabolic trough on a polar axis (one trough)</text>
<text x="1370" y="66" text-anchor="start" direction="rtl" class="ta">المجمّع الحوضي المكافئ المتتبع على محور قطبي (حوض واحد)</text>
{body}{lab}
<text x="30" y="790" class="n">Schematic drawn by computer from drawings TR-01, TR-04 and TR-05 (not an AI image, not a photograph). Mid-morning position shown; tilt shown for latitude 15.6°. Not to exact scale.</text>
<text x="1370" y="808" text-anchor="start" direction="rtl" class="ar" style="font-size:12px;fill:#555">رسم تخطيطي حاسوبي من اللوحات TR-01 وTR-04 وTR-05، وليس صورة ذكاء اصطناعي ولا صورة فوتوغرافية. الوضع في منتصف الصباح.</text>
</svg>'''
open('AeroBooster_RevB_Trough_Schematic_3D.svg','w').write(svg)
