/* Image 04/05 portraits. VOLTA defined: Alessandro Volta; otherwise Luigi Galvani. Stylised, after the well-known portraits. */
const vec3 LC=vec3(0);float glass(vec3 p){return 1e3;}float liq(vec3 p){return 1e3;}
vec3 M(vec3 p){vec3 q=p;q.xz=rot(TURN)*q.xz;return q;}
float headf(vec3 h){float d=el(h-vec3(0,.10,0),vec3(.47,.53,.48));d=smin(d,el(h-vec3(0,-.27,.07),vec3(.33,.36,.35)),.20);
 d=smin(d,el(vec3(abs(h.x)-.22,h.y+.14,h.z-.32),vec3(.13,.10,.11)),.10);d=smin(d,el(h-vec3(0,-.55,.27),vec3(.13,.09,.12)),.12);
 d=smin(d,el(vec3(abs(h.x)-.19,h.y-.15,h.z-.40),vec3(.15,.045,.06)),.07);
 d=smin(d,cap(h,vec3(0,.10,.44),vec3(0,-.13,.565),.045,.066),.05);d=smin(d,el(vec3(abs(h.x)-.055,h.y+.145,h.z-.50),vec3(.045,.04,.05)),.03);
 d=smin(d,el(vec3(abs(h.x)-.475,h.y+.04,h.z+.02),vec3(.055,.13,.09)),.03);d=smin(d,cap(h,vec3(0,-.5,-.05),vec3(0,-1.0,-.08),.19,.22),.07);
 d=smax(d,-(el(vec3(abs(h.x)-.185,h.y-.02,h.z-.47),vec3(.105,.062,.09))),.05);return d;}
vec2 map(vec3 p){vec2 d=vec2(p.z+1.9,2.);vec3 q=M(p);vec2 m=vec2(headf(q),20.);
 {vec3 e=vec3(abs(q.x)-.185,q.y-.015,q.z-.375);m=U(m,vec2(length(e)-.098,21.));vec3 g=vec3(q.x-sign(q.x)*.185-.012,q.y-.012,q.z-.375);m=U(m,vec2(max(length(g)-.102,length(g.xy)-.047),22.));m=U(m,vec2(max(length(g)-.104,length(g.xy)-.024),23.));m=U(m,vec2(length(g-vec3(-.02,.022,.100))-.010,24.));
  /* lids */ float li=max(length(e)-.112,-(e.y-.056+e.z*.05));li=max(li,-(length(e)-.099));m=U(m,vec2(li,20.));}
 {vec3 a=vec3(abs(q.x)-.20,q.y-.185-.035*cos((abs(q.x)-.18)*8.),q.z-.465+abs(q.x)*.16);m=U(m,vec2(el(a,vec3(.125,BROW,.035)),25.));}
 {float sk=headf(q);float y=q.y+.335;float cv=abs(y-.55*q.x*q.x)-.010;m=U(m,vec2(max(max(cv,abs(q.x)-.135),max(abs(sk)-.008,-q.z))*.8,27.));float lp=el(q-vec3(0,-.375,.405),vec3(.095,.022,.045));m=U(m,vec2(lp,26.));lp=el(vec3(abs(q.x)-.04,q.y+.312,q.z-.415),vec3(.07,.018,.04));m=U(m,vec2(lp,26.));}
#ifdef VOLTA
 /* short, combed-forward grey hair, thin on top, with side whiskers */
 {vec3 h=q;float c=el(h-vec3(0,.16,-.07),vec3(.53,.53,.50));float ln=.30+.04*sin(h.x*13.)+.03*sin(h.x*29.);c=smax(c,h.z-.05-.85*(h.y-ln),.05);float l=1e3;for(int i=0;i<15;i++){float a=float(i)*.449,r=h1(float(i)*3.7);vec3 k=vec3(.44*sin(a),.40+.17*r-.18*step(.0,-cos(a)),.40*cos(a)-.08);if(k.z>.12)k.y=max(k.y,.46);k=h-k;k.xy=rot(r*2.-1.)*k.xy;l=smin(l,el(k,vec3(.15,.075,.13)),.05);}
  c=smin(c,l,.07);c=smin(c,el(vec3(abs(h.x)-.450,h.y-.02,h.z-.09),vec3(.040,.24,.075)),.10);c+=.010*sin(h.x*42.+h.y*18.)*sin(h.z*31.);m=U(m,vec2(c*.85,30.));}
#else
 /* powdered wig: brushed back from the forehead, two rolls over each ear, tied behind */
 {vec3 h=q;float c=el(h-vec3(0,.24,-.12),vec3(.55,.56,.52));c=smax(c,h.z-.10-.95*(h.y-.30),.09);c+=.012*sin(h.x*34.);m=U(m,vec2(c*.9,30.));
  vec3 a=vec3(abs(h.x)-.52,h.y,h.z+.06);float r=1e3;for(int i=0;i<2;i++){vec3 k=a-vec3(.02,-.02-.235*float(i),0);float cy_=length(vec3(k.xy,k.z-clamp(k.z,-.14,.14)))-.130-.005*sin(k.z*70.+k.y*20.);r=smin(r,cy_,.03);}m=U(m,vec2(r*.85,30.));m=U(m,vec2(cap(h,vec3(0,-.1,-.50),vec3(0,-.9,-.62),.17,.10),30.));m=U(m,vec2(el(h-vec3(0,-.42,-.62),vec3(.34,.12,.08)),31.));}
#endif
 /* coat, waistcoat, collar and cravat */
 {vec3 a=vec3(abs(q.x),q.yz);float t=smin(el(q-vec3(0,-1.75,-.10),vec3(.86,.92,.50)),el(a-vec3(.66,-1.22,-.10),vec3(.40,.30,.34)),.30);float wd_=.36+(q.y+1.0)*.26;m=U(m,vec2(smax(t-.02,(wd_-a.x-max(-(q.z),0.)*9.)*.85,.02),32.));m=U(m,vec2(t+.030,33.));
  vec3 lp=a-vec3(.33,-1.22,.40);lp.xy=rot(.46)*lp.xy;lp.yz=rot(-.22)*lp.yz;m=U(m,vec2(rb(lp,vec3(.13,.40,.035),.03),32.));
  float col=max(abs(length((q-vec3(0,0,-.06)).xz)-.33-(q.y+.95)*.12)-.03,abs(q.y+.86)-.20);col=max(col,-(q.z-.26+a.x*.2)*-1.);m=U(m,vec2(col*.85,32.));
  vec3 cr=q-vec3(0,-.80,-.02);m=U(m,vec2(max(length(cr.xz)-.285-.02*sin(cr.y*46.),abs(cr.y)-.15)*.8,28.));
  float j=el(q-vec3(0,-1.00,.34),vec3(.15,.16,.12));j=smin(j,el(q-vec3(.02,-1.24,.39),vec3(.17,.20,.09)),.05);j+=.016*sin(q.y*38.+sin(q.x*22.));m=U(m,vec2(j*.8,28.));
  float by=clamp(round((q.y+1.48)/.2),-2.,0.)*.2;m=U(m,vec2(length(q-vec3(0,-1.48+by,.415+.02*by))-.034,3.));}
 return U(d,m);}
Mt mat(float m,vec3 p){if(m<2.5)return mk(WALL*(.75+.5*vn(p*1.3+4.)),.0,.4);if(m<3.5)return metal(vec3(1.,.70,.28),.14);
 if(m<20.5){vec3 q=M(p);vec2 c=vec2(abs(q.x)-.25,q.y+.16);float bl=exp(-16.*dot(c,c))+.6*exp(-60.*dot(q-vec3(0,-.14,.56),q-vec3(0,-.14,.56)));return mk(mix(vec3(.70,.43,.30),vec3(.72,.27,.19),bl*.55),.30,.38);}
 if(m<21.5)return mk(vec3(.86,.86,.84),.8,.06);if(m<22.5)return mk(IRIS,1.,.05);if(m<23.5)return mk(vec3(.006),1.,.05);if(m<24.5){Mt t=mk(vec3(.9),0.,.1);t.e=vec3(1.2);return t;}
 if(m<25.5)return mk(BROWC,.3,.4);if(m<26.5)return mk(vec3(.60,.23,.18),.4,.3);if(m<27.5)return mk(vec3(.20,.05,.04),.1,.4);if(m<28.5)return mk(vec3(.86,.85,.82),.1,.5);if(m<30.5)return mk(HAIR,.35,.35);if(m<31.5)return mk(vec3(.012,.012,.02),.6,.3);
 if(m<32.5)return mk(COAT,.35,.4);return mk(VEST,.3,.4);}
