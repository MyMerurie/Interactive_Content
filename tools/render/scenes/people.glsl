/* a stylised person built from soft shapes, in the look this chapter already uses. Units: head about 1 high, eyes at y 0. */
vec2 eyes(vec3 p,vec2 g,float s){vec2 d=vec2(1e3,0.);vec3 q=p;q.x=abs(q.x)-.185;q-=vec3(0,0,.405);d=vec2(el(q,vec3(.105,.105*s,.07)),21.);
 vec3 e=vec3(sign(p.x)*.185+g.x,g.y,.452);d=U(d,vec2(el(p-e,vec3(.060,.064,.028)),22.));d=U(d,vec2(el(p-e-vec3(0,0,.018),vec3(.034,.036,.016)),23.));d=U(d,vec2(length(p-e-vec3(-.018,.022,.034))-.011,24.));return d;}
