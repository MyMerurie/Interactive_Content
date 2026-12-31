window.JSOBS=()=>JOBS.filter(j=>j.st==='wait'||j.st==='run').map(j=>j.name+':'+(j.k||0)+'/'+j.spp).join(' ');
window.wait=async(ms=50000)=>{const T=Date.now();while(JSOBS()&&Date.now()-T<ms)await new Promise(r=>setTimeout(r,200));return LOG.splice(0).join('\n')+' | open '+JSOBS()};
window.BENCH=o=>Object.assign({scene:'bench',w:1920,h:1200,cp:[0,2.2,16],ct:[0,0,0],fov:.1875,key:[1.0,.72,0]},o);
window.DESK=o=>Object.assign({scene:'deskp',w:1920,h:1080,cp:[0,1.3,11],ct:[0,.12,0],fov:.245,key:[1.05,.8,0]},o);
window.PORT=(v,o)=>Object.assign({scene:'port',w:760,h:860,cp:[0,-.25,7.5],ct:[0,-.42,0],fov:.187,key:[1.15,.75,0],def:v?'VOLTA|TURN (-.34)|BROW .030|BROWC vec3(.16,.14,.13)|IRIS vec3(.10,.05,.02)|HAIR vec3(.42,.41,.40)|COAT vec3(.018,.028,.070)|VEST vec3(.62,.55,.40)|WALL vec3(.16,.085,.045)':'TURN .34|BROW .024|BROWC vec3(.20,.17,.15)|IRIS vec3(.05,.09,.12)|HAIR vec3(.72,.70,.66)|COAT vec3(.17,.035,.030)|VEST vec3(.60,.46,.20)|WALL vec3(.035,.10,.075)'},o);
window.SPR=(id,o)=>Object.assign({scene:'sprite',def:'ID '+id,key:[1.15,.8,0]},{1:{name:'cell',w:420,h:920,cp:[-1.2,1.2,8],ct:[0,.10,0],fov:.158},2:{name:'arc',w:760,h:600,cp:[0,.4,8],ct:[0,.22,0],fov:.120},3:{name:'paper',w:900,h:420,cp:[0,4.2,8],ct:[0,.0,0],fov:.077},4:{name:'lemon',w:620,h:460,cp:[0,1.6,8],ct:[.03,0,0],fov:.105}}[id],o);

/* Class 8 Maths 4.5 geoboard (geoboard.glsl). GEO: the board from above, for a cut-out. GEOHERO: on a table with its bands. GEOTABLE: the empty table with four stands. */
window.GEO=o=>Object.assign({scene:'geoboard',name:'geoboard',w:1400,h:1400,cp:[0,35,.01],ct:[0,0,0],fov:.1475,key:[1.15,.8,0]},o);
window.GEOHERO=o=>Object.assign({scene:'geoboard',def:'HERO 1',name:'geohero',w:1920,h:1080,cp:[-1.6,13.5,12.5],ct:[-3.15,-.2,.15],fov:.275,key:[1.1,.8,0]},o);
window.GEOTABLE=o=>Object.assign({scene:'geoboard',def:'TABLE 1|SX -7.3|SZ .4|SP 2.80',name:'geotable',w:1920,h:1080,cp:[0,4.6,20],ct:[0,2.7,0],fov:.265,key:[1.05,.85,0]},o);
/* GEOSHELF: a wooden shelf with five stands, 240 pixels apart, for the last screen of the CORE package. */
window.GEOSHELF=o=>Object.assign({scene:'geoboard',def:'SHELF 1|SX -8.05|SZ .4|SP 2.34',name:'geoshelf',w:1920,h:1080,cp:[0,4.6,20],ct:[0,2.7,0],fov:.265,key:[1.05,.85,0]},o);

/* Lessons on graphs (graphdesk.glsl): GRAPHDESK the sheet from above, GRAPHBOARD the chalkboard, GRAPHRULER the ruler for a cut-out, GRAPHHERO a title picture. Pack them with graph_pack.py. */
window.GRAPHDESK=o=>Object.assign({scene:'graphdesk',def:'MODE 1',name:'graphdesk',w:1920,h:1080,cp:[0,35,.01],ct:[0,0,0],fov:.18,key:[1.15,.8,0]},o);
window.GRAPHBOARD=o=>Object.assign({scene:'graphdesk',def:'MODE 2',name:'graphboard',w:1920,h:1080,cp:[0,0,35],ct:[0,0,0],fov:.18,key:[1.05,.85,0]},o);
window.GRAPHRULER=o=>Object.assign({scene:'graphdesk',def:'MODE 3',name:'graphruler',w:1800,h:180,cp:[0,35,.01],ct:[0,0,0],fov:.0146,key:[1.15,.8,0]},o);
window.GRAPHHERO=o=>Object.assign({scene:'graphdesk',def:'MODE 4',name:'graphhero',w:1920,h:1080,cp:[-1.6,13.5,12.5],ct:[-3.05,-.2,.35],fov:.285,key:[1.1,.8,0]},o);
/* GRAPHCORK: a cork board with a thread between two brass pins. GRAPHTWO: the title picture with only (0, 1), (3, 7) and the line. */
window.GRAPHCORK=o=>Object.assign({scene:'graphdesk',def:'MODE 5',name:'graphcork',w:1920,h:1080,cp:[0,0,35],ct:[0,0,0],fov:.18,key:[1.05,.85,0]},o);
window.GRAPHTWO=o=>GRAPHHERO(Object.assign({def:'MODE 4|TWO 1',name:'graphtwo'},o));
/* GRAPHPINS: the cork board without a thread. GRAPHCARD: one blank pinned card for a cut-out. GRAPHBOOK: an open blank register from above. GRAPHCLUE: title picture, four pinned cards joined by threads. */
window.GRAPHPINS=o=>GRAPHCORK(Object.assign({def:'MODE 5|EMPTY 1',name:'graphpins'},o));
window.GRAPHCARD=o=>Object.assign({scene:'graphdesk',def:'MODE 7',name:'graphcard',w:900,h:560,cp:[0,0,35],ct:[0,0,0],fov:.040,key:[1.05,.85,0]},o);
window.GRAPHBOOK=o=>GRAPHDESK(Object.assign({def:'MODE 6',name:'graphbook'},o));
window.GRAPHCLUE=o=>GRAPHCORK(Object.assign({def:'MODE 5|CARDS 1',name:'graphclue',cp:[-1.5,-7.5,21],ct:[-5.0,.35,0],fov:.255},o));
/* GRAPHSAND: five pebbles on sand from above, room on the right. GRAPHSHORE: title picture of the same pebbles. */
window.GRAPHSAND=o=>GRAPHDESK(Object.assign({def:'MODE 8',name:'graphsand'},o));
window.GRAPHSHORE=o=>GRAPHHERO(Object.assign({def:'MODE 8|SEEN 1',name:'graphshore'},o));
/* GRAPHRAMP: a gentle and a steep plank on two crates, empty wall above. GRAPHSLOPE: title picture of the same ramps. GRAPHTILES: 1, 3, 5 and 7 clay tiles from above, empty cement above them. */
window.GRAPHRAMP=o=>GRAPHCORK(Object.assign({def:'MODE 9',name:'graphramp',cp:[0,3.5,30],fov:.21},o));
window.GRAPHSLOPE=o=>GRAPHCORK(Object.assign({def:'MODE 9',name:'graphslope',cp:[-15,3.5,26],ct:[-8.0,-1.6,0],fov:.215},o));
window.GRAPHTILES=o=>GRAPHDESK(Object.assign({def:'MODE 10',name:'graphtiles'},o));
