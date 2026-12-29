h=open('public/index.html').read()
css="""
#addmoney .summary{background:linear-gradient(160deg,#fff,#fff1f7 55%,#fff7e8);border:2px solid #ffd1e3;box-shadow:0 10px 30px #e2136e22;border-radius:24px}
#trx{background:linear-gradient(#fff,#fff) padding-box,linear-gradient(90deg,#e2136e,#f6921e,#8c3494) border-box;border:3px solid transparent!important;border-radius:16px!important;font-weight:800;letter-spacing:1px;box-shadow:0 6px 18px #e2136e22}
#trx:focus{outline:none;box-shadow:0 0 0 4px #e2136e33}
#addmoney .cont{background:linear-gradient(90deg,#e2136e,#f04e00,#f6921e)!important;color:#fff;box-shadow:0 8px 20px #f04e0055;border:none}
#addmoney .numbox{background:linear-gradient(90deg,#e2136e14,#f6921e14,#8c349414);border:2px dashed #e2136e66;border-radius:18px}
#addmoney .numbox button{background:linear-gradient(90deg,#16a34a,#22c55e)!important;color:#fff}
#addmoney .how{background:linear-gradient(160deg,#eef6ff,#f3e8ff);border:2px solid #dbeafe;border-radius:20px;padding:6px 16px}
#addmoney .how i{background:linear-gradient(135deg,#7c3aed,#e2136e)!important;color:#fff}
#addmoney .steps .on{background:linear-gradient(90deg,#e2136e,#f04e00)!important;color:#fff}
#addmoney .paymethod{border:2px solid #bbf7d0;box-shadow:0 8px 22px #00000012}
"""
if '#trx:focus' not in h:
    h=h.replace('</style>', css+'</style>',1)
open('public/index.html','w').write(h)
print('Jhokjhoke hoise')
