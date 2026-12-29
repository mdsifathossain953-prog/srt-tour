require('dotenv').config({ path: '.env.local' });
const { Pool } = require('pg');
const pool = new Pool({ connectionString: process.env.DATABASE_URL, ssl: { rejectUnauthorized: false } });
(async () => {
  await pool.query('DELETE FROM joins');
  await pool.query('DELETE FROM transactions');
  const r = await pool.query('DELETE FROM users');
  await pool.query('ALTER SEQUENCE users_id_seq RESTART WITH 1');
  console.log('Account muche geche:', r.rowCount, 'ta');
  await pool.end();
})();
