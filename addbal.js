require('dotenv').config({path:'.env.local'});
const {Pool}=require('pg');
const pool=new Pool({connectionString:process.env.DATABASE_URL});
pool.query("UPDATE users SET balance=100 WHERE phone='01912345678' RETURNING balance")
 .then(r=>{console.log('Balance:',r.rows[0].balance);pool.end()});
