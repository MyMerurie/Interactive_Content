/* Pictures for lessons on graphs (Class 9 Maths, Chapter 2, topic 2.6).
   MODE 1: study desk from above with one blank sheet, a clear ruler, a pencil and an eraser (turned over by graph_pack.py, so that shadows fall to the lower right).
   MODE 2: clean green chalkboard on a classroom wall, seen from the front.   MODE 3: the clear ruler alone, for a cut-out.
   MODE 4: title picture, the sheet seen at an angle with axes, grid and the five points (0, 1) (1, 3) (2, 5) (3, 6) (4, 9). */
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
#else
 d=vec2(p.y+.03,6.);d=U(d,vec2(rb(p,vec3(5.7,.035,4.7),.02),1.));
 for(int i=0;i<5;i++){float x=float(i),y=i==3?6.:2.*x+1.;d=U(d,vec2(el(p-GP(x,y),vec3(.17,.10,.17)),21.));}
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
 if(m<19.5)return mk(vec3(.84,.84,.80),.1,.6);if(m<20.5)return mk(vec3(.10,.10,.13),.1,.8);return mk(vec3(.030,.14,.58),1.,.14);}
