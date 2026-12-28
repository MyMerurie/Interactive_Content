/* @@CLASS_LABEL@@, Chapter @@CHAPTER@@. Topic @@TOPIC@@: @@TITLE@@.
   Source: TODO-TOPIC name the curriculum text and the approved script (Reference Pack, R-SRC).
   Reference lesson followed: electricity/ (Class 10 Science Ch 11 Topic 1). Read SCORM_DEVELOPMENT_GUIDELINES.md Sections 26 and 27 first.
   Every "TODO-TOPIC" below must be replaced before a release build: tools/build_zip.py refuses to build while one remains. */
(function(){
var A=window.ART,F=window.FIG||{},C=A.C;

/* ---------------- 1. TOPIC: everything the shell (boot.js) shows around the video ---------------- */
window.TOPIC={n:@@TOPIC@@,code:'@@CODE@@',crumb:'@@CRUMB@@',kicker:'@@KICKER@@',
 badge:'⭐',minutes:10,title:'@@TITLE_JS@@',titleSize:92,
 sub:'TODO-TOPIC one or two sentences that make the learner curious about this topic.',
 tiers:{I:['TODO-TOPIC what Intensive adds','TODO-TOPIC second point','TODO-TOPIC third point'],
        C:['TODO-TOPIC what Core does','TODO-TOPIC second point','TODO-TOPIC third point'],
        A:['Everything on the Core path','TODO-TOPIC extra thinking','TODO-TOPIC extra challenge']},
 checkpoint:{id:'@@CHECKPOINT_ID@@',button:'Start practice',title:'Practice Round: @@TITLE_JS@@',
  topics:['TODO-TOPIC concept 1','TODO-TOPIC concept 2'],
  mix:{I:[70,20,10],C:[50,30,20],A:[30,40,30]}},
 endTitle:'Topic Complete: @@TITLE_JS@@',
 takeaways:['TODO-TOPIC key takeaway 1','TODO-TOPIC key takeaway 2'],
 nextTopic:'TODO-TOPIC name of the next topic',endNote:"You've completed Topic @@TOPIC@@. TODO-TOPIC one line that points to the next topic.",
 hero:A.text(600,400,'TODO-TOPIC replace with a hero picture from the image library',{size:44})};

var BG='paper';
function slot(id){return '<g id="'+id+'"></g>'}

/* ---------------- 2. Scenes, in teaching order ----------------
   One scene = one screen of the video. lines[] is the narration AND the captions (one clip per line).
   Picture art comes only from the project image library (assets/img/); draw nothing from scratch. */

/* SCREEN 01 · Why this topic matters (a hook, then a tap-to-explore hands-on) */
K.scene({id:'intro',chapter:'TODO-TOPIC chapter name',bg:BG,
 art:A.g(A.text(600,380,'TODO-TOPIC picture(s) from the image library',{size:40}),0),
 lines:['TODO-TOPIC first narration line. One or two sentences, written to be spoken aloud.',
  'TODO-TOPIC second narration line.'],
 cards:[{at:1,k:'Key idea',t:'TODO-TOPIC one sentence the learner must remember.'}],
 hands:[{tap:1,show:'quiet',prompt:'TODO-TOPIC tell the learner what to tap',miss:'Tap one of the highlighted spots.',cos:'sci',
  spots:[[300,300,150,1,'','Spot A'],[900,300,150,1,'','Spot B']],win:function(){return 'TODO-TOPIC short confirmation.'}}]});

/* SCREEN 02 · Teach one idea: a predict hand-on, then an activity after the scene */
K.choice('check1',{kind:'Check it',title:'TODO-TOPIC question title',cos:'sci',
 q:'TODO-TOPIC the question',
 options:[{t:'TODO-TOPIC right answer',ok:1,win:'TODO-TOPIC why it is right.'},{t:'TODO-TOPIC wrong answer',why:'TODO-TOPIC why it is not.'}]});
K.scene({id:'concept',chapter:'TODO-TOPIC chapter name',bg:BG,
 art:A.g(A.text(600,380,'TODO-TOPIC figure for this idea',{size:40}),0),
 lines:['TODO-TOPIC narration that sets up the idea.','TODO-TOPIC narration that gives the answer.'],
 hands:[K.choiceHand(1,{prompt:'Predict: TODO-TOPIC what will happen?',cos:'sci',
  options:[{t:'TODO-TOPIC option 1',ok:1,fb:'Right. TODO-TOPIC reason.'},{t:'TODO-TOPIC option 2',fb:'Look again. TODO-TOPIC clue.'}]})],
 activity:'check1'});

/* SCREEN LAST-1 · Practice checkpoint (hand-over to the platform question bank; keep as is) */
K.scene({id:'practice',chapter:'Practice Round: @@TITLE_JS@@',bg:BG,
 art:A.g(A.board(120,120,960,520,'#fffdf4')+A.text(600,215,'What you can now explain',{size:42}),0),
 lines:['TODO-TOPIC one line recapping what the learner has learnt.',
  'Now let us check how well these ideas have settled. Answer the questions that follow. Take your time and read each one carefully.'],
 activity:'checkpoint'});

/* FINAL SCREEN · Topic complete (recap + a bridge to the next topic) */
K.scene({id:'done',chapter:'Topic Complete: @@TITLE_JS@@',bg:BG,
 art:A.g(A.text(600,380,'TODO-TOPIC closing picture',{size:40}),0),
 lines:['Well done. TODO-TOPIC recap in two sentences.','TODO-TOPIC one question that leads into the next topic.'],
 cards:[{at:0,k:'Key takeaways',list:[[0,'TODO-TOPIC takeaway 1'],[1,'TODO-TOPIC takeaway 2']]},
  {at:1,k:'Next topic',kind:'gold',t:'TODO-TOPIC next topic name'}]});

E.scenes.forEach(function(s){s.topic=@@TOPIC@@});
})();
