h=open('public/index.html').read()
logo="let payLogo={bKash:'<span style=\"color:#e2136e;font-weight:900;font-style:italic\">bKash</span>',Nagad:'<span style=\"color:#f6921e;font-weight:900\">নগদ</span>',Rocket:'<span style=\"color:#8c3494;font-weight:900\">🚀 Rocket</span>'};\n"
if 'payLogo' not in h:
    h=h.replace("function amSteps(){", logo+"function amSteps(){",1)
h=h.replace('<div class="logo" style="background:${payColor[m]}">${m[0]}</div>',
            '<div class="logo" style="background:#fff;font-size:20px">${payLogo[m]}</div>')
h=h.replace('background:${payColor[amMethod]};color:#fff;','background:#fff;')
h=h.replace('font-size:24px;font-weight:900">${amMethod[0]}</div>',
            'font-size:15px;font-weight:900">${payLogo[amMethod]}</div>')
# Withdraw page er emoji bad diye logo
h=h.replace('<b style="color:#e2136e">🦩</b>bKash','<b style="color:#e2136e;font-style:italic">bKash</b>')
h=h.replace('<b style="color:#f97316">🔥</b>Nagad','<b style="color:#f6921e">নগদ</b> Nagad')
h=h.replace('<b style="color:#7c3aed">🚀</b>Rocket','<b style="color:#8c3494">🚀 Rocket</b>')
open('public/index.html','w').write(h)
print('Logo bosse')
