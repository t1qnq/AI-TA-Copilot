-- ============================================
-- Quiz Feature - Fix Migration (Supabase)
-- Created: 2026-05-14
-- Purpose: Add missing columns to quizzes table
-- ============================================

-- Add missing columns to quizzes table if they don't exist
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS lesson_id UUID REFERENCES ai_summary_drafts(id) ON DELETE SET NULL;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS title TEXT NOT NULL DEFAULT '';
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS description TEXT;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS total_questions INTEGER NOT NULL DEFAULT 0;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS passing_score INTEGER NOT NULL DEFAULT 60;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS time_limit_minutes INTEGER;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'published', 'archived'));
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS generated_at TIMESTAMPTZ DEFAULT NOW();
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS generated_from TEXT;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS sent_to_chat_at TIMESTAMPTZ;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS chat_message_id TEXT;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS summary_generated_at TIMESTAMPTZ;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS summary_available_until TIMESTAMPTZ;
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS created_at TIMESTAMPTZ DEFAULT NOW();
ALTER TABLE quizzes ADD COLUMN IF NOT EXISTS updated_at TIMESTAMPTZ DEFAULT NOW();

-- Add indexes if they don't exist
CREATE INDEX IF NOT EXISTS idx_quizzes_space_id ON quizzes(space_id);
CREATE INDEX IF NOT EXISTS idx_quizzes_status ON quizzes(status);
CREATE INDEX IF NOT EXISTS idx_quizzes_lesson_id ON quizzes(lesson_id);

-- Create questions table if not exists
CREATE TABLE IF NOT EXISTS questions (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  quiz_id UUID NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,
  "order" INTEGER NOT NULL,
  topic TEXT NOT NULL,
  difficulty TEXT NOT NULL CHECK (difficulty IN ('easy', 'medium', 'hard')),
  question_text TEXT NOT NULL,
  options JSONB NOT NULL,
  correct_answer TEXT NOT NULL CHECK (correct_answer IN ('a', 'b', 'c', 'd')),
  explanation TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_questions_quiz_id ON questions(quiz_id);
CREATE INDEX IF NOT EXISTS idx_questions_difficulty ON questions(difficulty);
CREATE INDEX IF NOT EXISTS idx_questions_topic ON questions(topic);

-- Create quiz_attempts table if not exists
CREATE TABLE IF NOT EXISTS quiz_attempts (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  quiz_id UUID NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  answers JSONB NOT NULL,
  total_score INTEGER NOT NULL,
  passed BOOLEAN NOT NULL,
  started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  submitted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_quiz_attempts_quiz_id ON quiz_attempts(quiz_id);
CREATE INDEX IF NOT EXISTS idx_quiz_attempts_user_id ON quiz_attempts(user_id);
CREATE INDEX IF NOT EXISTS idx_quiz_attempts_quiz_user ON quiz_attempts(quiz_id, user_id);
CREATE INDEX IF NOT EXISTS idx_quiz_attempts_submitted_at ON quiz_attempts(submitted_at);

CREATE UNIQUE INDEX IF NOT EXISTS idx_quiz_attempts_unique_user_quiz
  ON quiz_attempts(quiz_id, user_id)
  WHERE submitted_at IS NOT NULL;

-- Create quiz_summaries table if not exists
CREATE TABLE IF NOT EXISTS quiz_summaries (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  quiz_id UUID NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,
  total_attempts INTEGER NOT NULL DEFAULT 0,
  passed_count INTEGER NOT NULL DEFAULT 0,
  failed_count INTEGER NOT NULL DEFAULT 0,
  pass_rate DECIMAL(5,2) NOT NULL DEFAULT 0,
  average_score DECIMAL(5,2) NOT NULL DEFAULT 0,
  topic_performance JSONB,
  question_difficulty JSONB,
  period_start TIMESTAMPTZ NOT NULL,
  period_end TIMESTAMPTZ NOT NULL,
  generated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_quiz_summaries_quiz_id ON quiz_summaries(quiz_id);
CREATE INDEX IF NOT EXISTS idx_quiz_summaries_period ON quiz_summaries(period_start, period_end);
CREATE INDEX IF NOT EXISTS idx_quiz_summaries_quiz_period ON quiz_summaries(quiz_id, period_start);

-- Enable RLS
ALTER TABLE quizzes ENABLE ROW LEVEL SECURITY;
ALTER TABLE questions ENABLE ROW LEVEL SECURITY;
ALTER TABLE quiz_attempts ENABLE ROW LEVEL SECURITY;
ALTER TABLE quiz_summaries ENABLE ROW LEVEL SECURITY;

-- Drop existing policies if any (to avoid conflicts)
DROP POLICY IF EXISTS "TAs can view quizzes" ON quizzes;
DROP POLICY IF EXISTS "Students can view published quizzes" ON quizzes;
DROP POLICY IF EXISTS "TAs can view questions" ON questions;
DROP POLICY IF EXISTS "Students can view published quiz questions" ON questions;
DROP POLICY IF EXISTS "Users can view own attempts" ON quiz_attempts;
DROP POLICY IF EXISTS "TAs can view all attempts" ON quiz_attempts;
DROP POLICY IF EXISTS "TAs can create quizzes" ON quizzes;
DROP POLICY IF EXISTS "TAs can update quizzes" ON quizzes;
DROP POLICY IF EXISTS "TAs can delete quizzes" ON quizzes;
DROP POLICY IF EXISTS "Students can submit attempts" ON quiz_attempts;

-- Recreate RLS policies
CREATE POLICY "TAs can view quizzes" ON quizzes FOR SELECT USING (
  EXISTS (
    SELECT 1 FROM space_members
    WHERE space_members.space_id = quizzes.space_id
    AND space_members.user_id = auth.uid()
    AND space_members.role IN ('owner', 'admin')
  )
);

CREATE POLICY "Students can view published quizzes" ON quizzes FOR SELECT USING (
  status = 'published'
  AND EXISTS (
    SELECT 1 FROM space_members
    WHERE space_members.space_id = quizzes.space_id
    AND space_members.user_id = auth.uid()
  )
);

CREATE POLICY "TAs can view questions" ON questions FOR SELECT USING (
  EXISTS (
    SELECT 1 FROM quizzes
    JOIN space_members ON space_members.space_id = quizzes.space_id
    WHERE quizzes.id = questions.quiz_id
    AND space_members.user_id = auth.uid()
    AND space_members.role IN ('owner', 'admin')
  )
);

CREATE POLICY "Students can view published quiz questions" ON questions FOR SELECT USING (
  EXISTS (
    SELECT 1 FROM quizzes
    JOIN space_members ON space_members.space_id = quizzes.space_id
    WHERE quizzes.id = questions.quiz_id
    AND quizzes.status = 'published'
    AND space_members.user_id = auth.uid()
  )
);

CREATE POLICY "Users can view own attempts" ON quiz_attempts FOR SELECT USING (user_id = auth.uid());

CREATE POLICY "TAs can view all attempts" ON quiz_attempts FOR SELECT USING (
  EXISTS (
    SELECT 1 FROM quizzes
    JOIN space_members ON space_members.space_id = quizzes.space_id
    WHERE quizzes.id = quiz_attempts.quiz_id
    AND space_members.user_id = auth.uid()
    AND space_members.role IN ('owner', 'admin')
  )
);

CREATE POLICY "TAs can create quizzes" ON quizzes FOR INSERT WITH CHECK (
  EXISTS (
    SELECT 1 FROM space_members
    WHERE space_members.space_id = quizzes.space_id
    AND space_members.user_id = auth.uid()
    AND space_members.role IN ('owner', 'admin')
  )
);

CREATE POLICY "TAs can update quizzes" ON quizzes FOR UPDATE USING (
  EXISTS (
    SELECT 1 FROM space_members
    WHERE space_members.space_id = quizzes.space_id
    AND space_members.user_id = auth.uid()
    AND space_members.role IN ('owner', 'admin')
  )
);

CREATE POLICY "TAs can delete quizzes" ON quizzes FOR DELETE USING (
  EXISTS (
    SELECT 1 FROM space_members
    WHERE space_members.space_id = quizzes.space_id
    AND space_members.user_id = auth.uid()
    AND space_members.role IN ('owner', 'admin')
  )
);

CREATE POLICY "Students can submit attempts" ON quiz_attempts FOR INSERT WITH CHECK (user_id = auth.uid());
