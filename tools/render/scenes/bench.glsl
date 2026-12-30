/* the Voltaic cell of Fig. 4.7 on a table: glass container, liquid, two rods; the lamp stands on a shelf behind it. MASK picks one part for the glow layers. */
const float BX=-1.55,TY=-1.95;const vec3 LC=vec3(.72,.17,.09);
float glass(vec3 p){vec3 q=p-vec3(BX,TY+1.05,0);float r=length(q.xz);float bk=max(abs(cy(q,1.1,1.05,.13))-.014,q.y-.97);
 /* rolled rim with a spout */
 vec3 e=q-vec3(0,.98,0);float a=atan(e.z,-e.x);float R_=1.12+.10*smoothstep(.34,0.,abs(a+.55));bk=min(bk,length(vec2(r-R_,e.y))-.036);
 vec3 l=p-vec3(BX,1.50,-.95);float bu=abs(smin(length(l-vec3(0,.05,0))-.30,cy(l+vec3(0,.27,0),.13,.13,.03),.16))-.006;return min(bk,bu);}
float liq(vec3 p){vec3 q=p-vec3(BX,TY+.84,0);return cy(q,1.055,.78,.10);}
vec2 map(vec3 p){vec2 d=vec2(p.y-TY,1.);float w=p.z+3.2;d=U(d,vec2(w,2.));
 float pn=abs(abs(p.x-.35)-4.3);d=U(d,vec2(rb(vec3(pn,p.y-1.,w),vec3(.035,3.6,.05),.02),3.));d=U(d,vec2(rb(vec3(p.x,p.y-TY-.35,w),vec3(9.,.06,.07),.03),3.));
 d=U(d,vec2(rb(p-vec3(BX+.1,TY,.0),vec3(3.0,.02,1.75),.01),4.));vec3 mq=p-vec3(BX+.1,TY,0);vec2 mm=abs(mq.xz)-vec2(2.96,1.71);d=U(d,vec2(max(rb(mq,vec3(3.0,.026,1.75),.01),-max(mm.x,mm.y)),3.));
 vec3 q=p-vec3(BX,0,0);vec3 a=q;a.x=abs(a.x);
 /* stand: two posts, a foot and the shelf */
 vec3 s=a-vec3(1.72,0,-.95);d=U(d,vec2(cap(s,vec3(0,TY,0),vec3(0,1.02,0),.045,.045),3.));d=U(d,vec2(cy(s-vec3(0,TY+.05,0),.2,.06,.03),5.));d=U(d,vec2(length(s-vec3(0,1.14,0))-.075,3.));
 d=U(d,vec2(rb(q-vec3(0,1.0,-.95),vec3(1.9,.07,.26),.03),5.));
 /* lamp holder with two screws */
 vec3 l=q-vec3(0,1.12,-.95);d=U(d,vec2(rb(l-vec3(0,.0,.02),vec3(.42,.06,.2),.03),6.));d=U(d,vec2(cy(l-vec3(0,.12,0),.17,.10,.02),3.));vec3 sc=vec3(abs(l.x)-.33,l.y-.08,l.z-.06);d=U(d,vec2(cy(sc,.055,.05,.015),7.));
 float fy=l.y-.44;d=U(d,vec2(cap(vec3(abs(l.x),l.yz),vec3(.035,.22,0),vec3(.09,.42,0),.010,.010),7.));float fx=clamp(l.x,-.09,.09);d=U(d,vec2(length(vec3(l.x-fx,l.y-.42-.022*sin(l.x*105.),l.z-.022*cos(l.x*105.)))*.6-.007,8.));
 /* rods */
 d=U(d,vec2(cy(q-vec3(-.5,-.5,0),.135,1.16,.03),9.));d=U(d,vec2(cy(q-vec3(.5,-.5,0),.135,1.16,.03),10.));
 d=U(d,vec2(cy(a-vec3(.5,.70,0),.045,.07,.015),3.));return d;}
Mt mat(float m,vec3 p){
 if(m<1.5)return mk(wood(p*vec3(1,1,.8),vec3(.22,.075,.018),vec3(.40,.165,.05)),.7,.12);
 if(m<2.5)return mk(vec3(.74,.65,.48),.12,.4);if(m<3.5)return metal(vec3(1.,.70,.28),.14);if(m<4.5)return mk(vec3(.80,.76,.66),.5,.2);
 if(m<5.5)return mk(wood(p*vec3(1.4,2.,2.),vec3(.26,.09,.025),vec3(.42,.17,.055)),.7,.1);if(m<6.5)return mk(vec3(.035,.035,.04),1.,.08);if(m<7.5)return metal(vec3(.80,.81,.83),.12);
 if(m<8.5){Mt t=metal(vec3(.7,.6,.45),.2);t.e=vec3(1.,.62,.22)*34.*ON;return t;}
 float n=vn(p*vec3(9.,2.5,9.));if(m<9.5)return mk(mix(vec3(.56,.165,.060),vec3(.72,.26,.11),n),6.,.20);return mk(mix(vec3(.34,.37,.42),vec3(.46,.49,.54),n),6.,.22);}
