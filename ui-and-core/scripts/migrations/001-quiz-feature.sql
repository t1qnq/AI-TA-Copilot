-- ============================================
-- Quiz Feature - Database Schema
-- Created: 2026-05-14
-- Purpose: Support interactive quiz in TA Dashboard
-- ============================================

-- 1. QUIZ TABLE (Main quiz definition)
CREATE TABLE IF NOT EXISTS quizzes (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  space_id UUID NOT NULL REFERENCES spaces(id) ON DELETE CASCADE,
  lesson_id UUID REFERENCES ai_summary_drafts(id) ON DELETE SET NULL,

  -- Quiz metadata
  title TEXT NOT NULL,
  description TEXT,
  total_questions INTEGER NOT NULL DEFAULT 0,
  passing_score INTEGER NOT NULL DEFAULT 60,

  -- Timing (no timer - always null)
  time_limit_minutes INTEGER, -- Always null for this feature

  -- Status
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'published', 'archived')),

  -- Generation info
  generated_at TIMESTAMPTZ DEFAULT NOW(),
  generated_from TEXT, -- "recap_session_xyz" or similar

  -- Delivery tracking
  sent_to_chat_at TIMESTAMPTZ,
  chat_message_id TEXT,

  -- Summary scheduling
  summary_generated_at TIMESTAMPTZ,
  summary_available_until TIMESTAMPTZ,

  -- Timestamps
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_quizzes_space_id ON quizzes(space_id);
CREATE INDEX idx_quizzes_status ON quizzes(status);
CREATE INDEX idx_quizzes_lesson_id ON quizzes(lesson_id);

-- 2. QUESTIONS TABLE (Quiz questions)
CREATE TABLE IF NOT EXISTS questions (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  quiz_id UUID NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,

  -- Content
  "order" INTEGER NOT NULL,
  topic TEXT NOT NULL,
  difficulty TEXT NOT NULL CHECK (difficulty IN ('easy', 'medium', 'hard')),
  question_text TEXT NOT NULL,

  -- Options (stored as JSON array)
  options JSONB NOT NULL, -- [{id: "a", text: "..."}, ...]

  -- Answer
  correct_answer TEXT NOT NULL CHECK (correct_answer IN ('a', 'b', 'c', 'd')),
  explanation TEXT,

  -- Timestamps
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_questions_quiz_id ON questions(quiz_id);
CREATE INDEX idx_questions_difficulty ON questions(difficulty);
CREATE INDEX idx_questions_topic ON questions(topic);

-- 3. QUIZ_ATTEMPTS TABLE (Student responses)
CREATE TABLE IF NOT EXISTS quiz_attempts (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  quiz_id UUID NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,

  -- Answers (stored as JSON array)
  answers JSONB NOT NULL, -- [{question_id, selected_option, is_correct, time_spent_seconds}, ...]

  -- Scoring
  total_score INTEGER NOT NULL,
  passed BOOLEAN NOT NULL,

  -- Timing
  started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  submitted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

  -- Timestamps
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_quiz_attempts_quiz_id ON quiz_attempts(quiz_id);
CREATE INDEX idx_quiz_attempts_user_id ON quiz_attempts(user_id);
CREATE INDEX idx_quiz_attempts_quiz_user ON quiz_attempts(quiz_id, user_id);
CREATE INDEX idx_quiz_attempts_submitted_at ON quiz_attempts(submitted_at);

-- Ensure one attempt per user per quiz
CREATE UNIQUE INDEX idx_quiz_attempts_unique_user_quiz
  ON quiz_attempts(quiz_id, user_id)
  WHERE submitted_at IS NOT NULL;

-- 4. QUIZ_SUMMARIES TABLE (Daily aggregates)
CREATE TABLE IF NOT EXISTS quiz_summaries (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  quiz_id UUID NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,

  -- Aggregate stats
  total_attempts INTEGER NOT NULL DEFAULT 0,
  passed_count INTEGER NOT NULL DEFAULT 0,
  failed_count INTEGER NOT NULL DEFAULT 0,
  pass_rate DECIMAL(5,2) NOT NULL DEFAULT 0,
  average_score DECIMAL(5,2) NOT NULL DEFAULT 0,

  -- Topic breakdown (JSON array)
  topic_performance JSONB, -- [{topic, correct_count, total_questions, accuracy_rate}, ...]

  -- Question analysis (JSON array)
  question_difficulty JSONB, -- [{question_id, wrong_count, total_attempts, difficulty_rank}, ...]

  -- Time window
  period_start TIMESTAMPTZ NOT NULL,
  period_end TIMESTAMPTZ NOT NULL,

  -- Generation timestamp
  generated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_quiz_summaries_quiz_id ON quiz_summaries(quiz_id);
CREATE INDEX idx_quiz_summaries_period ON quiz_summaries(period_start, period_end);
-- Fix #9: Composite index for quiz summary queries
CREATE INDEX idx_quiz_summaries_quiz_period ON quiz_summaries(quiz_id, period_start);

-- 5. Triggers for updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_quizzes_updated_at BEFORE UPDATE ON quizzes
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_questions_updated_at BEFORE UPDATE ON questions
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- 6. RLS Policies (Row Level Security)

-- Quizzes: TA can read/write, students can read published
ALTER TABLE quizzes ENABLE ROW LEVEL SECURITY;
ALTER TABLE questions ENABLE ROW LEVEL SECURITY;
ALTER TABLE quiz_attempts ENABLE ROW LEVEL SECURITY;
ALTER TABLE quiz_summaries ENABLE ROW LEVEL SECURITY;

-- Quiz read policy: TAs (owner/admin) and students in the space can read
CREATE POLICY "TAs can view quizzes" ON quizzes
  FOR SELECT USING (
    EXISTS (
      SELECT 1 FROM space_members
      WHERE space_members.space_id = quizzes.space_id
      AND space_members.user_id = auth.uid()
      AND space_members.role IN ('owner', 'admin')
    )
  );

CREATE POLICY "Students can view published quizzes" ON quizzes
  FOR SELECT USING (
    status = 'published'
    AND EXISTS (
      SELECT 1 FROM space_members
      WHERE space_members.space_id = quizzes.space_id
      AND space_members.user_id = auth.uid()
    )
  );

-- Questions: Follow quiz permissions
CREATE POLICY "TAs can view questions" ON questions
  FOR SELECT USING (
    EXISTS (
      SELECT 1 FROM quizzes
      JOIN space_members ON space_members.space_id = quizzes.space_id
      WHERE quizzes.id = questions.quiz_id
      AND space_members.user_id = auth.uid()
      AND space_members.role IN ('owner', 'admin')
    )
  );

CREATE POLICY "Students can view published quiz questions" ON questions
  FOR SELECT USING (
    EXISTS (
      SELECT 1 FROM quizzes
      JOIN space_members ON space_members.space_id = quizzes.space_id
      WHERE quizzes.id = questions.quiz_id
      AND quizzes.status = 'published'
      AND space_members.user_id = auth.uid()
    )
  );

-- Quiz attempts: Users can only see their own attempts
CREATE POLICY "Users can view own attempts" ON quiz_attempts
  FOR SELECT USING (user_id = auth.uid());

CREATE POLICY "TAs can view all attempts" ON quiz_attempts
  FOR SELECT USING (
    EXISTS (
      SELECT 1 FROM quizzes
      JOIN space_members ON space_members.space_id = quizzes.space_id
      WHERE quizzes.id = quiz_attempts.quiz_id
      AND space_members.user_id = auth.uid()
      AND space_members.role IN ('owner', 'admin')
    )
  );

-- Insert/Update policies (TAs only)
CREATE POLICY "TAs can create quizzes" ON quizzes FOR INSERT
  WITH CHECK (
    EXISTS (
      SELECT 1 FROM space_members
      WHERE space_members.space_id = quizzes.space_id
      AND space_members.user_id = auth.uid()
      AND space_members.role IN ('owner', 'admin')
    )
  );

CREATE POLICY "TAs can update quizzes" ON quizzes FOR UPDATE
  USING (
    EXISTS (
      SELECT 1 FROM space_members
      WHERE space_members.space_id = quizzes.space_id
      AND space_members.user_id = auth.uid()
      AND space_members.role IN ('owner', 'admin')
    )
  );

CREATE POLICY "TAs can delete quizzes" ON quizzes FOR DELETE
  USING (
    EXISTS (
      SELECT 1 FROM space_members
      WHERE space_members.space_id = quizzes.space_id
      AND space_members.user_id = auth.uid()
      AND space_members.role IN ('owner', 'admin')
    )
  );

-- Students can insert their own attempts
CREATE POLICY "Students can submit attempts" ON quiz_attempts FOR INSERT
  WITH CHECK (user_id = auth.uid());

-- 7. Helper function: Check if user already attempted quiz
CREATE OR REPLACE FUNCTION has_user_attempted_quiz(quiz_id UUID, user_id UUID)
RETURNS BOOLEAN AS $$
DECLARE
  attempt_count INTEGER;
BEGIN
  SELECT COUNT(*) INTO attempt_count
  FROM quiz_attempts
  WHERE quiz_attempts.quiz_id = quiz_id
  AND quiz_attempts.user_id = user_id;

  RETURN attempt_count > 0;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- 8. Helper function: Calculate quiz summary
CREATE OR REPLACE FUNCTION calculate_quiz_summary(quiz_id UUID)
RETURNS JSON AS $$
DECLARE
  result JSON;
BEGIN
  SELECT json_build_object(
    'total_attempts', COUNT(*),
    'passed_count', SUM(CASE WHEN passed THEN 1 ELSE 0 END),
    'failed_count', SUM(CASE WHEN NOT passed THEN 1 ELSE 0 END),
    'pass_rate', ROUND(CAST(SUM(CASE WHEN passed THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS NUMERIC), 2),
    'average_score', ROUND(AVG(total_score), 2)
  ) INTO result
  FROM quiz_attempts
  WHERE quiz_attempts.quiz_id = quiz_id
  AND quiz_attempts.submitted_at IS NOT NULL;

  RETURN result;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- ============================================
-- END OF MIGRATION
-- ============================================