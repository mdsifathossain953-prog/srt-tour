h=open('public/index.html').read()
old="  let lp=document.getElementById('list')"
new="""  let amp=document.getElementById('addmoney'), amb=document.getElementById('amBody');
  if(amp&&amp.classList.contains('show')&&amb&&!amb.innerHTML.trim()&&typeof renderAm=='function')renderAm();
  let lp=document.getElementById('list')"""
if 'amb.innerHTML' not in h:
    h=h.replace(old,new,1)
open('public/index.html','w').write(h)
print('Add Money refresh fix hoise')
