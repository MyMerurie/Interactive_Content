/* Geoboard of NCERT Class 8 Maths 4.5 (p. 103): yellow board, navy line, 9 x 9 steel pins one unit apart. The board lies in the xz plane, pins point up (+y).
   HERO 1: on a wooden table with two red bands (4 units each) and a blue band around their ends. TABLE 1: only the empty table and wall for the last screen.
   SHELF 1: a long wooden shelf on the wall with five slotted stands and books at the right end, for the last screen of the CORE package. */
#ifndef HERO
#define HERO 0
#endif
#ifndef SHELF
#define SHELF 0
#endif
#ifndef TABLE
#define TABLE 0
#endif
const vec3 LC=vec3(0);float glass(vec3 p){return 1e3;}float liq(vec3 p){return 1e3;}
float rr2(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
float ext2(float d,float y,float h,float r){vec2 w=vec2(d+r,abs(y)-h+r);return min(max(w.x,w.y),0.)+length(max(w,0.))-r;}
/* a stretched band: a closed loop round two pins */
float loop2(vec3 p,vec2 a,vec2 b,float r,float y){vec2 pa=p.xz-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);float d=length(pa-ba*h)-r;return length(vec2(d,(p.y-y)*.8))-.052;}
float loop4(vec3 p,float s,float r,float y){vec2 q=abs(p.xz);float d;vec2 a=vec2(0,s),b=vec2(s,0),pa=q-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);d=length(pa-ba*h);if(q.x+q.y<s)d=-d;return length(vec2(d-r,(p.y-y)*.8))-.052;}
vec2 map(vec3 p){vec2 d=vec2(1e3,0.);
#if TABLE==0 && SHELF==0
 d=vec2(ext2(rr2(p.xz,vec2(4.86),.34),p.y+.24,.24,.07),1.);
 d=U(d,vec2(ext2(abs(rr2(p.xz,vec2(4.56),.16))-.040,p.y,.022,.012),2.));
 vec2 c=clamp(round(p.xz),-4.,4.);vec3 q=vec3(p.x-c.x,p.y,p.z-c.y);
 d=U(d,vec2(cy(q-vec3(0,.16,0),.062,.17,.02),3.));d=U(d,vec2(el(q-vec3(0,.34,0),vec3(.115,.070,.115)),3.));
#endif
#if HERO==1
 d=U(d,vec2(loop2(p,vec2(0,-2),vec2(0,2),.115,.11),4.));d=U(d,vec2(loop2(p,vec2(-2,0),vec2(2,0),.115,.20),4.));d=U(d,vec2(loop4(p,2.,.17,.155),5.));
 d=U(d,vec2(p.y+.48,6.));
#endif
#if TABLE==1
 d=vec2(max(rb(p-vec3(0,-1.5,0),vec3(30.,1.5,3.2),.08),-1e3),6.);d=U(d,vec2(p.z+7.,7.));
 /* four small slotted stands, where the cutouts stand */
 vec3 s=p-vec3(SX,0,SZ);s.x-=SP*clamp(round(s.x/SP),0.,3.);float st=rb(s-vec3(0,.16,0),vec3(.62,.16,.30),.05);st=max(st,-rb(s-vec3(0,.34,0),vec3(1.,.16,.045),.01));d=U(d,vec2(st,8.));
 /* wall shelf with books, far behind */
 d=U(d,vec2(rb(p-vec3(1.5,4.55,-6.5),vec3(9.,.13,.55),.04),8.));
 {float bi=clamp(floor((p.x+6.2)/.46),0.,9.);float hh=1.05+.30*h1(bi*3.1);vec3 b=p-vec3(-6.2+.23+bi*.46,4.68+hh,-6.5);d=U(d,vec2(rb(b,vec3(.19+.02*h1(bi),hh,.42),.04),10.+mod(bi*7.,4.)));}
 {float bi=clamp(floor((p.x-5.)/.46),0.,7.);float hh=1.05+.30*h1(bi*5.7+2.);vec3 b=p-vec3(5.+.23+bi*.46,4.68+hh,-6.5);d=U(d,vec2(rb(b,vec3(.19+.02*h1(bi+4.),hh,.42),.04),10.+mod(bi*5.+1.,4.)));}
#endif
#if SHELF==1
 d=vec2(rb(p-vec3(-.1,-.24,.1),vec3(9.0,.24,1.35),.06),6.);d=U(d,vec2(p.z+1.3,7.));
 vec3 s=p-vec3(SX,0,SZ);s.x-=SP*clamp(round(s.x/SP),0.,4.);float st=rb(s-vec3(0,.16,0),vec3(.62,.16,.30),.05);st=max(st,-rb(s-vec3(0,.34,0),vec3(1.,.16,.045),.01));d=U(d,vec2(st,8.));
 {float bi=clamp(floor((p.x-4.6)/.46),0.,7.);float hh=1.05+.30*h1(bi*5.7+2.);vec3 b=p-vec3(4.6+.23+bi*.46,hh,-.5);d=U(d,vec2(rb(b,vec3(.19+.02*h1(bi+4.),hh,.62),.04),10.+mod(bi*5.+1.,4.)));}
 {vec3 b=p;b.x=abs(b.x+.1)-6.4;d=U(d,vec2(min(rb(b-vec3(0,-.95,-1.15),vec3(.13,.50,.12),.03),rb(b-vec3(0,-.58,-.35),vec3(.13,.11,.85),.03)),8.));}
#endif
 return d;}
Mt mat(float m,vec3 p){
 if(m<1.5)return mk(vec3(.90,.56,.030)*(.97+.06*vn(p*1.3)),.9,.16);
 if(m<2.5)return mk(vec3(.020,.050,.105),.8,.2);
 if(m<3.5)return metal(vec3(.74,.75,.78),.20);
 if(m<4.5)return mk(vec3(.66,.012,.030),.8,.25);
 if(m<5.5)return mk(vec3(.018,.10,.52),.8,.25);
 if(m<6.5){vec3 q=p.xzy;float b=floor((p.z+40.)/2.6);vec3 w=wood(vec3(q.x+b*7.3,q.y*.9,b),vec3(.40,.185,.075),vec3(.64,.345,.165));float g=abs(fract((p.z+40.)/2.6)-.5);return mk(w*mix(1.,.45,smoothstep(.488,.497,g)),.45,.22);}
 if(m<7.5)return mk(vec3(.74,.66,.50),.10,.5);
 if(m<8.5)return mk(wood(p*vec3(1.6,2.,2.),vec3(.20,.080,.026),vec3(.36,.155,.055)),.6,.16);
 if(m<10.5)return mk(vec3(.012,.115,.065),.4,.3);if(m<11.5)return mk(vec3(.05,.13,.40),.4,.3);if(m<12.5)return mk(vec3(.52,.025,.04),.4,.3);return mk(vec3(.80,.47,.03),.4,.3);}
