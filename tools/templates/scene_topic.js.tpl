/* @@PACKAGE_ID@@
   @@CLASS_LABEL@@, Chapter @@CHAPTER@@: @@NCERT_CHAPTER@@. Topic @@TOPIC@@: @@TITLE@@. Part @@PART@@ of @@PARTS@@. @@PATH_LABEL@@ package.
   Source: SCRIPT.md in this package folder, and the NCERT pages recorded in topic.json.
   Read CLAUDE.md Sections 27 and 28 first. On-screen text and feedback are the script's wording; lines marked "added" cover
   an answer the script does not list. Narration says numbers and symbols in words, because voice and captions share it. */
(function(){
'use strict';
var h=E.h,S=E.S,IMG=E.IMG,A=E.ACTS,tw=E.tw,lin=E.lin,clamp=E.clamp,lerp=E.lerp;

/* This package is always the @@PATH_LABEL@@ path: no path chooser. Do not remove. */
SCORM.launchTier=function(){return '@@TIER@@'};
/* SCORM 1.2 has no 'other' interaction type */
(function(){var f=SCORM.interaction;SCORM.interaction=function(id,type,r,res,c){f(id,type==='other'?'performance':type,r,res,c)}})();

window.TOPIC={n:@@TOPIC@@,code:'@@CODE@@',crumb:'@@CRUMB@@',kicker:'@@KICKER@@',
 badge:'',minutes:10,title:'@@TITLE_JS@@',titleSize:104,
 sub:'TODO-TOPIC the opening hook from the script header.',
 endTitle:'@@TITLE_JS@@',
 takeaways:['TODO-TOPIC key takeaway 1','TODO-TOPIC key takeaway 2','TODO-TOPIC key takeaway 3'],
 nextTopic:'TODO-TOPIC exact name of the next @@NEXT@@',endNote:'',
 hero:''};

/* ---------- helpers ---------- */
var LINES={};
function cue(L,id,i,k){var n=(window.NARRATION||{})[id+'_'+(i+1)],d=L.d[i];return L[i]+(n&&n.cue&&n.cue[k]!=null?n.cue[k]:d*k/4)}
function ce(id,i,k,add){var n=(window.NARRATION||{})[id+'_'+(i+1)];return [i,(n&&n.cue&&n.cue[k]!=null?n.cue[k]:0)+(add||0)]}
function css(e,o){for(var k in o)e.style[k]=o[k];return e}
function op(e,v){e.style.opacity=v;e.style.visibility=v>.002?'visible':'hidden'}
function scene(d){
  LINES[d.id]=d.lines;
  var hands=(d.hands||[]).map(function(x){return{kind:'custom',prompt:x.prompt,at:function(L){return x.before>=d.lines.length?L.end-.5:L[x.before]-.45},build:x.build,solve:x.solve}});
  E.scene({id:d.id,intro:d.intro,concept:d.intro?'':d.chapter,chapter:d.chapter,lines:d.lines,cards:d.cards,hands:hands,pre:{},activity:d.activity,speak:d.speak,tail:d.tail,
    build:function(c){var r=c.root=h('div',{class:'full'});c.el.appendChild(r);d.build(c,r)},update:d.update})}
/* a picture the camera can move over; it always covers the whole screen */
function shot(r,src,w,hh,alt){var i=h('img',{class:'shot',src:IMG+src,alt:alt||'',draggable:'false',width:w,height:hh});r.appendChild(i);
  i.cam=function(fx,fy,s,cx,cy){cx=cx==null?960:cx;cy=cy==null?540:cy;s=Math.max(s,1920/w,1080/hh);var x=clamp(cx-fx*w*s,1920-w*s,0),y=clamp(cy-fy*hh*s,1080-hh*s,0);i._m=[x,y,s];i.style.transform='translate('+x+'px,'+y+'px) scale('+s+')'};
  i.pt=function(px,py){return[i._m[0]+px*w*i._m[2],i._m[1]+py*hh*i._m[2]]};i.cam(.5,.5,0);return i}
function veil(r,bg){var v=h('div',{class:'veil',style:'background:'+bg});r.appendChild(v);return v}

/* ============================ INTRODUCTION ============================
   Plays after "Start the lesson" and has no number: the topic name, then the learning objectives, animated. 20 seconds at most (27.16). */
scene({id:'intro',intro:true,chapter:'Introduction',lines:['TODO-TOPIC the topic name.','TODO-TOPIC In this lesson, you will ... (two or three learning objectives).'],
 build:function(c,r){},update:function(t,L,c){}});

/* ============================ SCREEN 01 ============================
   build(c,r) puts the pictures in r once. update(t,L,c) places them for scene time t, so seeking always shows the right frame.
   L[i] = when line i starts, cue(L,'<id>',i,k) = when its sentence k starts. Cards take at:ce('<id>',i,k).
   hands: {before:<line>,prompt,win,build(HL,ctx,api),solve()}; call api.finish(text) when solved, api.hint(text) for a wrong try. */
scene({id:'first',chapter:'TODO-TOPIC title of SCREEN 01',lines:['TODO-TOPIC first paragraph of the narration.'],
 cards:[{at:0,k:'TODO-TOPIC',t:'TODO-TOPIC'}],
 build:function(c,r){c.bg=shot(r,'TODO-TOPIC.webp',1920,1080,'TODO-TOPIC what the picture shows')},
 update:function(t,L,c){c.bg.cam(.5,.5,1)}});

/* An activity is a function that draws its panel, with its wording in .info so the checks and the time estimate can read it:
   A.name=function(panel,api){var o=A.name.info,f=K.frame(panel,api,{kind:o.kind,title:o.title,sub:o.sub,check:'Check'}); ... K.finish(f,api,{win:o.win},wrongs)};
   A.name.info={kind:'Sort',title:'...',sub:'the full instruction',hint:'...',win:'...',seconds:40}; */

/* ============================ FINAL SCREEN ============================ */
scene({id:'done',chapter:'Part Complete',lines:['TODO-TOPIC recap, ending with a question that leads to the next @@NEXT@@.'],
 cards:[{at:0,k:'Recap',n:1,t:'TODO-TOPIC'}],
 build:function(c,r){},update:function(t,L,c){}});

E.scenes.forEach(function(s){s.topic=@@TOPIC@@});
/* This lesson is one part of a topic, so the shell's end screen is reworded. It is wrapped after boot.js has run. */
window.addEventListener('load',function(){var end=E.onEnd;E.onEnd=function(){end();var d=document.querySelector('#front .title');if(!d)return;d.classList.add('endscr');
  var c=d.firstChild.children;c[0].outerHTML='<div class="badge3"></div>';c=d.firstChild.children;c[1].textContent='Part complete';c[2].textContent='@@CHAPTER@@.@@TOPIC@@ @@TITLE@@ · Part @@PART@@';
  var b=d.querySelector('p b');if(b)b.textContent='Next:'}});
})();
