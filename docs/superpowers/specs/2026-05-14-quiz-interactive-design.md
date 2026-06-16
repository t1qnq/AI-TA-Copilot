# Quiz Interactive Feature Design

**Created:** 2026-05-14  
**Status:** Design Approved  
**Feature:** Interactive Quiz Mode for Recap Workflow

---

## 📌 Overview

Tính năng Quiz trắc nghiệm tương tác trong Recap Workflow, cho phép TA tạo quiz từ bài giảng và gửi vào room chat để học viên làm bài.

### Key Requirements

- ✅ **No timer** - Học viên làm thoải mái
- ✅ **One attempt only** - Không được làm lại
- ✅ **Daily summary** - TA xem kết quả tổng hợp sau 1 ngày
- ✅ **In-chat delivery** - Quiz hiển thị trong kênh chat ngay sau bài giảng
- ✅ **Flag card style** - Mỗi câu hỏi là 1 card riêng biệt

---

## 🎯 User Flow

### TA Flow

```
1. Upload PDF + Select spaces
   ↓
2. Click "Tạo phác thảo"
   ↓
3. Agent generates: Summary + Deadlines + Quiz (parallel)
   ↓
4. TA xem Quiz trong column 3 (edit mode)
   ↓
5. TA edit/refine quiz nếu cần
   ↓
6. Click "Gửi vào room"
   ↓
7. Quiz được send vào chat như interactive card
```

### Student Flow

```
1. See quiz message in chat (after lecture)
   ↓
2. Click "Bắt đầu bài quiz"
   ↓
3. Answer questions (1 card at a time)
   ↓
4. Navigate: Previous / Next
   ↓
5. Click "Nộp bài"
   ↓
6. See immediate results (score, correct/wrong)
   ↓
7. Cannot retake (one attempt only)
```

### TA Summary Flow

```
1. After 24 hours, check "Quiz Results" in dashboard
   ↓
2. View summary: % pass rate, avg score, topic breakdown
   ↓
3. Drill down: See each student's performance
   ↓
4. Identify weak topics (questions with most wrong answers)
```

---

## 🏗️ Architecture

### Data Models

#### Quiz (Main Table)

```typescript
interface Quiz {
  id: string; // UUID
  space_id: string; // Link to class/space
  lesson_id: string; // Link to lesson/recap
  
  // Quiz metadata
  title: string;
  description: string;
  total_questions: number;
  passing_score: number; // Default: 60
  
  // Timing
  time_limit_minutes: null; // Always null (no timer)
  
  // Status
  status: 'draft' | 'published' | 'archived';
  
  // Generated from AI
  generated_at: DateTime;
  generated_from: string; // "recap_session_xyz"
  
  // Delivery
  sent_to_chat_at: DateTime | null;
  chat_message_id: string | null;
  
  // Summary schedule
  summary_generated_at: DateTime | null;
  summary_available_until: DateTime; // 24 hours from send
  
  timestamps: {
    created_at: DateTime;
    updated_at: DateTime;
  };
}
```

#### Question

```typescript
interface Question {
  id: string; // UUID
  quiz_id: string; // FK to Quiz
  
  // Content
  order: number; // 1, 2, 3...
  topic: string; // "Supervised Learning"
  difficulty: 'easy' | 'medium' | 'hard';
  question_text: string;
  
  // Options (stored as JSON)
  options: {
    id: 'a' | 'b' | 'c' | 'd';
    text: string;
  }[];
  
  // Answer
  correct_answer: 'a' | 'b' | 'c' | 'd';
  explanation: string;
  
  timestamps: {
    created_at: DateTime;
    updated_at: DateTime;
  };
}
```

#### QuizAttempt (Student Responses)

```typescript
interface QuizAttempt {
  id: string; // UUID
  quiz_id: string; // FK to Quiz
  student_id: string; // FK to user
  
  // Answers (stored as JSON)
  answers: {
    question_id: string;
    selected_option: 'a' | 'b' | 'c' | 'd';
    is_correct: boolean;
    time_spent_seconds: number;
  }[];
  
  // Scoring
  total_score: number; // 0-100
  passed: boolean;
  
  // Timing
  started_at: DateTime;
  submitted_at: DateTime;
  
  timestamps: {
    created_at: DateTime;
  };
}
```

#### QuizSummary (Daily Aggregates)

```typescript
interface QuizSummary {
  id: string; // UUID
  quiz_id: string; // FK to Quiz
  
  // Aggregate stats
  total_attempts: number;
  passed_count: number;
  failed_count: number;
  pass_rate: number; // Percentage
  average_score: number;
  
  // Topic breakdown
  topic_performance: {
    topic: string;
    correct_count: number;
    total_questions: number;
    accuracy_rate: number;
  }[];
  
  // Question analysis
  question_difficulty: {
    question_id: string;
    wrong_count: number;
    total_attempts: number;
    difficulty_rank: number; // Most wrong = hardest
  }[];
  
  // Time window
  period_start: DateTime;
  period_end: DateTime; // 24 hours
  
  timestamps: {
    generated_at: DateTime;
  };
}
```

---

## 📡 API Endpoints

### Quiz Management (TA)

| Endpoint | Method | Purpose | Request | Response |
|----------|--------|---------|---------|----------|
| `/ta/quiz/generate` | POST | Generate quiz from recap | `{ recap_id, space_id }` | `{ quiz: Quiz }` |
| `/ta/quiz/:id` | GET | Get quiz for editing | - | `{ quiz: Quiz, questions: Question[] }` |
| `/ta/quiz/:id` | PUT | Update quiz | `{ title, description, questions: [...] }` | `{ quiz: Quiz }` |
| `/ta/quiz/:id/send` | POST | Send to chat | `{ space_id, chat_channel_id }` | `{ message_id, sent_at }` |

### Quiz Delivery (Students)

| Endpoint | Method | Purpose | Request | Response |
|----------|--------|---------|---------|----------|
| `/chat/quiz/:id` | GET | Get quiz to take | - | `{ quiz: Quiz, can_attempt: boolean }` |
| `/chat/quiz/:id/submit` | POST | Submit answers | `{ answers: [...] }` | `{ score, passed, results }` |
| `/chat/quiz/:id/results` | GET | View own results | - | `{ score, passed, breakdown }` |

### Results & Analytics (TA)

| Endpoint | Method | Purpose | Request | Response |
|----------|--------|---------|---------|----------|
| `/ta/quiz/:id/summary` | GET | Get daily summary | - | `{ summary: QuizSummary }` |
| `/ta/quiz/:id/attempts` | GET | List all attempts | `{ page, limit }` | `{ attempts: QuizAttempt[], total }` |
| `/ta/quiz/:id/export` | GET | Export to CSV | - | CSV file |

---

## 🧩 Frontend Components

### Directory Structure

```
ui-and-core/ui/src/components/ta/
├── QuizWorkflow.jsx              # Main container (TA edit mode)
│   ├── QuizEditor.jsx            # TA view - 3-column inline edit
│   │   ├── QuizHeader.jsx
│   │   ├── QuestionList.jsx
│   │   ├── QuestionEditor.jsx
│   │   └── QuizPreview.jsx
│   └── QuizSendDialog.jsx        # Confirmation before sending
├── QuizPlayer.jsx                # Student view - Interactive mode
│   ├── QuizStartScreen.jsx       # "Bắt đầu bài quiz" card
│   ├── QuizSession.jsx           # Active quiz session
│   │   ├── QuestionCard.jsx      # Single question (flag card style)
│   │   ├── QuizNavigation.jsx    # Previous / Next buttons
│   │   └── QuizTimer.jsx         # Hidden timer (tracking only)
│   └── QuizResults.jsx           # Results screen
└── QuizSummary.jsx               # TA dashboard - Daily summary
    ├── SummaryOverview.jsx
    ├── TopicBreakdown.jsx
    └── StudentList.jsx
```

### QuizWorkflow.jsx (TA Edit Mode)

```jsx
// Component structure for TA editing quiz
<QuizWorkflow quizId="uuid">
  <QuizHeader>
    <QuizTitle />
    <ActionButtons>
      <ReGenerateButton />
      <PreviewButton />
      <SendButton />
    </ActionButtons>
  </QuizHeader>
  
  <QuestionList>
    <QuestionEditor 
      question={question}
      onEdit={(updated) => updateQuestion(updated)}
      onDelete={() => removeQuestion()}
      onMoveUp={() => reorder('up')}
      onMoveDown={() => reorder('down')}
    />
  </QuestionList>
</QuizWorkflow>
```

### QuizPlayer.jsx (Student Mode)

```jsx
// Interactive quiz experience
<QuizPlayer quizId="uuid">
  {!hasStarted ? (
    <QuizStartScreen 
      totalQuestions={10}
      onStart={() => startQuiz()}
    />
  ) : !hasSubmitted ? (
    <QuizSession>
      <QuestionCard 
        question={currentQuestion}
        selectedOption={selectedOption}
        onSelect={handleSelect}
        onNext={handleNext}
      />
      <QuizNavigation 
        current={currentIndex}
        total={totalQuestions}
        onPrev={handlePrev}
        onNext={handleNext}
      />
    </QuizSession>
  ) : (
    <QuizResults 
      score={score}
      passed={passed}
      onReview={() => showReviewMode()}
    />
  )}
</QuizPlayer>
```

---

## 🤖 AI Integration

### Quiz Generation Prompt

```markdown
Bạn là trợ lý tạo câu hỏi trắc nghiệm từ bài giảng.

CONTEXT:
- Lecture topic: {{lecture_topic}}
- Key concepts: {{key_concepts}}
- Difficulty level: balanced (easy/medium/hard mix)

YÊU CẦU:
1. Tạo 10 câu hỏi trắc nghiệm từ nội dung bài giảng
2. Mỗi câu có 4 đáp án (A, B, C, D)
3. Chỉ có 1 đáp án đúng duy nhất
4. Phân bổ độ khó: 3 easy, 5 medium, 2 hard
5. Bao gồm giải thích ngắn (1-2 câu) cho đáp án đúng

CÁC CHỦ ĐỀ NÊN CÓ:
- Giới thiệu khái niệm cơ bản
- Quy trình/phương pháp
- Ứng dụng thực tế
- Xử lý tình huống

OUTPUT FORMAT (BẮT BUỘC - JSON ONLY):
```json
{
  "quiz": {
    "title": "Quiz - {{topic}}",
    "description": "Ôn tập kiến thức bài giảng hôm nay",
    "total_questions": 10,
    "time_limit_minutes": null,
    "passing_score": 60,
    "questions": [
      {
        "order": 1,
        "topic": "Chủ đề câu hỏi",
        "difficulty": "easy",
        "question_text": "Nội dung câu hỏi?",
        "options": [
          { "id": "a", "text": "Đáp án A" },
          { "id": "b", "text": "Đáp án B" },
          { "id": "c", "text": "Đáp án C" },
          { "id": "d", "text": "Đáp án D" }
        ],
        "correct_answer": "b",
        "explanation": "Giải thích ngắn tại sao đáp án này đúng."
      }
    ]
  }
}
```

TUYỆT ĐỐI KHÔNG thêm nội dung nào khác ngoài JSON.
```

### Generation Flow

```typescript
// Parallel generation with recap
async function generateRecapWithQuiz(spaceId: string, pdfContent: string) {
  const [recapResponse, quizResponse] = await Promise.all([
    // Generate recap (existing)
    agent.generateRecap({
      prompt: buildRecapPrompt(pdfContent),
    }),
    
    // Generate quiz (new)
    agent.generateQuiz({
      prompt: buildQuizPrompt(pdfContent),
    })
  ]);
  
  return {
    recap: parseRecap(recapResponse),
    quiz: parseQuiz(quizResponse)
  };
}
```

---

## 📨 Chat Integration

### Quiz Message Card (Chat Display)

When TA sends quiz to chat, it appears as an interactive card:

```
┌─────────────────────────────────────────────────┐
│ 📝 QUIZ CHALLENGE                               │
├─────────────────────────────────────────────────┤
│ Title: Quiz - Machine Learning Basics           │
│                                                 │
│ Ôn tập kiến thức bài giảng hôm nay              │
│                                                 │
│ 🔢 10 câu hỏi    ⏱️ Không giới hạn thời gian    │
│ ✅ Cần 60 điểm để đậu                           │
│                                                 │
│ ⚠️ Lưu: Chỉ được làm 1 lần duy nhất             │
│                                                 │
│ ┌─────────────────────────────────────────┐   │
│ │    🚀 BẮT ĐẦU BÀI QUIZ                  │   │
│ └─────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
```

### Chat Message Schema

```json
{
  "type": "quiz_challenge",
  "quiz_id": "uuid",
  "title": "Quiz - Machine Learning Basics",
  "description": "Ôn tập kiến thức bài giảng hôm nay",
  "total_questions": 10,
  "can_attempt": true,
  "attempted": false,
  "action_url": "/chat/quiz/{quiz_id}"
}
```

---

## 📊 Summary Generation (Daily)

### Cron Job: Daily Summary

```typescript
// Runs every day at 23:00
async function generateDailyQuizSummaries() {
  const oneDayAgo = DateTime.now().minus({ days: 1 });
  
  const quizzes = await db.quizzes.findMany({
    where: {
      sent_to_chat_at: { gte: oneDayAgo },
      summary_generated_at: null
    },
    include: {
      attempts: true,
      questions: true
    }
  });
  
  for (const quiz of quizzes) {
    const summary = calculateQuizSummary(quiz);
    
    await db.quizSummary.create({
      quiz_id: quiz.id,
      ...summary,
      period_start: oneDayAgo,
      period_end: DateTime.now()
    });
    
    await db.quizzes.update({
      id: quiz.id,
      summary_generated_at: DateTime.now()
    });
  }
}
```

### Summary Calculation

```typescript
function calculateQuizSummary(quiz: Quiz): QuizSummary {
  const totalAttempts = quiz.attempts.length;
  const passedCount = quiz.attempts.filter(a => a.passed).length;
  const failedCount = totalAttempts - passedCount;
  
  const topicPerformance = {};
  const questionDifficulty = {};
  
  for (const attempt of quiz.attempts) {
    for (const answer of attempt.answers) {
      // Topic breakdown
      const question = quiz.questions.find(q => q.id === answer.question_id);
      if (!topicPerformance[question.topic]) {
        topicPerformance[question.topic] = { correct: 0, total: 0 };
      }
      topicPerformance[question.topic].total++;
      if (answer.is_correct) {
        topicPerformance[question.topic].correct++;
      }
      
      // Question difficulty
      if (!questionDifficulty[question.id]) {
        questionDifficulty[question.id] = { wrong: 0, total: 0 };
      }
      questionDifficulty[question.id].total++;
      if (!answer.is_correct) {
        questionDifficulty[question.id].wrong++;
      }
    }
  }
  
  return {
    total_attempts: totalAttempts,
    passed_count: passedCount,
    failed_count: failedCount,
    pass_rate: totalAttempts > 0 ? (passedCount / totalAttempts) * 100 : 0,
    average_score: calculateAverageScore(quiz.attempts),
    topic_performance: Object.entries(topicPerformance).map(([topic, data]) => ({
      topic,
      correct_count: data.correct,
      total_questions: data.total,
      accuracy_rate: (data.correct / data.total) * 100
    })),
    question_difficulty: Object.entries(questionDifficulty).map(([qid, data]) => ({
      question_id: qid,
      wrong_count: data.wrong,
      total_attempts: data.total,
      difficulty_rank: data.total > 0 ? (data.wrong / data.total) : 0
    })).sort((a, b) => b.difficulty_rank - a.difficulty_rank)
  };
}
```

---

## 🔒 Security & Validation

### Quiz Submission Validation

```typescript
async function submitQuizAttempt(quizId: string, studentId: string, answers: Answer[]) {
  // 1. Check if quiz exists and is published
  const quiz = await db.quizzes.find({ id: quizId });
  if (!quiz || quiz.status !== 'published') {
    throw new Error('Quiz không khả dụng');
  }
  
  // 2. Check if student already attempted
  const existingAttempt = await db.quizAttempts.find({
    where: { quiz_id: quizId, student_id: studentId }
  });
  if (existingAttempt) {
    throw new Error('Bạn đã làm quiz này rồi, không được làm lại');
  }
  
  // 3. Validate answers format
  if (!isValidAnswerFormat(answers, quiz.questions)) {
    throw new Error('Định dạng câu trả lời không hợp lệ');
  }
  
  // 4. Calculate score
  const results = calculateScore(answers, quiz.questions);
  
  // 5. Save attempt
  const attempt = await db.quizAttempts.create({
    quiz_id: quizId,
    student_id: studentId,
    answers,
    total_score: results.score,
    passed: results.score >= quiz.passing_score,
    started_at: DateTime.now(),
    submitted_at: DateTime.now()
  });
  
  return { score: results.score, passed: results.passed };
}
```

---

## 🎨 UI/UX Details

### Question Card (Flag Card Style)

```jsx
<QuestionCard 
  question={question}
  order={3}
  selectedOption="b"
  onSelect={handleSelect}
>
  {/* Header */}
  <div className="question-header">
    <span className="topic-badge">Supervised Learning</span>
    <span className="question-number">Câu 3/10</span>
  </div>
  
  {/* Question */}
  <div className="question-text">
    Trong Supervised Learning, dữ liệu cần có đặc điểm gì?
  </div>
  
  {/* Options */}
  <div className="options-grid">
    {question.options.map(option => (
      <div 
        key={option.id}
        className={`option-card ${selectedOption === option.id ? 'selected' : ''}`}
        onClick={() => onSelect(option.id)}
      >
        <span className="option-letter">{option.id.toUpperCase()}</span>
        <span className="option-text">{option.text}</span>
      </div>
    ))}
  </div>
  
  {/* Navigation */}
  <div className="question-footer">
    <button onClick={onPrev} disabled={order === 1}>Previous</button>
    <button onClick={onNext}>Next</button>
  </div>
</QuestionCard>
```

### Progress Indicator

```jsx
<QuizProgress current={3} total={10} answered={[1,2,3]}>
  <div className="progress-bar">
    <div className="progress-segment completed"></div>
    <div className="progress-segment completed"></div>
    <div className="progress-segment current active"></div>
    <div className="progress-segment pending"></div>
    <div className="progress-segment pending"></div>
    {/* ... */}
  </div>
</QuizProgress>
```

---

## 🧪 Testing Strategy

### Unit Tests

- Quiz generation from recap content
- Score calculation logic
- Attempt validation (one attempt only)
- Summary aggregation

### Integration Tests

- Full quiz workflow (generate → edit → send → attempt → summary)
- Chat message delivery
- Daily cron job execution

### E2E Tests

- TA creates quiz, sends to chat
- Student takes quiz, submits, sees results
- TA views summary after 24 hours

---

## 📅 Implementation Phases

### Phase 1: Core Quiz Generation (Week 1)
- [ ] AI prompt for quiz generation
- [ ] `/ta/quiz/generate` endpoint
- [ ] QuizEditor component (TA edit mode)
- [ ] Database schema migration

### Phase 2: Quiz Player (Week 2)
- [ ] QuizPlayer component (student mode)
- [ ] QuestionCard component (flag card style)
- [ ] `/chat/quiz/:id` endpoints
- [ ] Attempt validation & scoring

### Phase 3: Chat Integration (Week 3)
- [ ] Quiz message card in chat
- [ ] Send quiz to chat feature
- [ ] Real-time notifications

### Phase 4: Analytics & Summary (Week 4)
- [ ] Daily summary cron job
- [ ] QuizSummary component (TA dashboard)
- [ ] `/ta/quiz/:id/summary` endpoint
- [ ] Export to CSV

---

## 🚨 Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| AI generates invalid JSON | Quiz creation fails | Fallback regex parser, manual edit option |
| Students find workaround to retake | Cheating | Strict backend validation, user session check |
| Summary calculation slow with many attempts | Performance | Batch processing, cache summary results |
| Chat message not rendering interactive card | UX broken | Fallback to link, progressive enhancement |

---

## ✅ Success Metrics

- Quiz generation success rate > 95%
- Average time to complete quiz < 20 minutes
- Student participation rate > 70%
- TA satisfaction score > 4/5

---

*Last updated: 2026-05-14*
*Author: A20 Team*