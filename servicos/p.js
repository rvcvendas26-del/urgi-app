(function(){var d=document,q=function(s){return[].slice.call(d.querySelectorAll(s))};
var n=d.querySelector('.nav'),f=d.querySelector('.fx'),h=d.querySelector('.hero .big');
if('IntersectionObserver'in window){new IntersectionObserver(function(e){f.classList.toggle('on',!e[0].isIntersecting)}).observe(h);
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});q('.rv').forEach(function(e){io.observe(e)})}else{f.classList.add('on');q('.rv').forEach(function(e){e.classList.add('in')})}
addEventListener('scroll',function(){n.classList.toggle('sc',scrollY>30)},{passive:true});
var c=d.querySelector('.ch');if(!c||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var b=q('.bu'),ev=q('.ev'),i=0,t,M=[0,0,1,1,2,3];
function go(){if(i>=b.length){i=0}if(i===0)b.forEach(function(x){x.hidden=true;x.classList.remove('n')});if(i===0){b[0].hidden=false;i=1}b[i].hidden=false;b[i].classList.add('n');var k=M[i];ev.forEach(function(x,j){x.classList.toggle('on',j===k);x.classList.toggle('ok',j<k||i===b.length-1)});i++;t=setTimeout(go,i===b.length?4200:1700)}
new IntersectionObserver(function(e){clearTimeout(t);if(e[0].isIntersecting)go()},{threshold:.2}).observe(c)})();
