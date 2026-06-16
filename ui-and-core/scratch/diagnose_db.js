
const { createClient } = require('@supabase/supabase-js');
const dotenv = require('dotenv');
const path = require('path');
const fs = require('fs');

const envPath = path.join(__dirname, '../core/.env');
if (fs.existsSync(envPath)) {
  dotenv.config({ path: envPath });
}

const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_KEY;
const supabase = createClient(supabaseUrl, supabaseKey);

async function diagnose() {
  console.log('--- RECENT MESSAGES ---');
  const { data: messages, error } = await supabase
    .from('messages')
    .select('id, content, room_id, created_at, rooms(name)')
    .order('created_at', { ascending: false })
    .limit(10);

  if (error) {
    console.error('Error:', error.message);
  } else {
    messages.forEach(m => {
      console.log(`[${m.created_at}] Room: "${m.rooms?.name}" (${m.room_id})`);
      console.log(`Content: ${m.content.substring(0, 50)}...`);
      console.log('---');
    });
  }
}

diagnose();
