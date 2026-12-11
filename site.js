{
  const okEmail=v=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
  for(const f of document.querySelectorAll("form[data-sub]")){
    f.addEventListener("submit",e=>{
      e.preventDefault();
      const v=f.querySelector("input[type=email]").value.trim(),m=f.querySelector(".msg");
      if(!okEmail(v)){m.textContent="Please enter a valid email address.";return}
      m.textContent="Almost done. Confirm on the Jopp Journal sign-up page that just opened.";
      window.open("https://dereks-newsletter-b3d4db.beehiiv.com/subscribe?email="+encodeURIComponent(v),"_blank","noopener");
    });
  }
  for(const f of document.querySelectorAll("form[data-lead]")){
    f.addEventListener("submit",e=>{
      e.preventDefault();
      const n=f.querySelector("[name=name]").value.trim(),v=f.querySelector("[name=email]").value.trim(),o=f.querySelector(".cmsg");
      o.textContent=(!n||!okEmail(v))?"Please add your name and a valid email.":"On the live site this reaches Derek right away. This draft does not send anything.";
    });
  }
  const box=document.querySelector("[data-checks]");
  if(box){
    const KEY="jj-sell-checks",items=[...box.querySelectorAll("input")],bar=document.querySelector("[data-prog] i"),cnt=document.querySelector("[data-count]");
    let saved=[];try{saved=JSON.parse(localStorage.getItem(KEY)||"[]")}catch(e){}
    items.forEach((c,i)=>{c.checked=!!saved[i]});
    const upd=()=>{const d=items.filter(c=>c.checked).length;bar.style.width=(d/items.length*100)+"%";cnt.textContent=d+" of "+items.length+" done";try{localStorage.setItem(KEY,JSON.stringify(items.map(c=>c.checked)))}catch(e){}};
    items.forEach(c=>c.addEventListener("change",upd));upd();
  }
}
{
  for(const a of document.querySelectorAll("[data-call]"))a.addEventListener("click",()=>{const s=document.querySelector("form[data-lead] select");if(s)s.value="A 15-minute call"});
}
{
  for(const a of document.querySelectorAll("[data-topic]"))a.addEventListener("click",()=>{const s=document.querySelector("form[data-lead] select");if(s)s.value=a.dataset.topic});
}
