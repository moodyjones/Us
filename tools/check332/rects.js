(() => { const out=[]; const seen=new Map();
 const vis=e=>{ if(!e.checkVisibility||!e.checkVisibility({opacityProperty:true,visibilityProperty:true})) return false; const b=e.getBoundingClientRect(); return b.width>1&&b.height>1&&b.bottom>-200&&b.top<innerHeight+200; };
 const key=e=>{ let k=e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).filter(c=>!/^(is-|on$|show$|in$|b295|b302-glass|vis|act)/.test(c)).slice(0,3).join('.'):''); let p=e.parentElement,n=0; while(p&&n<2){ k=(p.id?'#'+p.id:(typeof p.className==='string'?p.className.trim().split(/\s+/)[0]:p.tagName))+'>'+k; p=p.parentElement;n++; } return k; };
 const own=e=>[...e.childNodes].some(n=>n.nodeType===3&&n.data.trim());
 document.querySelectorAll('body *').forEach(e=>{ const t=e.tagName; if(t==='SCRIPT'||t==='STYLE'||e.closest('svg')&&t!=='svg') return;
   const fixed=getComputedStyle(e).position; const interesting=own(e)||t==='BUTTON'||t==='IMG'||t==='svg'||t==='INPUT'||fixed==='fixed'||fixed==='sticky';
   if(!interesting||!vis(e)) return; const b=e.getBoundingClientRect(); let k=key(e)+'|'+(own(e)?e.textContent.trim().slice(0,24):''); const n=(seen.get(k)||0); seen.set(k,n+1);
   out.push([k+'~'+n, Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height), fixed]); });
 return out; })()
