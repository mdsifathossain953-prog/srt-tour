import re
h=open('public/index.html').read()
img="bKash:'<img src=\"https://rafiki-landing.netlify.app/direction2/landing/v10_assets/providers/bkash.png\" style=\"height:54px;max-width:140px;object-fit:contain\" alt=\"bKash\">'"
h=re.sub(r"bKash:'<span.*?</span>'", img, h, count=1)
open('public/index.html','w').write(h)
print('bKash pic lagse')
