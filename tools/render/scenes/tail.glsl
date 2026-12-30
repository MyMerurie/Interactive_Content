vec3 nor(vec3 p){vec2 e=vec2(.0008,-.0008);return normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);}
vec3 gnor(vec3 p){vec2 e=vec2(.0008,-.0008);return normalize(e.xyy*glass(p+e.xyy)+e.yyx*glass(p+e.yyx)+e.yxy*glass(p+e.yxy)+e.xxx*glass(p+e.xxx));}
vec3 lnor(vec3 p){vec2 e=vec2(.0008,-.0008);return normalize(e.xyy*liq(p+e.xyy)+e.yyx*liq(p+e.yyx)+e.yxy*liq(p+e.yxy)+e.xxx*liq(p+e.xxx));}
float bx(vec3 d,vec3 n,vec2 s,float k){float t=dot(d,n);if(t<=0.)return 0.;vec3 r=normalize(cross(vec3(0,1,0),n)),v=cross(n,r);vec2 q=vec2(dot(d,r),dot(d,v))/t,a=smoothstep(s+k,s-k,abs(q));return a.x*a.y;}
vec3 amb(vec3 d){return mix(vec3(.20,.16,.12),vec3(.60,.56,.50),smoothstep(-.5,.9,d.y))*KEY.y;}
vec3 env(vec3 d){vec3 c=amb(d);c+=vec3(1.,.95,.86)*3.6*bx(d,normalize(vec3(-.55,.62,.65)),vec2(.34,.26),.06);c+=vec3(1.,.86,.66)*1.5*bx(d,normalize(vec3(.95,.3,.4)),vec2(.14,.6),.06);c+=vec3(.9,.95,1.)*.8*bx(d,normalize(vec3(-.95,.1,.3)),vec2(.08,.7),.05);return c;}
/* 0 nothing, 1 solid, 2 glass, 3 liquid */
int hit(vec3 ro,vec3 rd,out vec3 p,out float m,float tm){float t=0.;for(int i=0;i<190;i++){p=ro+rd*t;vec2 h=map(p);float g=abs(glass(p)),l=abs(liq(p)),d=min(h.x,min(g,l)),e=.0006+t*.00004;if(d<e){if(h.x<=d){m=h.y;return 1;}return g<l?2:3;}t+=d*.9;if(t>tm)return 0;}return 0;}
bool vis(vec3 ro,vec3 rd,float tm){float t=0.;for(int i=0;i<90;i++){float h=map(ro+rd*t).x;if(h<.0007)return false;t+=max(h*.95,.002);if(t>tm)return true;}return true;}
vec3 cosd(vec3 n){float a=6.2831853*rnd(),z=rnd()*2.-1.;return normalize(n+vec3(sqrt(max(0.,1.-z*z))*vec2(cos(a),sin(a)),z)*.999);}
vec3 direct(vec3 p,vec3 n){vec3 c=vec3(0);
 /* key: a big soft window, upper left front */
 vec3 kd=normalize(vec3(-.55+.34*(rnd()*2.-1.),.72+.24*(rnd()*2.-1.),.62+.2*(rnd()*2.-1.)));float k=dot(n,kd);if(k>0.&&vis(p+n*.003,kd,14.))c+=vec3(1.,.94,.84)*KEY.x*k;
 if(BL.w>0.){vec3 q=BL.xyz+.16*normalize(vec3(rnd(),rnd(),rnd())*2.-1.)-p;float d=length(q);q/=d;k=dot(n,q);if(k>0.&&vis(p+n*.003,q,d-.34))c+=vec3(1.,.72,.34)*BL.w*k/(d*d+.12);}
 return c;}
void main(){sd=uint(gl_FragCoord.x)*1973u+uint(gl_FragCoord.y)*9277u+uint(F)*26699u+1u;rnd();rnd();
 vec2 uv=(gl_FragCoord.xy+vec2(rnd(),rnd())-.5*R)/R.y*2.;
 vec3 f=normalize(CT-CP),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f),ro=CP,rd=normalize(f+(r*uv.x+u*uv.y)*FOV),thr=vec3(1),col=vec3(0);float al=0.;bool sp=true,inl=false,df=false;int b=0;
 for(int i=0;i<18;i++){vec3 p;float m;int k=hit(ro,rd,p,m,40.);
  if(inl)thr*=exp(-LC*length(p-ro));
  if(k==0){if(al>0.)col+=thr*(sp?(df?min(env(rd),vec3(.9)):env(rd)):amb(rd));break;}
  if(k>1){vec3 n=k==2?gnor(p):lnor(p);bool ins=dot(n,rd)>0.;if(ins)n=-n;float c=max(dot(n,-rd),0.),fr=(k==2?.05:.03)+(k==2?.75:.4)*pow(1.-c,4.);al=1.;
   if(i<10&&rnd()<fr){rd=reflect(rd,n);ro=p+n*.003;sp=true;}else{if(k==3){inl=!ins;thr*=mix(vec3(.55,.8,.85),vec3(1),smoothstep(.0,.35,c));}else thr*=mix(vec3(.42,.60,.58),vec3(.985,.995,.99),smoothstep(.0,.42,c));ro=p+rd*max(.004,.0032/max(c,.12));}
   continue;}
  al=1.;Mt M=mat(m,p);vec3 n=nor(p);if(!df||max(M.e.x,M.e.y)<2.)col+=thr*M.e;if(b>3)break;float fr=pow(1.-max(dot(n,-rd),0.),5.);b++;
  if(M.me>.5){thr*=mix(M.a,vec3(1),fr*.6);rd=normalize(reflect(rd,n)+M.ro*cosd(n)*rnd());if(dot(rd,n)<0.)rd=reflect(rd,n);sp=true;}
  else{float F0=(.04+.8*fr)*M.co;if(rnd()<F0){rd=normalize(reflect(rd,n)+M.ro*cosd(n)*rnd());if(dot(rd,n)<0.)rd=reflect(rd,n);sp=true;}
   else{thr*=M.a;col+=min(thr*direct(p,n),vec3(6));rd=cosd(n);sp=false;df=true;}}
  ro=p+n*.003;if(b>1){float q=max(thr.x,max(thr.y,thr.z));if(rnd()>q)break;thr/=q;}}
 col=min(col,vec3(6));if(any(isnan(col)))col=vec3(0);o=texelFetch(P,ivec2(gl_FragCoord.xy),0)+vec4(col*al,al);}
