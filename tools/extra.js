(function(){
var d=document;d.documentElement.classList.add('js');
// mobile menu
d.querySelectorAll('.burger').forEach(function(b){
  var m=b.closest('.block-header-layout-mobile'),p=m&&m.querySelector('.block-header-layout-mobile__dropdown');
  if(!p)return;b.setAttribute('aria-expanded','false');b.setAttribute('aria-label','Menu');
  b.addEventListener('click',function(){var o=p.classList.toggle('block-header-layout-mobile__dropdown--open');b.classList.toggle('burger--open',o);b.setAttribute('aria-expanded',o)});
});
// entrance motion
var els=d.querySelectorAll('.transition');
function on(e){e.setAttribute('data-animation-state','active');e.querySelectorAll('[data-animation-role]').forEach(function(x){x.classList.add('loaded');x.setAttribute('data-animation-state','active')})}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(a){a.forEach(function(x){if(x.isIntersecting){on(x.target);io.unobserve(x.target)}})},{rootMargin:'0px 0px 80px 0px'});els.forEach(function(e){io.observe(e)})}else els.forEach(on);
// YouTube: load the player on tap
d.querySelectorAll('.video').forEach(function(v){
  var b=v.querySelector('.video__play--youtube');if(!b)return;b.setAttribute('aria-label','Play video');
  v.addEventListener('click',function(){var f=d.createElement('iframe');f.className='video__frame';f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0';f.allow='autoplay; encrypted-media; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';f.src='https://www.youtube-nocookie.com/embed/9O_0gIe-U5A?autoplay=1';v.replaceChildren(f)},{once:true});
});
// contact form: hands the message to WhatsApp
var F=d.querySelector('form[name="Contact form"]');
if(F){
  var g=function(i){return d.getElementById(i).value.trim()},btn=F.querySelector('button'),err=d.createElement('p');err.className='form-err';err.setAttribute('role','alert');btn.before(err);
  var n=d.createElement('p');n.className='wa-note';n.textContent='This opens WhatsApp with your message ready to send.';btn.after(n);
  F.addEventListener('submit',function(e){e.preventDefault();
    var em=g('Short answer email'),ms=g('Paragraph');
    if(!/^\S+@\S+\.\S+$/.test(em)||!ms){err.textContent='Please add your email address and a message.';return}
    err.textContent='';
    location.href='https://wa.me/2348033526529?text='+encodeURIComponent('Hi Joshua,\n\n'+ms+'\n\nName: '+(g('Name')+' '+g('Last name')).trim()+'\nEmail: '+em);
  });
}
})();
