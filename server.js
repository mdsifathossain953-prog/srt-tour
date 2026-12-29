require('dotenv').config({ path: '.env.local' });
const express = require('express');
const { Pool } = require('pg');
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');
const app = express();
app.use(express.json());
app.use(express.static('public'));

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  ssl: { rejectUnauthorized: false }
});

async function initDB() {
  await pool.query(`
    ALTER TABLE users ADD COLUMN IF NOT EXISTS email TEXT;
    CREATE TABLE IF NOT EXISTS users (
      id SERIAL PRIMARY KEY,
      name TEXT NOT NULL,
      phone TEXT UNIQUE NOT NULL,
      password TEXT NOT NULL,
      balance INTEGER DEFAULT 0,
      created_at TIMESTAMP DEFAULT NOW()
    );
    CREATE TABLE IF NOT EXISTS matches (
      id SERIAL PRIMARY KEY,
      title TEXT NOT NULL,
      entry_fee INTEGER NOT NULL,
      prize INTEGER NOT NULL,
      slots INTEGER NOT NULL,
      start_time TIMESTAMP,
      created_at TIMESTAMP DEFAULT NOW()
    );
    CREATE TABLE IF NOT EXISTS joins (
      id SERIAL PRIMARY KEY,
      user_id INTEGER REFERENCES users(id),
      match_id INTEGER REFERENCES matches(id),
      slot_number INTEGER,
      created_at TIMESTAMP DEFAULT NOW(),
      UNIQUE(user_id, match_id)
    );
    CREATE TABLE IF NOT EXISTS transactions (
      id SERIAL PRIMARY KEY,
      user_id INTEGER REFERENCES users(id),
      type TEXT NOT NULL,
      amount INTEGER NOT NULL,
      trxid TEXT,
      status TEXT DEFAULT 'pending',
      created_at TIMESTAMP DEFAULT NOW()
    );
  `);
  await pool.query(`ALTER TABLE joins ADD COLUMN IF NOT EXISTS game_name TEXT; ALTER TABLE joins ADD COLUMN IF NOT EXISTS player2 TEXT; ALTER TABLE joins ADD COLUMN IF NOT EXISTS fee INTEGER DEFAULT 0`);
  console.log('Database ready');
}

function auth(req, res, next) {
  const token = (req.headers.authorization || '').replace('Bearer ', '');
  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch {
    res.status(401).json({ ok: false, error: 'আগে লগইন করো' });
  }
}

app.get('/api/health', async (req, res) => {
  const r = await pool.query('SELECT NOW() as time');
  res.json({ ok: true, database: 'connected', time: r.rows[0].time });
});

app.post('/api/register', async (req, res) => {
  const { name, phone, password, email } = req.body;
  if (!name || !/^01[3-9]\d{8}$/.test(phone || '') || !password || password.length < 6) {
    return res.status(400).json({ ok: false, error: 'নাম, সঠিক মোবাইল নম্বর আর কমপক্ষে ৬ অক্ষরের পাসওয়ার্ড দাও' });
  }
  try {
    const hash = await bcrypt.hash(password, 10);
    const r = await pool.query(
      'INSERT INTO users (name, phone, password, email) VALUES ($1,$2,$3,$4) RETURNING id, name, phone, balance, email',
      [name, phone, hash, email || null]
    );
    const user = r.rows[0];
    const token = jwt.sign({ id: user.id, phone: user.phone }, process.env.JWT_SECRET, { expiresIn: '30d' });
    res.json({ ok: true, token, user });
  } catch (e) {
    if (e.code === '23505') return res.status(400).json({ ok: false, error: 'এই নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা আছে' });
    res.status(500).json({ ok: false, error: e.message });
  }
});

app.post('/api/login', async (req, res) => {
  const { phone, password } = req.body;
  const r = await pool.query('SELECT * FROM users WHERE phone=$1', [phone]);
  const user = r.rows[0];
  if (!user || !(await bcrypt.compare(password || '', user.password))) {
    return res.status(401).json({ ok: false, error: 'নম্বর বা পাসওয়ার্ড ভুল' });
  }
  const token = jwt.sign({ id: user.id, phone: user.phone }, process.env.JWT_SECRET, { expiresIn: '30d' });
  res.json({ ok: true, token, user: { id: user.id, name: user.name, phone: user.phone, balance: user.balance, email: user.email } });
});

app.get('/api/me', auth, async (req, res) => {
  const r = await pool.query('SELECT id, name, phone, balance, email FROM users WHERE id=$1', [req.user.id]);
  const j = await pool.query('SELECT m.title FROM joins j JOIN matches m ON m.id=j.match_id WHERE j.user_id=$1', [req.user.id]);
  res.json({ ok: true, user: r.rows[0], joins: j.rows.map(x=>x.title) });
});


app.get('/api/joined', async (req,res)=>{
 try{
  let r=await pool.query(`SELECT m.title, COALESCE(SUM(CASE WHEN j.player2 IS NULL THEN 1 ELSE 2 END),0)::int n,
   array_agg(j.game_name) FILTER (WHERE j.game_name IS NOT NULL) names
   FROM matches m LEFT JOIN joins j ON j.match_id=m.id GROUP BY m.title`);
  let counts={},names={};
  r.rows.forEach(x=>{counts[x.title]=x.n;names[x.title]=x.names||[]});
  res.json({counts,names});
 }catch(e){res.json({counts:{},names:{}})}
});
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
    if (e.code==='23505') return res.status(400).json({ ok:false, error:'তুমি এই ম্যাচে আগেই যোগ দিয়েছো' });
    res.status(500).json({ ok:false, error:e.message });
  } finally { client.release(); }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log('SRT TOUR running on port ' + PORT));
initDB().then(()=>console.log('Database ready')).catch(e=>console.error('Database error:',e.message));
