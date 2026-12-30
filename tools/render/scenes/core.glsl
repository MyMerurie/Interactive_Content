precision highp float;precision highp int;uniform vec2 R;uniform int F;uniform vec3 CP,CT;uniform float FOV,ON;uniform vec4 BL;uniform vec3 KEY;uniform sampler2D P;out vec4 o;
uint sd;float rnd(){sd=sd*747796405u+2891336453u;uint w=((sd>>((sd>>28u)+4u))^sd)*277803737u;w=(w>>22u)^w;return float(w)/4294967296.;}
float h1(float n){return fract(sin(n)*43758.5453);}
float h3(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float rb(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float cy(vec3 p,float ra,float h,float r){vec2 q=vec2(length(p.xz)-ra+r,abs(p.y)-h+r);return min(max(q.x,q.y),0.)+length(max(q,0.))-r;}
float cap(vec3 p,vec3 a,vec3 b,float ra,float rbb){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(ra,rbb,h);}
float el(vec3 p,vec3 r){float k0=length(p/r),k1=length(p/(r*r));return k0<1e-4?-min(r.x,min(r.y,r.z)):k0*(k0-1.)/k1;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float tor(vec3 p,float R_,float r){return length(vec2(length(p.xz)-R_,p.y))-r;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
vec2 U(vec2 a,vec2 b){return a.x<b.x?a:b;}
struct Mt{vec3 a;vec3 e;float me,ro,co;};
Mt mk(vec3 a,float co,float ro){return Mt(a,vec3(0),0.,ro,co);}
Mt metal(vec3 a,float ro){return Mt(a,vec3(0),1.,ro,0.);}
vec3 wood(vec3 p,vec3 a,vec3 b){float g=vn(vec3(p.x*.55,p.y*6.,p.z*6.)),f=vn(vec3(p.x*1.6,p.y*24.,p.z*24.));return mix(a,b,smoothstep(.2,.85,g*.7+f*.38));}
