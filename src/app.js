'use strict';
const STORAGE_KEY='portfolio-language';
let language='en';
try { const saved=localStorage.getItem(STORAGE_KEY); if(Object.hasOwn(CONTENT,saved)) language=saved; } catch { /* Storage may be disabled. */ }
let statusKey='';
const $ = (id) => document.getElementById(id);
function render(){
  const words=CONTENT[language];
  document.documentElement.lang=language;
  document.title=words.title;
  document.querySelector('meta[name=description]').content=words.description;
  document.querySelectorAll('[data-i]').forEach(el=>{el.textContent=words[el.dataset.i];});
  document.querySelectorAll('[data-label]').forEach(el=>el.setAttribute('aria-label',words[el.dataset.label]));
  document.querySelectorAll('[data-lang]').forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.lang===language)));
  $('formStatus').textContent=statusKey?words[statusKey]:'';
  if(!$('draft').hidden) showDraft();
}
function showDraft(){
  const option=$('topic').selectedOptions[0];
  $('draft').textContent=`${option.textContent}\n\n${$('message').value.trim()}`;
}
document.querySelectorAll('[data-lang]').forEach(btn=>btn.addEventListener('click',()=>{language=btn.dataset.lang;try{localStorage.setItem(STORAGE_KEY,language);}catch{/* optional preference */}render();}));
$('inquiry').addEventListener('submit',event=>{
  event.preventDefault();
  const topic=$('topic').value, message=$('message').value.trim();
  $('topic').removeAttribute('aria-invalid');$('message').removeAttribute('aria-invalid');
  if(!['study','project','other'].includes(topic)){statusKey='errTopic';$('topic').setAttribute('aria-invalid','true');$('draft').hidden=true;$('topic').focus();}
  else if(message.length<5||message.length>500){statusKey='errMessage';$('message').setAttribute('aria-invalid','true');$('draft').hidden=true;$('message').focus();}
  else{statusKey='success';$('draft').hidden=false;showDraft();}
  $('formStatus').textContent=CONTENT[language][statusKey];
});
function invalidateDraft(){
  $('draft').hidden=true;$('draft').textContent='';statusKey='';$('formStatus').textContent='';
  $('topic').removeAttribute('aria-invalid');$('message').removeAttribute('aria-invalid');
}
$('topic').addEventListener('change',invalidateDraft);
$('message').addEventListener('input',invalidateDraft);
$('clear').addEventListener('click',()=>{$('inquiry').reset();invalidateDraft();$('draft').textContent='';$('draft').hidden=true;statusKey='cleared';$('formStatus').textContent=CONTENT[language][statusKey];});
render();

document.querySelector('.skip').addEventListener('click',()=>{ $('main').focus(); });
