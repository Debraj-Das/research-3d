<!-- 360 Product Viewer -->
<div class="cloudimage-360"
     data-folder="https://raw.githubusercontent.com/Debraj-Das/3d-viewer/refs/heads/master/img/milano/"
     data-filename="product-{index}.jpg"
     data-amount="72"
     data-autoplay="true"
     data-speed="150"
     data-drag-speed="150"
     style="max-width:600px; height:300px; margin:auto;">
</div>

<script>
(function loadCI360(){
  if (window.CI360) { CI360.init(); return; }
  if (window.__ci360Loading) return;
  window.__ci360Loading = true;
  var s = document.createElement('script');
  s.src = 'https://cdn.scaleflex.it/plugins/js-cloudimage-360-view/3.0.0/js-cloudimage-360-view.min.js';
  s.onload = function(){
    window.__ci360Loading = false;
    if (window.CI360) { CI360.init(); }
  };
  document.head.appendChild(s);
})();
</script>
