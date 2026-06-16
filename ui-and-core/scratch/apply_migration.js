
const { Client } = require('pg');
const dotenv = require('dotenv');
const path = require('path');
const fs = require('fs');

dotenv.config({ path: path.join(__dirname, '.env') });
dotenv.config({ path: path.join(__dirname, '../.env') });

const connectionString = process.env.DATABASE_URL || process.env.DIRECT_URL;

if (!connectionString) {
  console.error('Missing DATABASE_URL or DIRECT_URL in .env');
  process.exit(1);
}

async function applyMigration() {
  const client = new Client({ connectionString });
  try {
    await client.connect();
    console.log('Connected to database.');

    const sqlPath = path.join(__dirname, '../migrations/024_fix_ta_dashboard_schema.sql');
    if (!fs.existsSync(sqlPath)) {
      console.error('Migration file not found at:', sqlPath);
      process.exit(1);
    }

    const sql = fs.readFileSync(sqlPath, 'utf8');
    console.log('Applying migration...');
    await client.query(sql);
    console.log('✅ Migration applied successfully!');
  } catch (err) {
    console.error('❌ Error applying migration:', err.message);
  } finally {
    await client.end();
  }
}

applyMigration();
