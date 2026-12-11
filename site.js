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
      if(!n||!okEmail(v)){o.textContent="Please add your name and a valid email.";return}
      if(f.querySelector("[name=botcheck]").checked)return;
      const b=f.querySelector("button[type=submit]"),d=Object.fromEntries(new FormData(f));
      delete d.botcheck;
      d.access_key="5d1423e2-bdc4-4d93-8adc-580ff00d2d6d";
      d.subject="Website inquiry from "+n+(d.topic?" ("+d.topic+")":"");
      d.from_name="derekjopp.com";
      d.page=location.pathname.replace(/^\//,"")||"index.html";
      d.replyto=v;
      b.disabled=true;o.textContent="Sending...";
      fetch("https://api.web3forms.com/submit",{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify(d)})
        .then(r=>r.json()).then(j=>{
          if(j.success){f.reset();o.textContent="Thanks, "+n.split(" ")[0]+". I got your message and will get back to you soon, usually the same day. Need me sooner? Call or text 952.484.1923."}
          else throw 0;
        }).catch(()=>{o.textContent="Sorry, that didn't send. Please call or text 952.484.1923."})
        .finally(()=>{b.disabled=false});
    });
    const hp=document.createElement("input");
    hp.type="checkbox";hp.name="botcheck";hp.tabIndex=-1;hp.setAttribute("aria-hidden","true");hp.autocomplete="off";hp.style.cssText="position:absolute;left:-9999px;width:1px;height:1px;opacity:0";
    f.appendChild(hp);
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
