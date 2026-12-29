import re
h=open('public/index.html').read()
new="""let payLogo={bKash:'<span style="display:inline-block;background:linear-gradient(135deg,#e2136e,#ff5c9e);color:#fff;font-weight:900;font-style:italic;padding:10px 18px;border-radius:14px;font-size:24px;box-shadow:0 4px 12px #e2136e55">🕊️ bKash</span>',Nagad:'<span style="display:inline-block;background:linear-gradient(135deg,#f6921e,#ee4023);color:#fff;font-weight:900;padding:10px 18px;border-radius:14px;font-size:24px;box-shadow:0 4px 12px #f6921e55">নগদ</span>',Rocket:'<span style="display:inline-block;background:linear-gradient(135deg,#8c3494,#5b2a86);color:#fff;font-weight:900;padding:10px 18px;border-radius:14px;font-size:22px;box-shadow:0 4px 12px #8c349455">🚀 Rocket</span>'};"""
h=re.sub(r"let payLogo=\{.*?\};", new, h, count=1)
h=h.replace('class="logo" style="width:48px;height:48px;','class="logo" style="width:150px;height:56px;')
open('public/index.html','w').write(h)
print('Rongin logo hoise')
