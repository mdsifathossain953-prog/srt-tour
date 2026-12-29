h=open('public/index.html').read()
css="""
#addmoney .how p{display:block!important;text-align:left!important;line-height:1.6;word-break:break-word}
#addmoney .how i{display:inline-flex!important;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;margin-right:10px;vertical-align:middle;font-style:normal;font-weight:900}
#addmoney .how b{display:inline!important}
#addmoney .numbox{display:flex;align-items:center;gap:10px;box-sizing:border-box}
#addmoney .numbox b{font-size:24px;letter-spacing:1px}
#addmoney .numbox button{margin-left:auto;flex-shrink:0}
"""
if '.how p{display:block' not in h:
    h=h.replace('</style>',css+'</style>',1)
open('public/index.html','w').write(h)
print('Step lekha thik hoise')
