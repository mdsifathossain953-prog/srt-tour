h = open('public/index.html').read()
h = h.replace("{name:d.user.name, phone:d.user.phone, balance:d.user.balance, email:d.user.email||''}",
              "{id:d.user.id, name:d.user.name, phone:d.user.phone, balance:d.user.balance, email:d.user.email||''}")
h = h.replace("if(oldU.phone && oldU.phone !== d.user.phone){",
              "if(!oldU.id || oldU.id !== d.user.id){")
open('public/index.html','w').write(h)
print('Join count reset hobe')
