'use strict';
let language='en';
let statusKey='';
const $ = (id) => document.getElementById(id);
function render(){
  const words=CONTENT[language];
  document.documentElement.lang=language;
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
document.querySelectorAll('[data-lang]').forEach(btn=>btn.addEventListener('click',()=>{language=btn.dataset.lang;render();}));
$('inquiry').addEventListener('submit',event=>{
  event.preventDefault();
  const topic=$('topic').value, message=$('message').value.trim();
  if(!['study','project','other'].includes(topic)){statusKey='errTopic';$('draft').hidden=true;$('topic').focus();}
  else if(message.length<5||message.length>500){statusKey='errMessage';$('draft').hidden=true;$('message').focus();}
  else{statusKey='success';$('draft').hidden=false;showDraft();}
  $('formStatus').textContent=CONTENT[language][statusKey];
});
$('clear').addEventListener('click',()=>{$('inquiry').reset();$('draft').textContent='';$('draft').hidden=true;statusKey='cleared';$('formStatus').textContent=CONTENT[language][statusKey];});
render();
