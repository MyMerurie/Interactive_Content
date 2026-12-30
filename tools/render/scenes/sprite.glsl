const vec3 LC=vec3(0);float glass(vec3 p){return 1e3;}float liq(vec3 p){return 1e3;}
vec2 map(vec3 p){vec2 d=vec2(1e3,0.);
#if ID==1
 d=vec2(cy(p,.40,.78,.05),1.);d=U(d,vec2(cy(p-vec3(0,.86,0),.405,.17,.05),2.));d=U(d,vec2(cy(p-vec3(0,1.07,0),.15,.09,.03),3.));d=U(d,vec2(cy(p+vec3(0,.83,0),.395,.06,.03),3.));
 float a=max(min(rb(p-vec3(0,.36,.40),vec3(.13,.036,.05),.01),rb(p-vec3(0,.36,.40),vec3(.036,.13,.05),.01)),length(p.xz)-.408);a=min(a,max(rb(p-vec3(0,-.52,.40),vec3(.13,.036,.05),.01),length(p.xz)-.408));d=U(d,vec2(a,4.));
#elif ID==2
 float r=length(p.xy),k=p.y<0.?length(vec2(abs(p.x)-1.,p.z)):length(vec2(r-1.,p.z));float e=max(k-.105,-p.y-.62);e=min(e,length(vec3(abs(p.x)-1.,p.y+.62,p.z))-.105);d=vec2(e,p.x<0.?5.:6.);
#elif ID==3
 vec3 q=p;q.y-=.05*sin(q.x*3.1+.6)+.035*sin(q.z*5.+q.x);d=vec2(min(rb(q,vec3(1.35,.035,.78),.03),rb(q-vec3(.03,.075,-.02),vec3(1.33,.033,.76),.03))*.8,7.);
 for(int i=0;i<9;i++){float a=h1(float(i)*1.7),b=h1(float(i)*4.3+2.);vec3 c=q-vec3((a*2.-1.)*1.2,.112,(b*2.-1.)*.64);d=U(d,vec2(el(c,vec3(.05+.05*a,.028,.05+.04*b))*.8,8.));}
#else
 vec3 q=p;float e=el(q,vec3(.92,.72,.72));e=smin(e,el(q-vec3(.92,0,0),vec3(.24,.20,.20)),.20);e=smin(e,el(q+vec3(.90,0,0),vec3(.15,.17,.17)),.16);e+=.010*(vn(q*17.)-.5)+.004*(vn(q*40.)-.5);d=vec2(e*.8,9.);d=U(d,vec2(el(q+vec3(1.05,0,0),vec3(.05,.07,.07)),10.));
#endif
 return d;}
Mt mat(float m,vec3 p){if(m<1.5)return mk(vec3(.62,.010,.030),1.,.08);if(m<2.5)return metal(vec3(1.,.70,.28),.14);if(m<3.5)return metal(vec3(.80,.81,.83),.14);if(m<4.5)return mk(vec3(.88),.4,.3);
 float n=vn(p*vec3(9.,9.,2.5));if(m<5.5)return mk(mix(vec3(.56,.165,.060),vec3(.72,.26,.11),n),6.,.20);if(m<6.5)return mk(mix(vec3(.24,.26,.30),vec3(.34,.36,.41),n),6.,.22);
 if(m<7.5)return mk(mix(vec3(.62,.68,.66),vec3(.76,.79,.74),vn(p*3.)),1.6,.10);if(m<8.5)return mk(vec3(.60,.78,.82),3.,.03);if(m<9.5)return mk(vec3(.90,.60,.012),1.2,.20);return mk(vec3(.20,.24,.03),.3,.4);}
