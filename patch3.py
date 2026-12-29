pairs = [
 ('Number ba password vul','নম্বর বা পাসওয়ার্ড ভুল'),
 ('Ei number diye agei account khola ase','এই নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা আছে'),
 ('Nam, sothik mobile number ar kompokkhe 6 letter er password daw','নাম, সঠিক মোবাইল নম্বর আর কমপক্ষে ৬ অক্ষরের পাসওয়ার্ড দাও'),
 ('Login koro age','আগে লগইন করো'),
 ('Server e jogajog hocche na','সার্ভারে যোগাযোগ হচ্ছে না'),
]
for f in ['server.js','public/index.html']:
    s=open(f).read()
    for a,b in pairs: s=s.replace(a,b)
    open(f,'w').write(s)
print('Shob Bangla hoise')
