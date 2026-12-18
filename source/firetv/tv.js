/* Fire TV remote layer: D-pad spatial navigation, OK = click, Back handling, TV mode on first launch. */
(function(){
  const html=document.documentElement;
  html.classList.add("remote");
  const SEL='button,a[href],input,select,textarea,summary,[tabindex]:not([tabindex="-1"]),[role=slider]';
  const vis=el=>{if(el.disabled||el.tabIndex<0&&!el.matches('[role=slider]'))return false;const r=el.getBoundingClientRect();if(r.width<2||r.height<2)return false;const s=getComputedStyle(el);return s.visibility!=="hidden"&&s.display!=="none"&&!el.closest("[hidden],[inert]")};
  const topDialog=()=>{const d=[...document.querySelectorAll("dialog[open]")];return d[d.length-1]||null};
  const scope=()=>topDialog()||[...document.querySelectorAll("#menu,#game")].find(s=>s.offsetParent!==null||getComputedStyle(s).display!=="none")||document.body;
  const items=()=>[...scope().querySelectorAll(SEL)].filter(vis);
  const pref=()=>{const d=topDialog(),s=scope();
    const pick=["#reveal","#dQ .ok:not(:disabled)","#dQ input","#fBody input","#fRev","#fBody [data-fr]","#fNext","#fBody button.sun","#tUse","#mResume:not([hidden])","#mStart",".tile:not(.used)","#bFinal"];
    for(const p of pick){const e=s.querySelector(p);if(e&&vis(e))return e}
    return items().find(e=>!(d&&e.matches("[data-close],#qX")))||items()[0]};
  function focusEl(el){if(!el)return;el.focus({preventScroll:true});el.scrollIntoView({block:"nearest",inline:"nearest",behavior:"smooth"})}
  function move(dir){
    const cur=document.activeElement,list=items();
    if(!cur||cur===document.body||!list.includes(cur)){focusEl(pref());return}
    const a=cur.getBoundingClientRect(),ax=a.left+a.width/2,ay=a.top+a.height/2;let best=null,bs=1e9;
    const box=(dir==="ArrowUp"||dir==="ArrowDown")&&cur.closest("#menu .card");
    for(const pass of box?[1,0]:[0]){if(best)break;
    for(const el of list){if(el===cur||pass&&!box.contains(el))continue;const b=el.getBoundingClientRect(),bx=b.left+b.width/2,by=b.top+b.height/2;
      let main,cross;
      if((dir==="ArrowRight"||dir==="ArrowLeft")&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)<-6)continue;
      if(dir==="ArrowRight"){main=b.left-a.right;if(bx<=ax+1)continue;cross=Math.max(0,Math.max(a.top,b.top)-Math.min(a.bottom,b.bottom))?Math.abs(by-ay):0}
      else if(dir==="ArrowLeft"){main=a.left-b.right;if(bx>=ax-1)continue;cross=Math.max(0,Math.max(a.top,b.top)-Math.min(a.bottom,b.bottom))?Math.abs(by-ay):0}
      else if(dir==="ArrowDown"){main=b.top-a.bottom;if(by<=ay+1)continue;cross=Math.max(0,Math.max(a.left,b.left)-Math.min(a.right,b.right))?Math.abs(bx-ax):0}
      else{main=a.top-b.bottom;if(by>=ay-1)continue;cross=Math.max(0,Math.max(a.left,b.left)-Math.min(a.right,b.right))?Math.abs(bx-ax):0}
      const sc=Math.max(main,-20)+cross*(dir==="ArrowUp"||dir==="ArrowDown"?0.6:2.5);if(sc<bs){bs=sc;best=el}}}
    if(best)focusEl(best);else if(dir==="ArrowUp"||dir==="ArrowDown")scope().scrollBy({top:dir==="ArrowDown"?200:-200,behavior:"smooth"})
  }
  document.addEventListener("keydown",e=>{
    const t=e.target,k=e.key;
    if(/^Arrow/.test(k)){
      const horiz=k==="ArrowLeft"||k==="ArrowRight";
      if(horiz&&t.matches?.('input[type=range],[role=slider]'))return;
      if(horiz&&t.matches?.('input[type=text],input:not([type]),input[type=search],textarea')&&t.value){let a=t.selectionStart,b=t.selectionEnd;if(!(a===b&&(k==="ArrowLeft"?a===0:a===t.value.length)))return}
      if((k==="ArrowUp"||k==="ArrowDown")&&t.tagName==="SELECT")return;
      e.preventDefault();e.stopPropagation();move(k);return}
    if(k==="Enter"||k===" "){
      if(t&&t!==document.body&&t.matches&&t.matches('button,summary,a,input[type=checkbox],.tile')){
        if(e.repeat){e.preventDefault();e.stopPropagation();return}
        e.preventDefault();e.stopPropagation();t.click();return}
      if(t&&t.matches?.('[role=slider]')){e.preventDefault();e.stopPropagation();return}
    }
    if(k==="MediaPlayPause"||k==="MediaPlay"){const r=document.querySelector("#dQ[open] #reveal");if(r){e.preventDefault();r.click()}}
  },true);
  /* keep focus inside whatever is on screen after the game re-renders */
  let sig=null;
  const sigOf=el=>{if(el.id)return "#"+CSS.escape(el.id);const at=[...el.attributes].filter(x=>/^data-(fr|v|ok|no|k|adj|d|p|t|rm|i)$/.test(x.name));return at.length?el.tagName.toLowerCase()+at.map(x=>`[${x.name}="${CSS.escape(x.value)}"]`).join(""):null};
  document.addEventListener("focusin",e=>{if(e.target!==document.body)sig=sigOf(e.target)});
  const fix=()=>{const a=document.activeElement,s=scope();if(!a||a===document.body||!s.contains(a)||!vis(a)){let el=null;try{el=sig&&s.querySelector(sig)}catch(e){}focusEl(el&&vis(el)?el:pref())}};
  let pend=0,opened=false;new MutationObserver(rs=>{for(const r of rs)if(r.attributeName==="open"&&r.target.open){focusEl(pref());return}if(!pend)pend=requestAnimationFrame(()=>{pend=0;if(opened){opened=false;focusEl(pref())}else fix()})}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:["open","hidden","class","disabled"]});
  /* Back button: close the top dialog, then leave the game for the menu, then exit the app */
  window.__tvBack=function(){
    const d=topDialog();
    if(d){const c=d.querySelector("#qX,[data-close]");c?c.click():d.close();return "1"}
    const g=document.getElementById("game");
    if(g&&getComputedStyle(g).display!=="none"&&g.offsetParent!==null){document.getElementById("bMenu")?.click();return "1"}
    return "0"};
  window.__tvMenu=function(){if(!topDialog())(document.getElementById("bSettings")?.offsetParent?document.getElementById("bSettings"):document.getElementById("mSettings"))?.click()};
  /* TV mode on by default the first time the app runs */
  addEventListener("load",()=>{setTimeout(()=>{
    try{localStorage.setItem("ftv-init","1");if(!html.classList.contains("tv"))document.querySelector("#mTv")?.click();const l=document.querySelector("#tvSet")?.closest("label");if(l)l.style.display="none"}catch(e){}
    fix()},300)});
})();
