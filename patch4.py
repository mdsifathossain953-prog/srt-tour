import re
s = open('public/index.html').read()

# Test er 100 taka bad
s = re.sub(r"// Test balance 100 taka.*?setData\('srt_stats',st\);\s*localStorage\.setItem\('srt_test100','1'\);\s*\}\)\(\);", "", s, flags=re.S)

sync = '''
<script>
// Database theke balance ana
let lastToken = '';
async function syncBalanceDB(){
  let token = localStorage.getItem('srt_token');
  if(!token) return;
  try{
    let r = await fetch('/api/me', {headers:{'Authorization':'Bearer '+token}});
    let d = await r.json();
    if(!d.ok) return;
    let st = getData('srt_stats',{joined:0,won:0,balance:0});
    st.balance = d.user.balance;
    setData('srt_stats', st);
    localStorage.setItem('user', JSON.stringify({name:d.user.name, phone:d.user.phone, balance:d.user.balance}));
    if(typeof showBalance=='function') showBalance();
  }catch(e){}
}
setInterval(function(){
  let t = localStorage.getItem('srt_token') || '';
  if(t !== lastToken){ lastToken = t; syncBalanceDB(); }
}, 1000);
setInterval(syncBalanceDB, 15000);
syncBalanceDB();
</script>
'''

if 'syncBalanceDB' not in s:
    s = s.replace('</body>', sync + '</body>', 1)

open('public/index.html','w').write(s)
print('Balance database e jora hoise')
