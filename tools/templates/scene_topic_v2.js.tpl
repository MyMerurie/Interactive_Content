/* @@PACKAGE_ID@@
   @@CLASS_LABEL@@, Chapter @@CHAPTER@@: @@NCERT_CHAPTER@@. @@CHAPTER@@.@@TOPIC@@ @@TITLE@@. Part @@PART@@ of @@PARTS@@.
   Source: SCRIPT.md in this package folder, and the NCERT pages recorded in topic.json. Rules: CLAUDE.md (developer guide 2.0).
   All on-screen text, narration and feedback is the script's wording. Narration says numbers and symbols in words, because
   voice and captions share it. Mark short interface cues the script does not list with "added". */
(function(){
'use strict';
var h=E.h,S=E.S,IMG=E.IMG,tw=E.tw,lin=E.lin,clamp=E.clamp,lerp=E.lerp,$=E.$;

/* This package has one fixed pathway: no path chooser. Do not remove. */
SCORM.launchTier=function(){return '@@TIER@@'};
/* SCORM 1.2 has no 'other' interaction type */
(function(){var f=SCORM.interaction;SCORM.interaction=function(id,type,r,res,c){f(id,type==='other'?'performance':type,r,res,c)}})();

window.TOPIC={n:@@TOPIC@@,code:'@@CODE@@',crumb:'@@CRUMB@@',kicker:'@@KICKER@@',
 badge:'',minutes:10,title:'@@TITLE_JS@@',titleSize:104,
 sub:'TODO-TOPIC the opening hook from the script header.',tiers:{I:[],C:[],A:[]},
 endTitle:'@@TITLE_JS@@',
 takeaways:['TODO-TOPIC key takeaway 1','TODO-TOPIC key takeaway 2','TODO-TOPIC key takeaway 3'],
 nextTopic:'TODO-TOPIC exact name of the next @@NEXT@@',endNote:'',hero:'',
 /* CLAUDE.md Section 6, word for word. Spoken once on the end screen at 100%. */
 praise:'@@PRAISE@@',praiseClip:'congrats_1'};

/* ---------- helpers, the ones of the reference lesson ---------- */
/* scene time at which a phrase of a narration line is spoken */
function word(L,id,i,phrase,add){var n=(window.NARRATION||{})[id+'_'+(i+1)],w=n&&n.w||[],p=phrase.toLowerCase().split(' ');
  for(var a=0;a<w.length;a++){var ok=true;for(var b=0;b<p.length;b++)if(!w[a+b]||w[a+b][0].toLowerCase()!==p[b]){ok=false;break}if(ok)return L[i]+w[a][1]+(add||0)}
  if(n)console.warn('phrase not found: '+id+' '+(i+1)+' '+phrase);return L[i]+(add||0)}
function css(e,o){for(var k in o)e.style[k]=o[k];return e}
function op(e,v){e.style.opacity=v;e.style.visibility=v>.002?'visible':'hidden'}
function now(){return performance.now()/1000}
function pic(r,src,b,cls){var i=h('img',{src:IMG+src+'.webp',alt:'',draggable:'false',class:'sp '+(cls||''),style:'left:'+b[0]+'px;top:'+b[1]+'px;width:'+(b[2]-b[0])+'px;height:'+(b[3]-b[1])+'px'});r.appendChild(i);return i}
function pill(r,x,y,t,cls){var e=h('div',{class:'pillx '+(cls||''),style:'left:'+x+'px;top:'+y+'px'},t);r.appendChild(e);return e}
function steps(a){return '<ol class="stp">'+a.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ol>'}
/* a value that glides to its target in real time, so it also moves while the video waits for the learner */
function glide(c,k,to,sec){var g=c._g||(c._g={}),n=now(),o=g[k];if(!o){g[k]={v:to,n:n};return to}var d=(n-o.n)/(sec||.5);o.n=n;if(d>1.5/(sec||.5))o.v=to;else o.v=to>o.v?Math.min(to,o.v+d):Math.max(to,o.v-d);return E.ease(clamp(o.v))}
/* how a compass needle swings to a new direction: 0 to 1 with a small overshoot, settled in about a second and a half */
function swing(d){return d<=0?0:1-Math.exp(-3.4*d)*Math.cos(6.2*d)}
function strip(r,src,b,n){var e=h('div',{class:'strip',style:'left:'+b[0]+'px;top:'+b[1]+'px;width:'+(b[2]-b[0])+'px;height:'+(b[3]-b[1])+'px;background-image:url('+IMG+src+'.webp);background-size:100% '+n*100+'%'});r.appendChild(e);
  e.set=function(i){i=Math.max(0,Math.min(n-1,Math.round(i)));if(i!==e._i){e._i=i;e.style.backgroundPositionY=(i/(n-1)*100)+'%'}};e.set(0);return e}
function layer(r,cls){var e=h('div',{class:'grp '+(cls||'')});r.appendChild(e);return e}
function svgLayer(r){var s=E.svg('svg',{width:1920,height:1080,viewBox:'0 0 1920 1080',class:'ov'});r.appendChild(s);return s}

/* While a hands-on moment is open, the YOUR TURN bar needs room at the top, so scenes with d.shift slide their picture down a little. */
var DY=112;
function shifted(f){return function(HL,ctx,api){var w=h('div',{class:'hx',style:'top:'+DY+'px'}),a={};for(var k in api)a[k]=api[k];a.xy=function(e){var q=api.xy(e);return[q[0],q[1]-DY]};HL.appendChild(w);f(w,ctx,a)}}
function slide(c,on){c.mv.style.transform='translateY('+DY*glide(c,'dy',on?1:0,.3)+'px)'}
function scene(d){var n=d.lines.length;
  E.scene({id:d.id,concept:d.chapter,chapter:d.chapter,lines:d.lines,cards:d.cards,pre:d.pre||{},tail:d.tail,
    hands:(d.hands||[]).map(function(x){return{kind:'custom',next:x.late,prompt:x.prompt||'',at:function(L){return x.before>=n?L.end-(x.late?.75:1):L[x.before]-.45},build:d.shift&&!x.late?shifted(x.build):x.build,solve:x.solve}}),
    build:function(c){['leftn','keep'].forEach(function(k){$('#stage').classList.toggle(k,!!d[k])});var r=c.root=h('div',{class:'full'});c.el.appendChild(r);d.build(c,r)},update:d.update})}
function isLive(k){return !!(E._hand&&E._hand.key===k)}
/* the learner decides when to move on: a plain button, no YOUR TURN bar */
function goOn(id,i,label,extra){return{before:99,late:1,solve:function(){},build:function(HL){
  HL.querySelector('.hprompt').hidden=true;var key=id+':'+i,w=h('div',{class:'hdone'}),b=h('button',{class:'btn pri gobtn'+(label==='Finish'?' fin':'')},label+' <span aria-hidden="true">▶</span>');
  if(extra)extra(w);w.appendChild(b);HL.appendChild(w);
  b.onclick=function(){b.disabled=true;S.hands[key]=1;E.sfx('pop');E.drawBar();E.save();E.closeHand();if(label==='Finish')S.t=E.total()-.03;E.play()};setTimeout(function(){try{b.focus({preventScroll:true})}catch(e){}},60)}}}
/* a gentle nudge when the learner stops: the YOUR TURN bar moves, and says `msg` if the script gives one */
function nudge(key,sec,api,msg){var t=0;function arm(){clearTimeout(t);t=setTimeout(function(){if(!isLive(key)||$('#hands').classList.contains('won'))return;
    if(msg)api.hint(msg);var p=$('#hands .hprompt');if(p){p.classList.remove('bump');void p.offsetWidth;p.classList.add('bump')}arm()},sec*1000)}
  $('#hands').firstChild&&$('#hands').addEventListener('pointerdown',function f(){if(!isLive(key)){$('#hands').removeEventListener('pointerdown',f);return}arm()});arm()}
function focusOn(b){setTimeout(function(){try{b.focus({preventScroll:true})}catch(e){}},60)}

/* ============================ SCREEN 01 ============================
   build(c,r) puts the pictures in r once. update(t,L,c) places everything for scene time t and nothing else, so seeking always
   shows the right picture. Tie each movement to a spoken word: word(L,'first',0,'closes') is the moment line 1 says "closes".
   L[i] = when line i starts. hands: {before:<line>,prompt,build(HL,ctx,api),solve()}; before:99 = after the last line.
   In a hand: api.finish(text) when solved, api.hint(text) for a wrong try. Every wrong try needs its own specific text.
   `chapter` is the script's screen title. It is also the number's name in the index. */
scene({id:'first',chapter:'TODO-TOPIC title of SCREEN 01',
 lines:['TODO-TOPIC one idea in one or two sentences, at most twenty-five words.'],
 cards:[{at:0,k:'TODO-TOPIC',t:'TODO-TOPIC'}],
 build:function(c,r){c.bg=pic(r,'TODO-TOPIC',[0,0,1920,1080]);c.bg.alt='TODO-TOPIC what the picture shows'},
 update:function(t,L,c){c.bg.style.transform='scale('+(1+.03*lin(t,0,L.end))+')'},
 hands:[goOn('first',0,'Start exploring',function(w){var b=h('button',{class:'btn ghost gobtn'},'↺ Replay');b.onclick=function(){E.closeHand();E.seekScene('first',.06);E.play()};w.appendChild(b)})]});

/* ============================ FINAL SCREEN: the recap ============================
   The end screens and the congratulations come from the shared player. Do not build them here. */
scene({id:'recap',chapter:'TODO-TOPIC title of the FINAL SCREEN',tail:1,
 lines:['TODO-TOPIC recap, ending with a short link to the next @@NEXT@@.'],
 cards:[{at:0,k:'Recap',t:'TODO-TOPIC'}],
 build:function(c,r){},update:function(t,L,c){},
 hands:[goOn('recap',0,'Finish')]});

E.scenes.forEach(function(s){s.topic=@@TOPIC@@});
})();
