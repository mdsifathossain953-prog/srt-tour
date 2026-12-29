h = open('public/index.html').read()
# Sajano join songkha bad
h = h.replace("joined:k==0?6:(k%4==1?1:0)", "joined:0")
# List page faka thakle home e pathano
old = "  if(!document.querySelector('.page.show')){"
new = """  let lp=document.getElementById('list'), mt=document.getElementById('matches');
  if(lp&&lp.classList.contains('show')&&mt&&!mt.innerHTML.trim()){
    lp.classList.remove('show');
    let p=document.getElementById('play'); if(p)p.classList.add('show');
    localStorage.setItem('srt_page','play');
  }
  if(!document.querySelector('.page.show')){"""
if 'mt.innerHTML' not in h:
    h = h.replace(old, new, 1)
open('public/index.html','w').write(h)
print('Sada page ar join fix hoise')
