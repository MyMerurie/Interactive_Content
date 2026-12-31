/* Pictures for lessons on graphs (Class 9 Maths, Chapter 2, topic 2.6).
   MODE 1: study desk from above with one blank sheet, a clear ruler, a pencil and an eraser (turned over by graph_pack.py, so that shadows fall to the lower right).
   MODE 2: clean green chalkboard on a classroom wall, seen from the front.   MODE 3: the clear ruler alone, for a cut-out.
   MODE 4: title picture, the sheet seen at an angle with axes, grid and the five points (0, 1) (1, 3) (2, 5) (3, 6) (4, 9). With TWO: only (0, 1) and (3, 7), joined by a line.
   MODE 5: cork notice board seen from the front, with a thread stretched between two brass pins. With EMPTY: no thread, four spare pins in the lower right corner.
   MODE 5 with CARDS: four blank cards pinned on the board, with threads from the upper card to the three others.
   MODE 6: an open register with blank cream pages on the desk, from above, with a blue pen (turned over by graph_pack.py).   MODE 7: one blank card with a brass pin, for a cut-out.
   MODE 8: five pebbles in a slanting row on smooth sand, spaced like x = -1, 0, 1, 3, 4. From above it is turned over by graph_pack.py; with SEEN the row is laid out for a camera at an angle.
   MODE 9: two wooden crates on a cement floor in front of a cream wall, with a long gentle plank (left) and a short steep plank (right), seen from the side.
   MODE 10: sixteen square clay tiles on cement from above, in groups of 1, 3, 5 and 7. The tallest columns are 1, 2, 3 and 4 tiles high and stand 3.8 apart (turned over by graph_pack.py). */
#ifndef MODE
#define MODE 1
#endif
const vec3 LC=vec3(0);float glass(vec3 p){return 1e3;}float liq(vec3 p){return 1e3;}
vec3 turn(vec3 p,float a){p.xz=rot(a)*p.xz;return p;}
/* a sharpened pencil lying along x, tip at -x, length 2h. Material: 11 body, 12 bare wood, 13 lead, 14 metal, 15 rubber */
vec2 pencil(vec3 p,float h){float r=.135;vec2 q=abs(p.yz);float hx=max(q.x*.866+q.y*.5,q.y)-r*.93,x=p.x+h,ry=length(p.yz);
 float k=r*clamp(x/.62,0.,1.);float bd=max(max(hx,ry-k-.004),max(-x,p.x-h+.42));float m=x<.17?13.:(x<.56?12.:11.);vec2 d=vec2(bd*.8,m);
 d=U(d,vec2(max(ry-r*1.02,abs(p.x-h+.30)-.13),14.));d=U(d,vec2(max(ry-r*.95,abs(p.x-h+.09)-.09),15.));return d;}
float ruler(vec3 p,vec3 b){float d=rb(p,b,.03);return max(d,dot(vec2(abs(p.z)-b.z+.10,p.y-.012),normalize(vec2(.45,1.))));}
vec3 GP(float x,float y){return vec3(-2.5+.70*x,.03,3.35-.70*y);}
vec2 pin(vec3 q){vec3 tl=vec3(.10,.16,.0);vec2 d=vec2(el(q-vec3(0,0,.10),vec3(.33,.33,.09)),24.);d=U(d,vec2(cap(q,vec3(0,0,.05),vec3(0,0,.62)+tl,.15,.13),24.));return U(d,vec2(el(q-vec3(0,0,.72)-tl,vec3(.27,.27,.13)),24.));}
/* a card whose lower edge stands a little away from the board */
float card(vec3 p,vec2 b){float z=p.z-.05-.035*(b.y-p.y)*(b.y-p.y)/b.y;return rb(vec3(p.xy,z),vec3(b,.022),.02)*.8;}
float dune(vec2 q){float a=q.x*.9+q.y*3.3+4.5*vn(vec3(q*.33,3.)),k=.35+.65*vn(vec3(q*.22,12.));return .085*k*(1.-pow(abs(sin(a*.5)),.7))+.06*vn(vec3(q*.7,8.))+.012*vn(vec3(q*9.,2.));}
float crate(vec3 p){float d=rb(p,vec3(1.10,1.22,1.0),.02),k=clamp(floor((p.y+1.3)/.65),0.,3.);d=min(d,rb(p-vec3(0,-1.3+.65*(k+.5),0),vec3(1.16,.285,1.06),.03));
 return min(d,rb(vec3(abs(p.x)-1.10,p.y,abs(p.z)-1.02),vec3(.13,1.3,.13),.03));}
/* a plank from the floor at a to the upper corner of a crate at b; its lower face touches both */
float plank(vec3 p,vec2 a,vec2 b){vec2 u=normalize(b-a),n=vec2(-u.y,u.x),q=p.xy-a;float L=length(b-a);return rb(vec3(dot(q,u)-L*.5-.12,dot(q,n)-.09,p.z),vec3(L*.5+.12,.09,.92),.02);}
vec2 map(vec3 p){vec2 d=vec2(1e3,0.);
#if MODE==1
 d=vec2(p.y+.03,6.);
 d=U(d,vec2(rb(p-vec3(-3.605,0.,.0),vec3(7.13,.035,5.83),.02),1.));
 d=U(d,vec2(ruler(p-vec3(7.40,.05,-5.62),vec3(3.35,.06,.40)),16.));
 d=U(d,pencil(turn(p-vec3(5.30,.12,-3.95),-.82),1.55));
 d=U(d,vec2(rb(turn(p-vec3(5.05,.20,-1.95),.35),vec3(.56,.22,.32),.09),17.));
#elif MODE==2
 d=vec2(p.z+.22,7.);vec3 b=p-vec3(-3.63,.70,0);
 d=U(d,vec2(rb(b-vec3(0,0,-.06),vec3(7.0,5.05,.10),.02),18.));
 float fr=max(rb(b,vec3(7.15,5.19,.20),.05),-rb(b,vec3(6.80,4.84,1.),.02));d=U(d,vec2(fr,5.));
 vec3 l=b-vec3(0,-5.32,.34);d=U(d,vec2(rb(l,vec3(7.25,.10,.52),.04),5.));
 d=U(d,vec2(cap(l,vec3(2.6,.20,.10),vec3(3.45,.20,.16),.085,.085),19.));d=U(d,vec2(cap(l,vec3(3.75,.20,.20),vec3(4.35,.20,.05),.085,.085),19.));
 d=U(d,vec2(rb(l-vec3(5.5,.24,.08),vec3(.70,.10,.24),.05),5.));d=U(d,vec2(rb(l-vec3(5.5,.145,.08),vec3(.72,.06,.26),.04),20.));
#elif MODE==3
 d=vec2(ruler(p,vec3(5.0,.06,.44)),16.);
#elif MODE==5
 d=vec2(p.z+.22,7.);vec3 b=p-vec3(-3.72,.0,0);
 d=U(d,vec2(rb(b-vec3(0,0,-.06),vec3(7.0,6.0,.10),.02),22.));
 d=U(d,vec2(max(rb(b,vec3(7.18,6.16,.20),.05),-rb(b,vec3(6.94,5.92,1.),.02)),25.));
#ifdef EMPTY
 for(int i=0;i<4;i++){vec3 q=b-(i==0?vec3(4.6,-4.9,0.):i==1?vec3(5.5,-4.6,0.):i==2?vec3(5.2,-5.4,0.):vec3(6.2,-5.2,0.));if(length(q)<1.6)d=U(d,pin(q));else d.x=min(d.x,length(q)-1.2);}
#elif defined(CARDS)
 vec3 T=vec3(0,3.35,0);d=U(d,vec2(card(b-vec3(0,2.7,0),vec2(1.95,1.15)),1.));d=U(d,pin(b-T));
 for(int i=0;i<3;i++){float x=float(i-1)*4.45;vec3 q=vec3(x,-1.75,0);d=U(d,vec2(card(b-q+vec3(0,.65,0),vec2(1.95,1.15)),1.));d=U(d,pin(b-q));d=U(d,vec2(cap(b,T+vec3(0,0,.27),q+vec3(0,0,.27),.045,.045),23.));}
#else
 vec3 A=vec3(-4.3,-2.9,.0),B=vec3(4.3,2.7,.0),tl=vec3(.10,.16,.0);
 for(int i=0;i<2;i++){vec3 q=b-(i==0?A:B);
  d=U(d,vec2(el(q-vec3(0,0,.10),vec3(.33,.33,.09)),24.));d=U(d,vec2(cap(q,vec3(0,0,.05),vec3(0,0,.62)+tl,.15,.13),24.));d=U(d,vec2(el(q-vec3(0,0,.72)-tl,vec3(.27,.27,.13)),24.));
  d=U(d,vec2(length(vec2(length(q.xy-tl.xy*.35)-.165,q.z-.27))-.034,23.));}
 d=U(d,vec2(cap(b,A+vec3(0,0,.27),B+vec3(0,0,.27),.036,.036),23.));
#endif
#elif MODE==8
 d=vec2((p.y-dune(p.xz))*.7,30.);
 for(int i=0;i<5;i++){float k=i<3?float(i)-1.:float(i),f=float(i);
#ifdef SEEN
  vec3 c=vec3(-3.6+1.55*k,.2,1.9-1.35*k);
#else
  vec3 c=vec3(-7.75+1.473*k,.2,-2.31+1.423*k);
#endif
  vec3 q=turn(p-c,.6+f*1.9);
  d=U(d,vec2((el(q,vec3(.70+.06*sin(f*2.7),.36,.54+.05*cos(f*1.9)))-.03*vn(q*2.6+f*7.))*.8,31.+f));}
#elif MODE==9
 d=vec2(p.y+3.6,40.);d=U(d,vec2(p.z+3.2,7.));d=U(d,vec2(rb(p-vec3(0,-3.35,-3.15),vec3(40.,.25,.08),.02),43.));
 d=U(d,vec2(crate(p-vec3(-4.1,-2.3,0)),42.));d=U(d,vec2(crate(p-vec3(1.2,-2.3,0)),42.));
 d=U(d,vec2(plank(p,vec2(-10.7,-3.6),vec2(-5.33,-1.0)),44.));d=U(d,vec2(plank(p,vec2(-1.63,-3.6),vec2(-.03,-1.0)),44.));
#elif MODE==10
 d=vec2(p.y+.03,40.);
 for(int i=0;i<4;i++)for(int j=0;j<2;j++){float n=float(i+1-j);if(n<.5)continue;float x=-9.3+3.8*float(i)-1.15*float(j),k=clamp(floor((p.z+3.9)/1.15),0.,n-1.);
  d=U(d,vec2(rb(p-vec3(x,.07,-3.9+1.15*(k+.5)),vec3(.558,.10,.558),.035)*.9,41.));}
#elif MODE==7
 d=vec2(card(p,vec2(2.05,1.2)),1.);d=U(d,pin(p-vec3(0,.78,.03)));
#elif MODE==6
 d=vec2(p.y+.03,6.);vec3 b=p-vec3(-3.605,0,0);float ax=abs(b.x);
 d=U(d,vec2(rb(b-vec3(0,.05,0),vec3(7.25,.05,5.95),.04),27.));
 float hh=.52*(1.-exp(-ax*1.9))-.018*ax+.06;
 d=U(d,vec2(max(rb(b-vec3(0,.3,0),vec3(7.0,.40,5.72),.03),(b.y-hh)*.62),28.));
 vec3 q=turn(p-vec3(5.75,.17,-3.1),-1.25);d=U(d,vec2(cap(q,vec3(-1.35,0,0),vec3(1.7,0,0),.15,.15),21.));d=U(d,vec2(cap(q,vec3(-1.85,0,0),vec3(-1.4,0,0),.035,.13),14.));
 d=U(d,vec2(cap(q,vec3(.45,0,0),vec3(1.8,0,0),.18,.18),29.));d=U(d,vec2(rb(q-vec3(1.05,.20,0),vec3(.62,.03,.05),.02),14.));
#else
 d=vec2(p.y+.03,6.);d=U(d,vec2(rb(p,vec3(5.7,.035,4.7),.02),1.));
#ifdef TWO
 d=U(d,vec2(cap(p,GP(-.45,.1),GP(4.4,9.8),.055,.055),26.));
 for(int i=0;i<2;i++){float x=3.*float(i),y=2.*x+1.;
#else
 for(int i=0;i<5;i++){float x=float(i),y=i==3?6.:2.*x+1.;
#endif
 d=U(d,vec2(el(p-GP(x,y),vec3(.17,.10,.17)),21.));}
 d=U(d,vec2(ruler(turn(p-vec3(3.55,.10,.9),1.22),vec3(3.4,.06,.40)),16.));
 d=U(d,pencil(turn(p-vec3(-4.35,.17,1.3),1.75),1.7));
 d=U(d,vec2(rb(turn(p-vec3(4.75,.26,-3.35),.45),vec3(.56,.22,.32),.09),17.));
#endif
 return d;}
float ln(float v,float w){float f=abs(fract(v+.5)-.5);return smoothstep(w,w*.55,f);}
Mt mat(float m,vec3 p){
 if(m<1.5){vec3 c=vec3(.80,.775,.71)*(.985+.03*vn(p*vec3(5.,1.,5.)));
#if MODE==4
  vec2 g=vec2((p.x+2.5)/.70,(3.35-p.z)/.70);float in_=step(-3.02,g.x)*step(g.x,8.02)*step(-1.02,g.y)*step(g.y,10.6);
  c=mix(c,vec3(.20,.42,.33),.62*in_*max(ln(g.x,.034),ln(g.y,.034)));float ax=max(smoothstep(.062,.040,abs(g.x)),smoothstep(.062,.040,abs(g.y)));c=mix(c,vec3(.012,.055,.036),in_*ax);
#endif
  return mk(c,.12,.55);}
 if(m<5.5)return mk(wood(p*vec3(1.6,2.,2.),vec3(.20,.080,.026),vec3(.36,.155,.055)),.6,.16);
 if(m<6.5){vec3 q=p.xzy;float b=floor((p.z+40.)/2.6);vec3 w=wood(vec3(q.x*.8+b*7.3,q.y*1.7,b),vec3(.42,.20,.085),vec3(.60,.32,.155));float g=abs(fract((p.z+40.)/2.6)-.5);return mk(w*mix(1.,.45,smoothstep(.488,.497,g)),.45,.22);}
 if(m<7.5)return mk(vec3(.74,.66,.50),.10,.5);
 if(m<11.5)return mk(vec3(.86,.50,.035),.9,.16);if(m<12.5)return mk(vec3(.72,.47,.25),.3,.4);if(m<13.5)return mk(vec3(.05,.05,.055),.8,.25);
 if(m<14.5)return metal(vec3(.80,.78,.70),.22);if(m<15.5)return mk(vec3(.72,.26,.24),.3,.4);
 if(m<16.5)return mk(vec3(.62,.74,.76),1.,.07);if(m<17.5)return mk(vec3(.86,.86,.84),.3,.4);
 if(m<18.5){float n=vn(vec3(p.x*.55+.35*p.y,p.y*.9,1.))*.6+vn(vec3(p.x*2.4+p.y*1.1,p.y*3.3,4.))*.28+vn(vec3(p.x*11.,p.y*13.,7.))*.12;return mk(mix(vec3(.012,.080,.050),vec3(.028,.110,.076),smoothstep(.30,.85,n)),.18,.5);}
 if(m<19.5)return mk(vec3(.84,.84,.80),.1,.6);if(m<20.5)return mk(vec3(.10,.10,.13),.1,.8);
 if(m>21.5){if(m<22.5){float n=vn(p*vec3(4.,4.,1.))*.35+vn(p*vec3(13.,12.,2.)+3.)*.35+vn(p*vec3(31.,29.,2.)+9.)*.30,k=vn(vec3(p.x*13.+p.y*5.,p.y*14.-p.x*4.,20.));vec3 c=mix(vec3(.47,.275,.130),vec3(.58,.365,.185),smoothstep(.25,.75,n));return mk(mix(c,vec3(.22,.110,.050),.55*smoothstep(.80,.90,k)),.08,.6);}
  if(m<23.5)return mk(vec3(.88,.87,.82),.1,.6);if(m<24.5)return metal(vec3(1.,.72,.30),.20);
  if(m>39.5){if(m<40.5){float n=vn(p*vec3(1.3,1.3,1.3))*.5+vn(p*5.)*.3+vn(p*24.)*.2;return mk(mix(vec3(.33,.325,.31),vec3(.47,.46,.435),n),.18,.5);}
   if(m<41.5){vec2 q=floor(vec2((p.x+9.875)/1.15*1.,(p.z+3.9)/1.15));float t=vn(vec3(q*3.7,2.)),n=vn(p*9.)*.5+vn(p*34.)*.5;return mk(mix(vec3(.50,.170,.085),vec3(.62,.250,.130),t*.6+n*.4),.12,.55);}
   if(m<42.5)return mk(wood(vec3(p.x*.8,p.y*2.2+floor((p.y+3.6)/.65)*3.1,p.z*2.),vec3(.33,.160,.062),vec3(.50,.280,.120)),.3,.35);
   if(m<43.5)return mk(vec3(.40,.33,.24),.2,.5);return mk(wood(vec3(p.x*.7+p.y*.7,p.y*1.2-p.x*.6,p.z*2.4),vec3(.62,.40,.18),vec3(.80,.57,.30)),.35,.3);}
  if(m>29.5){if(m<30.5){float n=vn(p*vec3(38.,38.,38.))*.5+vn(p*vec3(90.,90.,90.))*.5,w=vn(p*vec3(1.1,1.,1.1)+5.);return mk(mix(vec3(.46,.300,.150),vec3(.80,.590,.350),clamp((n-.5)*1.7+.5,0.,1.)*.7+w*.3),.10,.6);}
   float f=floor(m-30.5);vec3 a=f<.5?vec3(.40,.37,.34):f<1.5?vec3(.58,.36,.25):f<2.5?vec3(.30,.33,.36):f<3.5?vec3(.66,.60,.52):vec3(.42,.27,.21);float v=vn(p*7.+f*5.)*.5+vn(p*26.)*.5,b=smoothstep(.06,.0,abs(vn(p*vec3(1.6,3.,1.6)+f*9.)-.5));return mk(a*(.72+.5*v)+.10*b,.45,.30);}
  if(m>26.5){if(m<27.5)return mk(vec3(.012,.085,.055),.3,.35);if(m<28.5){float ed=smoothstep(.02,.0,p.y);vec3 c=vec3(.80,.745,.62)*(.985+.03*vn(p*vec3(5.,1.,5.)));c*=1.-.25*exp(-abs(p.x+3.605)*9.);return mk(c,.12,.55);}return mk(vec3(.018,.07,.32),1.,.14);}
  if(m<25.5)return mk(wood(p*vec3(1.6,2.,2.),vec3(.52,.32,.155),vec3(.68,.46,.25)),.5,.2);return mk(vec3(.012,.12,.075),.6,.2);}
 return mk(vec3(.030,.14,.58),1.,.14);}
