/* KALÁ Group · landing pages · atribución, WhatsApp, formulario, cotizador y medición.
   Configuración por página en window.KALA (ver build_pages.py). */
(function(){
'use strict';
var K=window.KALA||{}, WA='523346535807', MAIL='scarrillo@kalagroup.com.mx';
var LEAD_URL='https://script.google.com/macros/s/AKfycbx_88Li2dE8ybqrjvpDoy4z9qravNvBhfufohWJ7tw-1jlheU8d4rkVsy2YSebBrh2v/exec';
var $=function(i){return document.getElementById(i)};
var q=new URLSearchParams(location.search);
var ls={get:function(k){try{return JSON.parse(localStorage.getItem(k)||'null')}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};

/* ---------- Atribución ----------
   Folio (no cambia de formato): KL-<FUENTE>-<CAMPAÑA>-<ANUNCIO>-<VISITA>. Lo lee el vendedor 24/7 con "Folio: KL-...".
   Interés (nuevo, aparte del folio): KL-<FUENTE>-<PRODUCTO de la página donde se contacta>.
   Se guardan por separado el primer contacto (campaña original y página inicial) y el último clic de anuncio. */
var SRC={google:'GA',adwords:'GA',meta:'ME',facebook:'ME',fb:'ME',instagram:'ME',ig:'ME',tiktok:'TT',linkedin:'LI',li:'LI',email:'EM',whatsapp:'WA'};
var clean=function(s){return (s||'').toUpperCase().normalize('NFD').replace(/[^A-Z0-9]/g,'')};
var ck=function(k){return (q.get(k)||'').replace(/[^A-Za-z0-9_\-.]/g,'').slice(0,200)};
function readTouch(){
  var src=(q.get('utm_source')||'').toLowerCase();
  if(!src){if(q.get('gclid')||q.get('gbraid')||q.get('wbraid'))src='google';else if(q.get('fbclid'))src='meta';else if(q.get('ttclid'))src='tiktok';else if(q.get('li_fat_id'))src='linkedin';}
  if(!src)return null;
  return {s:SRC[src]||clean(src).slice(0,2)||'OR',c:clean(q.get('utm_campaign')).slice(0,10)||'SC',a:clean(q.get('utm_content')||q.get('ad_id')).slice(-6)||'SA',
    k:(q.get('utm_term')||'').slice(0,40),m:(q.get('utm_medium')||'').slice(0,20),us:(q.get('utm_source')||'').slice(0,20),uc:(q.get('utm_campaign')||'').slice(0,60),ut:(q.get('utm_content')||'').slice(0,60),
    g:ck('gclid'),gb:ck('gbraid'),wb:ck('wbraid'),lp:location.pathname,t:Date.now()};
}
var D30=30*864e5, now=Date.now();
var touch=readTouch(), saved=ls.get('kala_touch'), first=ls.get('kala_first');
var vid=(Math.random().toString(36).slice(2,8)+'000000').slice(0,6).toUpperCase();
if(saved&&now-saved.t<D30){vid=saved.v||vid;if(!touch)touch=saved;}
if(!touch)touch={s:'OR',c:'WEB',a:'LANDING',k:'',lp:location.pathname,t:now};
touch.v=vid;ls.set('kala_touch',touch);
if(!first||now-first.t>D30){first={s:touch.s,c:touch.c,a:touch.a,lp:location.pathname,t:now};ls.set('kala_first',first);}
var pages=ls.get('kala_pages')||[];if(pages.indexOf(location.pathname)<0){pages.push(location.pathname);ls.set('kala_pages',pages.slice(-12));}
var REF='KL-'+touch.s+'-'+touch.c+'-'+touch.a+'-'+vid;
var INTEREST='KL-'+touch.s+'-'+(K.code||'GENERAL');
var fromGoogle=touch.s==='GA';
var tail='\n\nFolio: '+REF+'\nInterés: '+INTEREST;
var wa=function(t){return 'https://wa.me/'+WA+'?text='+encodeURIComponent(t+tail)};
var baseMsg=function(){return (fromGoogle&&K.msgG)?K.msgG:(K.msg||'Hola KALÁ, quiero cotizar un proyecto de mobiliario.')};

/* ---------- Medición ---------- */
var CONV={whatsapp_click:1,generate_lead:1,email_click:1};   // mismas acciones que ya contaban como conversión de Google Ads
function track(ev,extra){
  var p={ref:REF,source:touch.s,campaign:touch.c,ad:touch.a,interest:K.code||'GENERAL',page:location.pathname};
  if(extra)for(var k in extra)p[k]=extra[k];
  try{window.gtag&&gtag('event',ev,p)}catch(e){}
  try{if(CONV[ev]&&window.gtag&&!sessionStorage.getItem('kala_aw_conv')){sessionStorage.setItem('kala_aw_conv','1');gtag('event','conversion',{send_to:'AW-18646892480/A3dfCP_8gtEdEMD_w7tF',value:1.0,currency:'MXN',transaction_id:REF})}}catch(e){}
  try{if(window.fbq){if(ev==='generate_lead')fbq('track','Lead',p);else if(ev==='whatsapp_click')fbq('track','Contact',p);else fbq('trackCustom',ev,p)}}catch(e){}
  try{if(CONV[ev]&&window.lintrk&&window.KALA_LI_CONV)lintrk('track',{conversion_id:window.KALA_LI_CONV})}catch(e){}
}
var once={};function trackOnce(ev,extra){if(once[ev])return;once[ev]=1;track(ev,extra)}

/* ---------- Enlaces de WhatsApp y correo ---------- */
function setLinks(){
  var els=document.querySelectorAll('a[data-wa]');
  for(var i=0;i<els.length;i++){var a=els[i],m=a.getAttribute('data-msg');a.href=wa(m?('Hola KALÁ, '+m):baseMsg());}
  var ml=$('mailLink');if(ml)ml.href='mailto:'+MAIL+'?subject='+encodeURIComponent('Solicitud de propuesta KALÁ ['+REF+']')+'&body='+encodeURIComponent('Hola KALÁ, quiero una propuesta.\nNombre:\nEmpresa o institución:\nCiudad:\nPersonas o piezas:'+tail);
  var rf=$('refFoot');if(rf)rf.textContent='Folio '+REF+'.';
}
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a');if(!a)return;
  var go=a.getAttribute('data-go');
  if(go){e.preventDefault();var t=$(go);if(t){t.scrollIntoView({behavior:'smooth'});var f=t.querySelector('input');if(f&&go==='propuesta')setTimeout(function(){try{f.focus({preventScroll:true})}catch(x){}},600);}return;}
  var h=a.getAttribute('href')||'';
  if(h.indexOf('wa.me')>=0)track('whatsapp_click',{placement:a.getAttribute('data-wa')||'link'});
  else if(h.indexOf('mailto:')===0)track('email_click');
  else if(h.indexOf('tel:')===0)track('phone_click');
});

/* ---------- Soluciones vistas ---------- */
function watchSolutions(){
  if(!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){io.unobserve(en.target);track('view_project',{solution:en.target.getAttribute('data-sol')})}})},{threshold:.6});
  var c=document.querySelectorAll('[data-sol]');for(var i=0;i<c.length;i++)io.observe(c[i]);
}

/* ---------- Formulario ---------- */
function phone10(v){var t=(v||'').replace(/\D/g,'');if(t.length===13&&t.indexOf('521')===0)t=t.slice(3);else if(t.length===12&&t.indexOf('52')===0)t=t.slice(2);return /^[2-9]\d{9}$/.test(t)?t:''}
function initForm(){
  var f=$('f');if(!f)return;
  f.addEventListener('focusin',function(){trackOnce('form_start')});
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var n=$('f_nombre').value.trim(),tel=phone10($('f_tel').value),err=$('f_err'),btn=$('f_btn');
    if(!n){err.textContent='Escribe tu nombre.';$('f_nombre').focus();return}
    if(!tel){err.textContent='Escribe tu WhatsApp a 10 dígitos para poder contactarte.';$('f_tel').focus();return}
    err.textContent='';btn.disabled=true;btn.textContent='Enviando…';
    var v=function(i){var el=$(i);return el?el.value.trim():''};
    var body={origen:'formulario_web',nombre:n,telefono:tel,empresa:v('f_empresa'),ciudad:v('f_ciudad'),correo:v('f_correo'),cantidad:v('f_cant'),fecha:v('f_fecha'),presupuesto:v('f_presu'),
      busca:(K.tipo||'Proyecto')+' · '+(K.label||''),interes:INTEREST,pagina:location.pathname,entrada:(first.lp||'')+' | '+first.s+'-'+first.c,campana:REF+(touch.k?' | kw: '+touch.k:''),
      gclid:touch.g||'',gbraid:touch.gb||'',wbraid:touch.wb||'',utm_source:touch.us||'',utm_medium:touch.m||'',utm_campaign:touch.uc||'',utm_content:touch.ut||'',utm_term:touch.k||'',sitio:''};
    if(window.KALA_TEST)body.prueba='KALA-TEST';
    var txt=baseMsg()+'\nNombre: '+n+(body.empresa?'\nEmpresa: '+body.empresa:'')+(body.ciudad?'\nCiudad: '+body.ciudad:'');
    var done=function(ok){
      btn.textContent='Solicitar propuesta';
      if(ok){f.querySelector('.fields').hidden=true;$('f_ok').hidden=false;$('f_wa').href=wa(txt);track('generate_lead');}
      else{btn.disabled=false;$('f_fail').hidden=false;$('f_wa2').href=wa(txt);}
    };
    fetch(LEAD_URL,{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify(body)})
      .then(function(r){return r.text()}).then(function(t){done(/^ok/.test(t))}).catch(function(){done(false)});
  });
}

/* ---------- Cotizador ---------- */
function initBuilder(){
  var b=$('qb');if(!b)return;
  b.addEventListener('change',function(){trackOnce('quote_builder_start')});
  b.addEventListener('input',function(){trackOnce('quote_builder_start')});
  $('qb_go').addEventListener('click',function(){
    var prods=[].slice.call(b.querySelectorAll('input[name=qb_p]:checked')).map(function(x){return x.value});
    var ciudad=$('qb_ciudad').value.trim(),err=$('qb_err');
    if(!prods.length){err.textContent='Elige al menos un producto.';return}
    if(!ciudad){err.textContent='Escribe la ciudad de entrega.';$('qb_ciudad').focus();return}
    err.textContent='';
    var rows=[['Proyecto',$('qb_tipo').value],[K.unit||'Personas',$('qb_cant').value],['Productos',prods.join(', ')],['Ciudad de entrega',ciudad],['Fecha de compra',$('qb_fecha').value]];
    $('qb_list').innerHTML=rows.map(function(r){return '<li><span></span><b></b></li>'}).join('');
    var li=$('qb_list').children;for(var i=0;i<rows.length;i++){li[i].firstChild.textContent=rows[i][0];li[i].lastChild.textContent=rows[i][1];}
    $('qb_wa').href=wa('Hola KALÁ, quiero cotizar este proyecto:\n'+rows.map(function(r){return r[0]+': '+r[1]}).join('\n'));
    $('qb_res').hidden=false;$('qb_res').scrollIntoView({behavior:'smooth',block:'nearest'});
    track('quote_builder_complete',{people:$('qb_cant').value,when:$('qb_fecha').value});
  });
}

setLinks();initForm();initBuilder();watchSolutions();
window.KALA_STATE={ref:REF,interest:INTEREST,first:first,touch:touch,pages:pages};
})();
