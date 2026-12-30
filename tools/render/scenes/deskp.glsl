/* a stylised person built from soft shapes, in the look this chapter already uses. Units: head about 1 high, eyes at y 0. */
vec2 eyes(vec3 p,vec2 g,float s){vec2 d=vec2(1e3,0.);vec3 q=p;q.x=abs(q.x)-.185;q-=vec3(0,0,.405);d=vec2(el(q,vec3(.105,.105*s,.07)),21.);
 vec3 e=vec3(sign(p.x)*.185+g.x,g.y,.452);d=U(d,vec2(el(p-e,vec3(.060,.064,.028)),22.));d=U(d,vec2(el(p-e-vec3(0,0,.018),vec3(.034,.036,.016)),23.));d=U(d,vec2(length(p-e-vec3(-.018,.022,.034))-.011,24.));return d;}
/* Image 01: Mohini holds a cell and looks at a glowing lamp, a coil lifting clips and a warm wire on the table */
const vec3 LC=vec3(0);const float TY=-1.45;
float glass(vec3 p){vec3 l=p-vec3(-1.30,TY+.80,.35);return abs(smin(length(l)-.31,cy(l+vec3(0,.33,0),.13,.13,.03),.16))-.006;}
float liq(vec3 p){return 1e3;}
vec3 M(vec3 p){vec3 q=p-vec3(-3.45,.66,-.55);q.xz=rot(.46)*q.xz;q/=1.12;return q;}
float skinf(vec3 q){vec3 h=q;h.yz=rot(-.06)*h.yz;float d=el(h-vec3(0,.02,0),vec3(.50,.56,.47));d=smin(d,el(h-vec3(0,-.25,.09),vec3(.33,.30,.33)),.18);
 d=smin(d,length(vec3(abs(h.x)-.24,h.y+.16,h.z-.30))-.13,.12);d=smin(d,el(h-vec3(0,-.10,.475),vec3(.052,.058,.055)),.05);d=smin(d,el(vec3(abs(h.x)-.49,h.y+.05,h.z+.02),vec3(.06,.11,.08)),.03);
 d=smin(d,cap(q,vec3(0,-.45,-.02),vec3(0,-.80,-.05),.145,.16),.06);return d;}
float hairf(vec3 q){vec3 h=q;h.yz=rot(-.06)*h.yz;float d=el(h-vec3(0,.12,-.07),vec3(.56,.55,.50));
 float line=.22+.13*cos(h.x*3.2);float face=max(-(h.z-.02-.9*(h.y-line)),0.);d=smax(d,min(h.z-.10+1.1*(line-h.y)*step(0.,1.),1e3),.05);
 float part=abs(h.x)-.008;d=max(d,-max(part,-(h.y-.35)));d+=.006*sin(atan(h.x,h.y+.1)*70.)*smoothstep(.0,.2,h.y+.3);return d;}
vec2 map(vec3 p){vec2 d=vec2(p.y-TY,1.);float w=p.z+3.4;d=U(d,vec2(w,2.));
 float pn=abs(mod(p.x+.3+1.7,3.4)-1.7);vec2 pr=abs(vec2(pn,p.y-1.4))-vec2(1.42,1.65);float fr=abs(max(pr.x,pr.y))-.03;d=U(d,vec2(max(fr,abs(w)-.05),3.));d=U(d,vec2(rb(vec3(p.x,p.y+.62,w),vec3(12.,.10,.10),.03),5.));
 d=U(d,vec2(rb(p-vec3(.72,TY,.45),vec3(2.95,.02,1.2),.01),4.));vec3 mq=p-vec3(.72,TY,.45);vec2 mm=abs(mq.xz)-vec2(2.91,1.16);d=U(d,vec2(max(rb(mq,vec3(2.95,.026,1.2),.01),-max(mm.x,mm.y)),3.));
 /* lamp on its holder, with a cell */
 vec3 l=p-vec3(-1.30,TY,.35);d=U(d,vec2(rb(l-vec3(0,.07,0),vec3(.62,.07,.42),.03),5.));d=U(d,vec2(rb(l-vec3(0,.18,0),vec3(.33,.05,.2),.03),6.));d=U(d,vec2(cy(l-vec3(0,.31,0),.17,.10,.02),3.));
 float fx=clamp(l.x,-.09,.09);d=U(d,vec2(cap(vec3(abs(l.x),l.yz),vec3(.035,.40,0),vec3(.09,.80,0),.010,.010),7.));d=U(d,vec2(length(vec3(l.x-fx,l.y-.80-.022*sin(l.x*105.),l.z-.022*cos(l.x*105.)))*.6-.007,8.));
 d=U(d,vec2(length(vec3(abs(l.x)-.26,l.y-.25,l.z-.07))-.045,7.));
 /* coil on an iron nail, on a stand, lifting clips */
 vec3 c=p-vec3(.38,TY,.25);d=U(d,vec2(rb(c-vec3(0,.07,0),vec3(.95,.07,.42),.03),5.));vec3 ca=vec3(abs(c.x)-.62,c.y,c.z);d=U(d,vec2(cap(ca,vec3(0,.1,0),vec3(0,1.12,0),.035,.035),3.));
 vec3 n=c-vec3(0,1.12,0);d=U(d,vec2(max(length(n.yz)-.07,abs(n.x)-.88),9.));d=U(d,vec2(max(length(n.yz)-.15,abs(n.x-.88)-.03),9.));
 float cx=clamp(round(n.x/.075),-6.,6.)*.075;d=U(d,vec2(length(vec2(length(n.yz)-.125,n.x-cx))-.036,10.));
 {float e=1e3;for(int i=0;i<4;i++){float s=i<2?-1.:1.,j=float(i-(i/2)*2);vec3 k=n-vec3(s*(.80+.05*j)-.0,-.27-.30*j,.02*j);k.xy=rot(s*.10*(1.-j*1.7))*k.xy;k.xz=rot(.5+float(i))*k.xz;if(ON<.5){k=c-vec3(s*(.22+.24*j),.165,.22-.10*j);k.xz=rot(.6+1.3*float(i))*k.xz;k=k.xzy;}vec2 g=abs(k.xy)-vec2(.022,.15);float a=length(vec2(length(max(g,0.))+min(max(g.x,g.y),0.)-.045,k.z))-.014;vec2 g2=abs(k.xy+vec2(0,.03))-vec2(.004,.09);a=min(a,length(vec2(length(max(g2,0.))+min(max(g2.x,g2.y),0.)-.030,k.z-.02))-.012);e=min(e,a);}d=U(d,vec2(e,7.));}
 /* two clips still on the table */
 /* warm wire between two posts */
 vec3 r=p-vec3(2.27,TY,.45);d=U(d,vec2(rb(r-vec3(0,.07,0),vec3(.85,.07,.42),.03),5.));vec3 ra=vec3(abs(r.x)-.62,r.y,r.z);d=U(d,vec2(cap(ra,vec3(0,.1,0),vec3(0,.72,0),.05,.05),3.));d=U(d,vec2(length(ra-vec3(0,.76,0))-.085,3.));
 float hx=clamp(r.x,-.6,.6);d=U(d,vec2((length(vec2(length(vec2(r.y-.60,r.z))-.075,0.))*1.+0.)*.0+length(vec3(r.x-hx,r.y-.60-.075*sin(r.x*52.),r.z-.075*cos(r.x*52.)))*.26-.0052,12.));
 /* Mohini */
 vec3 q=M(p);float bs=length(q-vec3(0,-.6,0))-1.75;if(bs>.25){d=U(d,vec2(bs*1.0,20.));return d;}
 vec2 m=vec2(skinf(q),20.);m=U(m,eyes(q-vec3(0,.0,.0),vec2(.028,-.022),1.));
 {vec3 a=vec3(abs(q.x)-.185,q.y-.165-.03*cos((abs(q.x)-.185)*9.),q.z-.455+abs(q.x)*.12);m=U(m,vec2(el(a,vec3(.105,.020,.03)),25.));}
 {vec3 a=q-vec3(0,-.235,0);float sk=skinf(q);float cv=abs(a.y-1.9*a.x*a.x+.02)-.013;m=U(m,vec2(max(max(cv,abs(a.x)-.135),max(abs(sk)-.012,-q.z))*.8,26.));}
 m=U(m,vec2(hairf(q),25.));
 /* two plaits with ribbons */
 {vec3 a=vec3(abs(q.x)-.50,q.y,q.z+.02);float t=clamp((-.12-a.y)/1.05,0.,1.);float k=a.y*17.;vec3 b=vec3(a.x-.06*t,a.y-clamp(a.y,-1.15,-.12),a.z-.16*t);float rr=mix(.105,.075,t)*(1.+.16*abs(sin(k*.5)));float pl=(length(vec3(abs(b.x)-.030*abs(cos(k*.5)),b.y,b.z))-rr)*.75;m=U(m,vec2(pl,25.));
  m=U(m,vec2(tor(a-vec3(.06,-1.15,.16),.075,.030),27.));m=U(m,vec2(el(vec3(abs(a.x-.06)-.09,a.y+1.17,a.z-.19),vec3(.09,.055,.035)),27.));m=U(m,vec2(el(a-vec3(.06,-1.28,.16),vec3(.06,.11,.06)),25.));}
 /* shirt, pinafore and arms */
 {float t=smin(el(q-vec3(0,-1.55,-.05),vec3(.56,.80,.36)),el(vec3(abs(q.x)-.42,q.y+1.02,q.z+.05),vec3(.27,.20,.24)),.22);m=U(m,vec2(t,28.));
  float pf=max(el(q-vec3(0,-1.60,-.05),vec3(.585,.83,.395)),-(length(vec2(q.x*1.05,q.y+.74))-.30));{float st=max(el(q-vec3(0,-1.55,-.05),vec3(.60,.86,.40)),abs(abs(q.x)-.30)-.065);pf=min(pf,max(st,-(q.y+1.75)));}pf=max(pf,abs(q.x)-.52);m=U(m,vec2(pf,29.));
  vec3 a=vec3(abs(q.x),q.yz);m=U(m,vec2(smax(el(a-vec3(.115,-.80,.10),vec3(.15,.075,.17)),-(length(a.xz-vec2(0,.02))-.10),.03),28.));
  m=U(m,vec2(length(q-vec3(0,-1.20,.355))-.03,3.));}
 /* the arm nearest us comes forward, open hand under the cell */
 {vec3 s=vec3(.52,-1.06,0),e=vec3(.74,-1.52,.38),h=vec3(.70,-1.12,.86);m=U(m,vec2(smin(cap(q,s,e,.17,.15),cap(q,s,s+vec3(-.1,.05,0),.17,.15),.1),28.));float a=cap(q,e,h,.105,.075);vec3 k=q-h-vec3(0,.05,.05);
  a=smin(a,el(k,vec3(.13,.055,.15)),.05);for(int i=0;i<4;i++){float x=-.09+.06*float(i);a=smin(a,cap(k,vec3(x,.0,.10),vec3(x*1.15,.055,.25),.034,.028),.02);}a=smin(a,cap(k,vec3(-.10,.0,.0),vec3(-.20,.09,.09),.038,.030),.03);m=U(m,vec2(a,20.));}
 {vec3 s=vec3(-.52,-1.06,0),e=vec3(-.70,-1.62,.10);m=U(m,vec2(cap(q,s,e,.17,.15),28.));}
 m.x*=1.12*.86;d=U(d,m);return d;}
Mt mat(float m,vec3 p){
 if(m<1.5)return mk(wood(p*vec3(1,1,.8),vec3(.22,.075,.018),vec3(.40,.165,.05)),.7,.12);if(m<2.5)return mk(vec3(.012,.12,.07),.25,.3);if(m<3.5)return metal(vec3(1.,.70,.28),.14);if(m<4.5)return mk(vec3(.006,.095,.052),.12,.5);
 if(m<5.5)return mk(wood(p*vec3(1.4,2.,2.),vec3(.26,.09,.025),vec3(.42,.17,.055)),.7,.1);if(m<6.5)return mk(vec3(.035,.035,.04),1.,.08);if(m<7.5)return metal(vec3(.80,.81,.83),.12);
 if(m<8.5){Mt t=metal(vec3(.7,.6,.45),.2);t.e=vec3(1.,.62,.22)*34.*ON;return t;}if(m<9.5)return metal(vec3(.50,.52,.55),.22);if(m<10.5)return mk(vec3(.80,.40,.012),1.,.12);
 if(m<12.5){Mt t=metal(vec3(.62,.60,.58),.2);t.e=vec3(1.,.20,.03)*5.5*ON;return t;}
 if(m<20.5){vec3 q=M(p);float bl=exp(-14.*dot(vec2(abs(q.x)-.27,q.y+.17),vec2(abs(q.x)-.27,q.y+.17)));return mk(mix(vec3(.47,.225,.115),vec3(.56,.19,.115),bl*.6),.35,.35);}
 if(m<21.5)return mk(vec3(.86,.86,.84),.8,.06);if(m<22.5)return mk(vec3(.10,.035,.012),1.,.05);if(m<23.5)return mk(vec3(.006),1.,.05);if(m<24.5){Mt t=mk(vec3(.9),0.,.1);t.e=vec3(1.2);return t;}
 if(m<25.5)return mk(vec3(.016,.009,.007),.9,.28);if(m<26.5)return mk(vec3(.33,.06,.045),.4,.3);if(m<27.5)return mk(vec3(.62,.015,.03),.5,.3);if(m<28.5)return mk(vec3(.56,.74,.85),.15,.5);return mk(vec3(.018,.075,.30),.2,.45);}
