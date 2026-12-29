import re
# --- Server: email column ---
s = open('server.js').read()
s = s.replace("CREATE TABLE IF NOT EXISTS users (",
              "ALTER TABLE users ADD COLUMN IF NOT EXISTS email TEXT;\n    CREATE TABLE IF NOT EXISTS users (", 1) if 'ADD COLUMN IF NOT EXISTS email' not in s else s
s = s.replace("const { name, phone, password } = req.body;",
              "const { name, phone, password, email } = req.body;")
s = s.replace("'INSERT INTO users (name, phone, password) VALUES ($1,$2,$3) RETURNING id, name, phone, balance',\n      [name, phone, hash]",
              "'INSERT INTO users (name, phone, password, email) VALUES ($1,$2,$3,$4) RETURNING id, name, phone, balance, email',\n      [name, phone, hash, email || null]")
s = s.replace("user: { id: user.id, name: user.name, phone: user.phone, balance: user.balance }",
              "user: { id: user.id, name: user.name, phone: user.phone, balance: user.balance, email: user.email }")
s = s.replace("'SELECT id, name, phone, balance FROM users WHERE id=$1'",
              "'SELECT id, name, phone, balance, email FROM users WHERE id=$1'")
open('server.js','w').write(s)

# --- Page: per-account pic + email + reset ---
h = open('public/index.html').read()
h = h.replace("let pic=localStorage.getItem('pic');",
              "let u0=JSON.parse(localStorage.getItem('user')||'{}'); let pic=u0.phone?localStorage.getItem('pic_'+u0.phone):null;")
h = h.replace(""" if(pic){
  avatarBox.innerHTML='<img src="'+pic+'">';
  let b=document.getElementById('bigAvatar'); if(b)b.innerHTML='<img src="'+pic+'">';
 }""",
""" if(pic){
  avatarBox.innerHTML='<img src="'+pic+'">';
  let b=document.getElementById('bigAvatar'); if(b)b.innerHTML='<img src="'+pic+'">';
 } else {
  avatarBox.innerHTML='👤';
  let b=document.getElementById('bigAvatar'); if(b)b.innerHTML='👤';
 }""")
h = h.replace("r.onload=function(){localStorage.setItem('pic',r.result);",
              "r.onload=function(){let u0=JSON.parse(localStorage.getItem('user')||'{}'); if(u0.phone)localStorage.setItem('pic_'+u0.phone,r.result);")
h = h.replace("{name:ruser.value, phone:rphone.value.trim(), password:rpass.value}",
              "{name:ruser.value, phone:rphone.value.trim(), password:rpass.value, email:remail.value.trim()}")
h = h.replace("{name:d.user.name, phone:d.user.phone, balance:d.user.balance}",
              "{name:d.user.name, phone:d.user.phone, balance:d.user.balance, email:d.user.email||''}")
# Account bodlale stats/joins reset
h = h.replace("""    let st = getData('srt_stats',{joined:0,won:0,balance:0});
    st.balance = d.user.balance;""",
"""    let oldU = JSON.parse(localStorage.getItem('user')||'{}');
    if(oldU.phone && oldU.phone !== d.user.phone){
      setData('srt_stats',{joined:0,won:0,balance:d.user.balance});
      localStorage.removeItem('srt_joins');
    }
    let st = getData('srt_stats',{joined:0,won:0,balance:0});
    st.balance = d.user.balance;""")
h = h.replace("if(typeof showBalance=='function') showBalance();",
              "if(typeof showBalance=='function') showBalance(); if(typeof showPic=='function') showPic(); let un=document.getElementById('uname'); if(un)un.innerText=d.user.name;")
open('public/index.html','w').write(h)
print('Account alada hoise')
