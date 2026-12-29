import re
h=open('public/index.html').read()
img="Nagad:'<img src=\"https://rafiki-landing.netlify.app/direction2/landing/v10_assets/providers/nagad.png\" style=\"height:54px;max-width:140px;object-fit:contain\" alt=\"Nagad\">'"
h=re.sub(r"Nagad:'<span.*?</span>'", img, h, count=1)
open('public/index.html','w').write(h)
print('Nagad pic lagse')
