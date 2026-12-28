/* Figures for @@PACKAGE_ID@@.
   Each figure is a function that returns an SVG string on a 1200 x 800 canvas (CLAUDE.md Section 27.9):
     - place approved pictures from assets/img; keep diagrams accurate, uncluttered and readable at a glance
     - keep anything that must stay visible at x < 1160, because cards sit on the right
     - animated parts depend only on the time passed in, so seeking always shows the right frame
     - put animated parts after the marker <!--dyn-->, so the pictures are not redrawn every frame
   Example:
     FG.f01=function(o){return '<image href="assets/img/my_picture.webp" x="300" y="150" width="600" height="450"/><!--dyn-->'+ART.text(600,700,'t = '+o.t.toFixed(1),{size:36})};
   List every picture in ASSET_INVENTORY.md. */
(function(){
var FG=window.FIG={};
})();
