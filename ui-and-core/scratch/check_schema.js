
const { createClient } = require('@supabase/supabase-js');
const dotenv = require('dotenv');
const path = require('path');

// Try loading from multiple possible locations
dotenv.config({ path: path.join(__dirname, '.env') });
dotenv.config({ path: path.join(__dirname, '../.env') });
dotenv.config({ path: path.join(__dirname, '../../core/.env') });

const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_KEY;

if (!supabaseUrl || !supabaseKey) {
  console.error('Missing Supabase credentials in .env');
  console.log('Current __dirname:', __dirname);
  console.log('SUPABASE_URL:', !!supabaseUrl);
  process.exit(1);
}

const supabase = createClient(supabaseUrl, supabaseKey);

async function checkSchema() {
  console.log('Checking for new columns...');

  const { error: snapshotError } = await supabase
    .from('at_risk_snapshots')
    .select('resolved_at')
    .limit(1);
  
  if (snapshotError) {
    console.log('❌ resolved_at column MISSING in at_risk_snapshots:', snapshotError.message);
  } else {
    console.log('✅ resolved_at column EXISTS in at_risk_snapshots');
  }

  const { error: logError } = await supabase
    .from('ta_action_logs')
    .select('space_id')
    .limit(1);

  if (logError) {
    console.log('❌ space_id column MISSING in ta_action_logs:', logError.message);
  } else {
    console.log('✅ space_id column EXISTS in ta_action_logs');
  }
}

checkSchema();
