
import { createClient } from '@supabase/supabase-js';
import * as dotenv from 'dotenv';
import * as path from 'path';

dotenv.config({ path: path.join(__dirname, '../core/.env') });

const supabaseUrl = process.env.SUPABASE_URL;
const supabaseKey = process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_KEY;

if (!supabaseUrl || !supabaseKey) {
  console.error('Missing Supabase credentials in .env');
  process.exit(1);
}

const supabase = createClient(supabaseUrl, supabaseKey);

async function diagnose() {
  console.log('--- DIAGNOSING SPACES & ROOMS ---');
  
  const { data: spaces, error: spaceError } = await supabase.from('spaces').select('id, name');
  if (spaceError) {
    console.error('Error fetching spaces:', spaceError.message);
    return;
  }

  for (const space of spaces) {
    console.log(`\nSpace: ${space.name} (${space.id})`);
    const { data: rooms, error: roomError } = await supabase.from('rooms').select('id, name').eq('space_id', space.id);
    if (roomError) {
      console.error(`  Error fetching rooms: ${roomError.message}`);
      continue;
    }
    
    if (rooms.length === 0) {
      console.log('  (No rooms found)');
    } else {
      rooms.forEach(r => console.log(`  - Room: "${r.name}" (${r.id})`));
    }
  }

  console.log('\n--- CHECKING PENDING DRAFTS ---');
  const { data: drafts } = await supabase.from('ai_summary_drafts').select('id, status, draft_type, space_id').limit(5);
  console.log(drafts);
}

diagnose();
