/* @@PACKAGE_ID@@
   @@CLASS_LABEL@@, Chapter @@CHAPTER@@, Topic @@TOPIC@@: @@TITLE@@. Part @@PART@@ of @@PARTS@@. @@PATH_LABEL@@ package.
   Source: SCRIPT.md in this package folder, and the NCERT pages recorded in topic.json.
   Read CLAUDE.md Sections 27 and 28 before writing. This package is one path only: no path chooser, no "tiers".
   Replace every "TODO-TOPIC". See what is left with:  python tools/build_zip.py --topic <this folder> --allow-placeholders --allow-silent

   How a scene works
     id         short lowercase name; clips are named <id>_1.mp3, <id>_2.mp3 ... in the order of lines[]
     chapter    name in the chapters list
     concept    title in the numbered concept index. Put it on the first scene of each concept only; never type numbers
     lines      the narration AND the captions, one clip per line. At most about 35 words. Say numbers and symbols in words
     cards      text on the right. at = the line it appears with
     hands      moments where the video waits for the learner. The number is the line it opens before
     activity   a full-panel exercise after the scene
   Pictures come from assets/img through figs.js, are approved, and are listed in ASSET_INVENTORY.md. */
(function(){
var A=window.ART,F=window.FIG||{};

/* This package is always the @@PATH_LABEL@@ path. The shared engine asks SCORM.launchTier() which path to play. Do not remove. */
SCORM.launchTier=function(){return '@@TIER@@'};

/* ---------------- 1. Title screen and end screen ---------------- */
window.TOPIC={n:@@TOPIC@@,code:'@@CODE@@',crumb:'@@CRUMB@@',kicker:'@@KICKER@@',
 badge:'⭐',minutes:10,title:'@@TITLE_JS@@',titleSize:92,
 sub:'TODO-TOPIC the opening hook from the script header: one sentence that makes the learner curious.',
 endTitle:'@@TITLE_JS@@',
 takeaways:['TODO-TOPIC key takeaway 1','TODO-TOPIC key takeaway 2','TODO-TOPIC key takeaway 3'],
 nextTopic:'TODO-TOPIC exact name of the next @@NEXT@@',endNote:'TODO-TOPIC one line that points to the next @@NEXT@@.',
 hero:A.text(600,400,'TODO-TOPIC hero picture',{size:44})};

var BG='paper';
function pic(what){return A.g(A.text(600,380,what,{size:40}),0)}   /* placeholder picture: replace each call with a figure from figs.js */

/* ================= INTRODUCTION =================
   Plays after "Start the lesson" and has no number: the topic name, then the learning objectives, animated. 20 seconds at most (27.16). */
K.scene({id:'intro',intro:true,chapter:'Introduction',bg:BG,art:pic('TODO-TOPIC the topic name and the learning objectives, animated'),
 lines:['TODO-TOPIC the topic name.','TODO-TOPIC In this lesson, you will ... (two or three learning objectives).']});

/* ================= SCREEN 01 · Hook: why it matters =================
   Opens on the big spoken-text screen (speak:1), then the learner taps to explore. */
K.scene({id:'why',concept:'TODO-TOPIC why it matters',chapter:'TODO-TOPIC why it matters',bg:BG,art:pic('TODO-TOPIC real-life pictures'),speak:1,
 lines:['TODO-TOPIC opening line, shown as big words while it is spoken.',
  'TODO-TOPIC link the idea to things the learner sees every day.',
  'TODO-TOPIC the question this lesson answers.'],
 cards:[{at:2,k:'Key idea',t:'TODO-TOPIC one sentence to remember.'}],
 hands:[{tap:2,show:'quiet',prompt:'TODO-TOPIC tap each picture to see how it uses this idea',
  miss:'TODO-TOPIC name the pictures that can be tapped.',win:'TODO-TOPIC what they have in common.',
  spots:[[300,380,150,1,'','TODO-TOPIC name of picture 1'],[900,380,150,1,'','TODO-TOPIC name of picture 2']],
  more:function(){return 'TODO-TOPIC now tap the other picture.'}}]});

/* ================= SCREEN 02 · Observe a concrete case: predict, then try =================
   The prediction comes first; the slider then lets the learner see what really happens. */
K.scene({id:'observe',concept:'TODO-TOPIC a familiar case',chapter:'TODO-TOPIC a familiar case',bg:BG,art:pic('TODO-TOPIC the object or event'),
 lines:['TODO-TOPIC describe the object or event.',
  'TODO-TOPIC ask what will happen.',
  'TODO-TOPIC say what happened and why.'],
 hands:[K.choiceHand(1,{prompt:'TODO-TOPIC predict: what will happen when ...?',
   options:[{t:'TODO-TOPIC right prediction',ok:1,fb:'TODO-TOPIC why this is right.'},
    {t:'TODO-TOPIC common wrong prediction',fb:'TODO-TOPIC a clue about what to look at.'}]}),
  {scrub:2,prompt:'TODO-TOPIC drag the slider from start to end and watch what changes',labels:['Start','End'],
   nudge:'TODO-TOPIC keep dragging to the end to see the result.',win:'TODO-TOPIC what the learner has just seen.'}]});
//@@IF INT

/* Intensive: one extra guided step before the definition */
K.scene({id:'observe_guide',chapter:'TODO-TOPIC a familiar case',bg:BG,art:pic('TODO-TOPIC the same picture with one part highlighted'),
 lines:['TODO-TOPIC walk through what happened, one small step at a time.']});
//@@END

/* ================= SCREEN 03 · Name the concept ================= */
K.scene({id:'define',concept:'TODO-TOPIC the concept',chapter:'TODO-TOPIC the concept',bg:BG,art:pic('TODO-TOPIC picture of the concept'),
 lines:['TODO-TOPIC lead in to the definition.','TODO-TOPIC the definition, exactly as in NCERT.'],
 cards:[{at:1,k:'Definition',t:'TODO-TOPIC the term',b:'TODO-TOPIC the definition, exactly as in NCERT.'}]});

/* ================= SCREEN 04 · Classify or apply =================
   sub states the task and the actual sorting rule. Every card has a why that explains the mistake. */
var HINT='TODO-TOPIC a clue that helps without giving the answer.';
//@@IF CORE,ACC
K.sort('classify1',{kind:'Sort and classify',title:'TODO-TOPIC title of the task',
 sub:'TODO-TOPIC drag each card into a box. State what makes a card belong in each box.',
 hint:HINT,win:'TODO-TOPIC the rule the learner has just used.',
 bins:[{t:'TODO-TOPIC box 1',k:'a'},{t:'TODO-TOPIC box 2',k:'b'}],
 items:[{t:'TODO-TOPIC card 1',b:'a',why:'TODO-TOPIC why it belongs in box 1.'},{t:'TODO-TOPIC card 2',b:'b',why:'TODO-TOPIC why it belongs in box 2.'},
  {t:'TODO-TOPIC card 3',b:'a',why:'TODO-TOPIC why it belongs in box 1.'},{t:'TODO-TOPIC card 4',b:'b',why:'TODO-TOPIC why it belongs in box 2.'}]});
//@@END
//@@IF INT
/* Intensive: the same task in two smaller steps, with the hint on screen from the start (say) */
K.sort('classify1',{kind:'Sort and classify',title:'TODO-TOPIC title of the task, first two cards',
 sub:'TODO-TOPIC drag each card into a box. State what makes a card belong in each box.',
 say:'Hint: '+HINT,hint:HINT,win:'TODO-TOPIC praise the rule used, then move on to the next two.',
 bins:[{t:'TODO-TOPIC box 1',k:'a'},{t:'TODO-TOPIC box 2',k:'b'}],
 items:[{t:'TODO-TOPIC card 1',b:'a',why:'TODO-TOPIC why it belongs in box 1.'},{t:'TODO-TOPIC card 2',b:'b',why:'TODO-TOPIC why it belongs in box 2.'}]});
K.sort('classify2',{kind:'Sort and classify',title:'TODO-TOPIC title of the task, last two cards',
 sub:'TODO-TOPIC drag each card into a box. State what makes a card belong in each box.',
 say:'Hint: '+HINT,hint:HINT,win:'TODO-TOPIC the rule the learner has just used.',
 bins:[{t:'TODO-TOPIC box 1',k:'a'},{t:'TODO-TOPIC box 2',k:'b'}],
 items:[{t:'TODO-TOPIC card 3',b:'a',why:'TODO-TOPIC why it belongs in box 1.'},{t:'TODO-TOPIC card 4',b:'b',why:'TODO-TOPIC why it belongs in box 2.'}]});
//@@END
K.scene({id:'classify',concept:'TODO-TOPIC sort them out',chapter:'TODO-TOPIC sort them out',bg:BG,art:pic('TODO-TOPIC the cards'),
 lines:['TODO-TOPIC explain the task and the rule before the panel opens.'],activity:'classify1'});
//@@IF INT
K.scene({id:'classify_more',chapter:'TODO-TOPIC sort them out',bg:BG,art:pic('TODO-TOPIC the other cards'),lines:[],activity:'classify2'});
//@@END

/* ================= SCREEN 05 · Clear a misconception =================
   The learner switches between the usual idea and the correct one. */
K.scene({id:'compare',concept:'TODO-TOPIC a common mix-up',chapter:'TODO-TOPIC a common mix-up',bg:BG,art:pic('TODO-TOPIC two views of the same thing'),
 lines:['TODO-TOPIC say what many people think.','TODO-TOPIC say what is really true, and why.'],
 cards:[{at:1,k:'Remember',kind:'safety',t:'TODO-TOPIC the corrected idea.'}],
 hands:[K.viewsHand(2,{prompt:'TODO-TOPIC tap both buttons to compare the two views',views:[['a','TODO-TOPIC view 1'],['b','TODO-TOPIC view 2']],
  more:'TODO-TOPIC now look at the other view.',win:'TODO-TOPIC what is different between them.'})]});

/* ================= SCREEN 06 · Quantity and formula =================
   Delete this screen when the topic has no quantity. */
K.numeric('convert',{kind:'Work it out',title:'TODO-TOPIC title of the task',
 sub:'TODO-TOPIC what to calculate, where to type it, and in which unit.',
//@@IF INT
 say:'Hint: TODO-TOPIC the first step.',seq:true,
//@@END
 win:'TODO-TOPIC confirm the method.',
 rows:[{label:'TODO-TOPIC quantity =',unit:'TODO-TOPIC unit',answer:1,bad:'TODO-TOPIC the usual slip and how to avoid it.',hint:'TODO-TOPIC the calculation to do.'}]});
K.scene({id:'formula',concept:'TODO-TOPIC the formula',chapter:'TODO-TOPIC the formula',bg:BG,art:pic('TODO-TOPIC picture that shows the quantities'),
 lines:['TODO-TOPIC build the idea of the quantity.','TODO-TOPIC the formula in words, the way it is spoken.'],
 cards:[{at:1,k:'Equation',t:'TODO-TOPIC formula',b:'TODO-TOPIC what each letter means, with its unit.'}],activity:'convert'});

/* ================= SCREEN 07 · Worked example ================= */
K.scene({id:'example',concept:'TODO-TOPIC worked example',chapter:'TODO-TOPIC worked example',bg:BG,art:pic('TODO-TOPIC picture of the problem'),
 lines:['TODO-TOPIC read the textbook example.','TODO-TOPIC say what is given.','TODO-TOPIC solve it step by step.'],
 cards:[{at:0,k:'Example',b:'TODO-TOPIC the question.'},{at:1,n:1,k:'Given',t:'TODO-TOPIC values with units.'},{at:2,n:2,k:'Solution',t:'TODO-TOPIC the working.'}],
 hands:[K.numericHand(3,{prompt:'TODO-TOPIC now solve a similar one: type the answer and press Check',label:'TODO-TOPIC quantity =',unit:'TODO-TOPIC unit',answer:1,
  ok:'TODO-TOPIC confirm the method.',bad:'TODO-TOPIC the usual slip and how to avoid it.',hint:'TODO-TOPIC the calculation to do.'})]});
//@@IF ACC

/* Accelerate: one deeper question with a model answer */
K.scene({id:'deeper',chapter:'TODO-TOPIC think deeper',bg:BG,art:pic('TODO-TOPIC the same situation'),lines:[],
 hands:[K.thinkHand(0,{prompt:'TODO-TOPIC an open question that needs a reason, then tap to compare with a model answer',answer:'TODO-TOPIC the model answer.'})]});
//@@END

/* ================= SCREEN 08 · Real-world use ================= */
K.choice('use',{kind:'Use it',title:'TODO-TOPIC title of the question',q:'TODO-TOPIC a real situation, and exactly what the learner has to choose.',
//@@IF INT
 say:'Hint: TODO-TOPIC what to look at first.',
//@@END
 options:[{t:'TODO-TOPIC right answer',ok:1,win:'TODO-TOPIC why it is right.'},{t:'TODO-TOPIC wrong answer',why:'TODO-TOPIC what this answer misses.'},
  {t:'TODO-TOPIC another wrong answer',why:'TODO-TOPIC what this answer misses.'}]});
K.scene({id:'apply',concept:'TODO-TOPIC in real life',chapter:'TODO-TOPIC in real life',bg:BG,art:pic('TODO-TOPIC the tool or situation'),
 lines:['TODO-TOPIC introduce the tool or situation.','TODO-TOPIC show how the idea is used.'],activity:'use'});

/* ================= FINAL SCREEN · Recap and bridge ================= */
K.scene({id:'recap',concept:'Recap',chapter:'Recap',bg:BG,art:pic('TODO-TOPIC closing picture'),
 lines:['TODO-TOPIC the main ideas in two short sentences.','TODO-TOPIC a question that leads to the next @@NEXT@@?'],
 cards:[{at:0,k:'Key takeaways',list:[[0,'TODO-TOPIC takeaway 1'],[0,'TODO-TOPIC takeaway 2'],[0,'TODO-TOPIC takeaway 3']]},
  {at:1,k:'Next @@NEXT@@',kind:'gold',t:'TODO-TOPIC exact name of the next @@NEXT@@'}]});

E.scenes.forEach(function(s){s.topic=@@TOPIC@@});
})();
