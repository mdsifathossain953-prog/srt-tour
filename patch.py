import re
s = open('public/index.html').read()

s = s.replace('<input id="suser" placeholder="UserName"',
              '<input id="suser" placeholder="Mobile Number" type="tel"')

new_funcs = '''
async function api(path, body){
  let r = await fetch(path, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)});
  return r.json();
}
async function signUp(){
  if(!ruser.value||!rphone.value||!rpass.value) return alert('নাম, মোবাইল নম্বর আর পাসওয়ার্ড দাও');
  if(!ragree.checked) return alert('Terms এ টিক দাও');
  try{
    let d = await api('/api/register', {name:ruser.value, phone:rphone.value.trim(), password:rpass.value});
    if(!d.ok) return alert(d.error);
    localStorage.setItem('srt_token', d.token);
    localStorage.setItem('user', JSON.stringify({name:d.user.name, phone:d.user.phone, balance:d.user.balance}));
    enter();
  }catch(e){ alert('Server e jogajog hocche na'); }
}
async function signIn(){
  if(!suser.value||!spass.value) return alert('মোবাইল নম্বর আর পাসওয়ার্ড দাও');
  try{
    let d = await api('/api/login', {phone:suser.value.trim(), password:spass.value});
    if(!d.ok) return alert(d.error);
    localStorage.setItem('srt_token', d.token);
    localStorage.setItem('user', JSON.stringify({name:d.user.name, phone:d.user.phone, balance:d.user.balance}));
    enter();
  }catch(e){ alert('Server e jogajog hocche na'); }
}
'''

s = re.sub(r"function signUp\(\).*?enter\(\)\}", new_funcs.strip(), s, count=1, flags=re.S)
s = re.sub(r"function signIn\(\).*?enter\(\)\}", "", s, count=1, flags=re.S)
s = s.replace("function logout(){localStorage.removeItem('logged');",
              "function logout(){localStorage.removeItem('logged');localStorage.removeItem('srt_token');localStorage.removeItem('srt_logged');")

open('public/index.html','w').write(s)
print('Patch hoise')
