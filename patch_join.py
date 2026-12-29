import re
s=open('server.js').read()
if '/api/join' not in s:
    s=s.replace("console.log('Database ready')",
    "await pool.query(`ALTER TABLE joins ADD COLUMN IF NOT EXISTS game_name TEXT; ALTER TABLE joins ADD COLUMN IF NOT EXISTS player2 TEXT; ALTER TABLE joins ADD COLUMN IF NOT EXISTS fee INTEGER DEFAULT 0`);\n  console.log('Database ready')",1)
    api='''
app.post('/api/join', auth, async (req, res) => {
  const { title, type, players } = req.body;
  if (!title || !players || !players[0]) return res.status(400).json({ ok:false, error:'Player er nam daw' });
  const base = title.includes('CS') ? 50 : 10;
  const fee = type === 'Duo' ? base * 2 : base;
  const need = type === 'Duo' ? 2 : 1;
  const client = await pool.connect();
  try {
    await client.query('BEGIN');
    const u = await client.query('SELECT balance FROM users WHERE id=$1 FOR UPDATE', [req.user.id]);
    if (u.rows[0].balance < fee) { await client.query('ROLLBACK'); return res.status(400).json({ ok:false, error:'Low Balance! Proyojon '+fee+' taka, balance '+u.rows[0].balance+' taka' }); }
    let m = await client.query("SELECT * FROM matches WHERE title=$1 AND start_time::date=CURRENT_DATE", [title]);
    if (!m.rows[0]) m = await client.query("INSERT INTO matches (title,entry_fee,prize,slots,start_time) VALUES ($1,$2,$3,48,NOW()) RETURNING *", [title, base, title.includes('CS')?160:405]);
    const match = m.rows[0];
    const c = await client.query("SELECT COALESCE(SUM(CASE WHEN player2 IS NULL THEN 1 ELSE 2 END),0)::int AS n FROM joins WHERE match_id=$1", [match.id]);
    if (c.rows[0].n + need > match.slots) { await client.query('ROLLBACK'); return res.status(400).json({ ok:false, error:'Match full hoye geche' }); }
    const slot = c.rows[0].n + 1;
    await client.query('INSERT INTO joins (user_id,match_id,slot_number,game_name,player2,fee) VALUES ($1,$2,$3,$4,$5,$6)', [req.user.id, match.id, slot, players[0], players[1]||null, fee]);
    const nb = await client.query('UPDATE users SET balance=balance-$1 WHERE id=$2 RETURNING balance', [fee, req.user.id]);
    await client.query("INSERT INTO transactions (user_id,type,amount,status) VALUES ($1,'join',$2,'completed')", [req.user.id, -fee]);
    await client.query('COMMIT');
    res.json({ ok:true, slot, balance:nb.rows[0].balance });
  } catch(e) {
    await client.query('ROLLBACK');
    if (e.code==='23505') return res.status(400).json({ ok:false, error:'Tumi ei match e agei join korecho' });
    res.status(500).json({ ok:false, error:e.message });
  } finally { client.release(); }
});

'''
    s=s.replace("const PORT =", api+"const PORT =",1)
    open('server.js','w').write(s)

h=open('public/index.html').read()
new='''async function confirmPay(fee){
 let token=localStorage.getItem('srt_token');
 if(!token)return toast('Age login koro');
 let txt=joinCard.innerText;
 let p1n=(txt.match(/Player 1: (.+)/)||[])[1]||'';
 let p2n=(txt.match(/Player 2: (.+)/)||[])[1]||'';
 confirming.style.display='flex';
 try{
  let r=await fetch('/api/join',{method:'POST',headers:{'Content-Type':'application/json','Authorization':'Bearer '+token},
   body:JSON.stringify({title:curMatch.title,type:joinType,players:p2n?[p1n.trim(),p2n.trim()]:[p1n.trim()]})});
  let d=await r.json();
  confirming.style.display='none';
  if(!d.ok)return toast('❌ '+d.error);
  toast('✅ Join hoye geche! Slot: '+d.slot+'<br>Balance: ৳'+d.balance);
  setTimeout(()=>page('play',0),1500);
 }catch(e){confirming.style.display='none';toast('❌ Server e somossa, abar try koro')}
}'''
h2=re.sub(r"function confirmPay\(fee\)\{.*?\n\}", new, h, count=1, flags=re.S)
open('public/index.html','w').write(h2)
print('Join patch hoise' if h2!=h else 'confirmPay pawa jay nai')
