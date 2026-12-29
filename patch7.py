h = open('public/index.html').read()
fix = '''
<script>
// Faka page hole home, nam thik rakha
setInterval(function(){
  if(!localStorage.getItem('srt_token')) return;
  if(!document.querySelector('.page.show')){
    let p=document.getElementById('play'); if(p)p.classList.add('show');
  }
  let u=JSON.parse(localStorage.getItem('user')||'{}');
  if(u.name){
    let un=document.getElementById('uname'); if(un&&un.innerText!==u.name)un.innerText=u.name;
    let pn=document.getElementById('pname2'); if(pn&&pn.innerText!==u.name)pn.innerText=u.name;
  }
},500);
</script>
'''
if 'Faka page hole home' not in h:
    h = h.replace('</body>', fix + '</body>', 1)
open('public/index.html','w').write(h)
print('Faka page fix hoise')
