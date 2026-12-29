s = open('public/index.html').read()
signin = '''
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
if '/api/login' not in s:
    s = s.replace('function logout()', signin + 'function logout()', 1)
    open('public/index.html','w').write(s)
    print('Login ferot ashche')
else:
    print('Login age thekei ase')
