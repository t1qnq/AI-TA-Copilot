# At-Risk Monitoring & AI Recap/Quiz Design Spec

**Created:** 2026-05-14  
**Status:** Draft - Awaiting Review  
**Author:** Claude Code  
**Related:** AT_RISK_ANALYSIS_IMPLEMENTATION.md, QUIZ_FIX_PLAN.md, RECAP_WORKFLOW_FIXES.md

---

## Executive Summary

This design extends the existing TA Dashboard with:

1. **Enhanced At-Risk Monitoring** - 3-source scoring system (last_seen, FastAPI signals, quiz avg score) with configurable weights
2. **Refined Recap Workflow** - 2 zones (summary + deadlines), chart removed from recap flow
3. **Quiz Interactive Enhancement** - Full question editing, multiple correct answers, AI regeneration with presets + custom instructions

---

## Part 1: At-Risk Monitoring (3-Source Scoring)

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                    At-Risk Scan Flow                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Step 1: Data Collection                                            │
│  ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐   │
│  │ Last Seen        │ │ FastAPI          │ │ Quiz Avg Score   │   │
│  │ (Supabase)       │ │ Analyzer         │ │ (30 days)        │   │
│  │ profiles.last_seen│ │ /at-risk/analyze│ │ quiz_attempts    │   │
│  └────────┬─────────┘ └────────┬─────────┘ └────────┬─────────┘   │
│           │                    │                    │             │
│           ▼                    ▼                    ▼             │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Step 2: Normalization Layer (0-10 scale each source)      │  │
│  │                                                            │  │
│  │  Last Seen:                                                │  │
│  │    < 24h    → 0 điểm                                       │  │
│  │    24-48h   → 0-5 điểm (linear interpolation)              │  │
│  │    48-72h   → 5-8 điểm (linear interpolation)              │  │
│  │    >= 72h   → 10 điểm                                      │  │
│  │                                                            │  │
│  │  FastAPI Signals:                                          │  │
│  │    0 signals      → 0 điểm                                 │  │
│  │    1-2 signals    → 3-6 điểm (based on signal weight)     │  │
│  │    3-5 signals    → 6-9 điểm                              │  │
│  │    6+ signals     → 10 điểm                               │  │
│  │                                                            │  │
│  │  Quiz Avg Score (INVERTED - low score = high risk):       │  │
│  │    90-100% avg    → 0 điểm                                │  │
│  │    70-89% avg     → 3-7 điểm                              │  │
│  │    50-69% avg     → 7-9 điểm                              │  │
│  │    < 50% avg      → 10 điểm                               │  │
│  │    No quiz        → 10 điểm (0 điểm theo requirement)      │  │
│  └────────────────────────────────────────────────────────────┘  │
│                           │                                       │
│                           ▼                                       │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Step 3: Weighted Sum (configurable in AI Settings)        │  │
│  │                                                            │  │
│  │  total_score = (last_norm * w1) + (fastapi_norm * w2)     │  │
│  │                  + (quiz_norm * w3)                        │  │
│  │                                                            │  │
│  │  Default weights:                                          │  │
│  │    w1 (last_seen)      = 0.3                               │  │
│  │    w2 (fastapi_signals) = 0.4                              │  │
│  │    w3 (quiz_avg_score)  = 0.3                              │  │
│  │                                                            │  │
│  │  TA can configure in AI Settings panel                     │  │
│  └────────────────────────────────────────────────────────────┘  │
│                           │                                       │
│                           ▼                                       │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Step 4: Threshold Classification                          │  │
│  │                                                            │  │
│  │    total_score < 3     → Safe (không hiển thị)            │  │
│  │    total_score 3-6     → Warning (🟡 badge)                │  │
│  │    total_score > 6     → Critical (🔴 badge)               │  │
│  └────────────────────────────────────────────────────────────┘  │
│                           │                                       │
│                           ▼                                       │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Step 5: Create/Update at_risk_snapshot                    │  │
│  │    (only if total_score >= 3)                              │  │
│  └────────────────────────────────────────────────────────────┘  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### API Endpoints

#### 1. POST `/api/ta/scan-at-risk`
Triggers at-risk scan for selected space(s).

**Request:**
```json
{
  "space_id": "uuid",
  "force_refresh": false  // Bypass cache if true
}
```

**Response:**
```json
{
  "success": true,
  "scanned_at": "2026-05-14T10:30:00Z",
  "students_analyzed": 25,
  "critical_count": 3,
  "warning_count": 7,
  "snapshots_created": 10
}
```

#### 2. GET `/api/ta/at-risk`
Fetch at-risk students for dashboard display.

**Query:**
```
?spaceId={uuid}
```

**Response:**
```json
{
  "success": true,
  "last_scanned": "2026-05-14T10:30:00Z",
  "students": [
    {
      "snapshot_id": "uuid",
      "sender_id": "user-uuid",
      "sender_name": "Nguyễn Văn A",
      "total_score": 7.5,
      "risk_level": "critical",
      "score_breakdown": {
        "last_seen_normalized": 8.0,
        "fastapi_normalized": 6.5,
        "quiz_normalized": 7.0,
        "weights_used": {
          "last_seen": 0.3,
          "fastapi_signals": 0.4,
          "quiz_avg_score": 0.3
        }
      },
      "signals": {
        "stuck_phrases": [...],
        "frustration_phrases": [...],
        "unanswered_questions": [...]
      },
      "created_at": "2026-05-14T10:30:00Z"
    }
  ]
}
```

#### 3. POST `/api/ta/at-risk/:snapshotId/resolve`
Mark an alert as resolved.

**Response:**
```json
{
  "success": true,
  "resolved_at": "2026-05-14T11:00:00Z",
  "resolved_by": "ta-uuid"
}
```

#### 4. GET `/api/ta/at-risk/analyze`
Real-time analysis (on-demand deep dive).

**Query:**
```
?spaceId={uuid}&hours=168
```

**Response:** (See AT_RISK_ANALYSIS_IMPLEMENTATION.md for full spec)

#### 5. POST `/api/ta/settings/at-risk-weights`
Configure scoring weights (TA settings).

**Request:**
```json
{
  "weights": {
    "last_seen": 0.25,
    "fastapi_signals": 0.45,
    "quiz_avg_score": 0.30
  },
  "thresholds": {
    "warning": 3.0,
    "critical": 6.0
  }
}
```

**Response:**
```json
{
  "success": true,
  "settings": {
    "weights": {...},
    "thresholds": {...}
  }
}
```

### Database Schema Changes

**New Table: `at_risk_settings`**
```sql
CREATE TABLE at_risk_settings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  space_id UUID REFERENCES spaces(id),
  weights JSONB NOT NULL DEFAULT '{
    "last_seen": 0.3,
    "fastapi_signals": 0.4,
    "quiz_avg_score": 0.3
  }'::jsonb,
  thresholds JSONB NOT NULL DEFAULT '{
    "warning": 3.0,
    "critical": 6.0
  }'::jsonb,
  updated_by UUID REFERENCES profiles(id),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(space_id)
);
```

**Updated: `at_risk_snapshots`**
```sql
ALTER TABLE at_risk_snapshots 
ADD COLUMN score_breakdown JSONB,
ADD COLUMN weights_applied JSONB;
```

### Scoring Algorithm Details

#### Normalization Functions

```typescript
// Last Seen Normalization
function normalizeLastSeen(hours: number): number {
  if (hours < 24) return 0;
  if (hours < 48) return (hours - 24) / 24 * 5;        // 0-5
  if (hours < 72) return 5 + (hours - 48) / 24 * 3;    // 5-8
  return 10;
}

// FastAPI Signals Normalization
function normalizeFastApiSignals(signals: Signal[]): number {
  const totalSignalWeight = signals.reduce((sum, s) => sum + s.weight, 0);
  const signalCount = signals.length;
  
  if (signalCount === 0) return 0;
  if (signalCount <= 2) return 3 + (totalSignalWeight / 2) * 3;  // 3-6
  if (signalCount <= 5) return 6 + (totalSignalWeight / 3) * 3;  // 6-9
  return 10;
}

// Quiz Avg Score Normalization (INVERTED)
function normalizeQuizAvg(avgScore: number | null): number {
  if (avgScore === null) return 10;  // No quiz = 10 điểm rủi ro
  if (avgScore >= 90) return 0;
  if (avgScore >= 70) return 3 + ((89 - avgScore) / 19) * 4;   // 3-7
  if (avgScore >= 50) return 7 + ((69 - avgScore) / 19) * 2;   // 7-9
  return 10;
}

// Weighted Sum
function calculateTotalScore(
  lastNorm: number,
  fastapiNorm: number,
  quizNorm: number,
  weights: AtRiskWeights
): number {
  return (lastNorm * weights.last_seen) +
         (fastapiNorm * weights.fastapi_signals) +
         (quizNorm * weights.quiz_avg_score);
}

// Risk Level Classification
function getRiskLevel(score: number, thresholds: AtRiskThresholds): RiskLevel {
  if (score < thresholds.warning) return 'safe';
  if (score <= thresholds.critical) return 'warning';
  return 'critical';
}
```

---

## Part 2: AI Recap Workflow (Refined - 2 Zones)

### Design Decision

**Chart removed from recap flow** - Chart generation is complex and better suited for agent chat (`/api/v1/summary_chart`). Recap workflow now has **2 zones only**:
1. Summary
2. Deadlines

### UI Layout

```
┌─────────────────────────────────────────────────────────────┐
│  📝 Tóm tắt bài giảng                    [Edit] [Duyệt]    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────────────────┐  ┌─────────────────────────┐  │
│  │  📄 Tóm tắt             │  │  📅 Deadlines           │  │
│  │                         │  │                         │  │
│  │  ### Nội dung chính    │  │  ┌─────────────────────┐ │  │
│  │  1. Topic A được giải   │  │  │ • Bài tập 1        │ │  │
│  │     thích chi tiết...   │  │  │   ⏰ 2026-05-20    │ │  │
│  │                         │  │  │   [✏️] [🗑️]       │ │  │
│  │  ## Các điểm quan trọng│  │  ├─────────────────────┤ │  │
│  │  - Điểm 1: ...         │  │  │ • Project due       │ │  │
│  │  - Điểm 2: ...         │  │  │   ⏰ 2026-05-25    │ │  │
│  │                         │  │  │   [✏️] [🗑️]       │ │  │
│  │  [Edit mode: WYSIWYG]  │  │  │                     │ │  │
│  │                         │  │  │  [+ Thêm deadline] │ │  │
│  │                         │  │  └─────────────────────┘ │  │
│  └─────────────────────────┘  └─────────────────────────┘  │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  ⚙️ Actions                                           │ │
│  │  [Approve & Send]  [Schedule]  [🤖 Tạo Quiz]         │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### AI Response Format

```json
{
  "summary": "## Nội dung chính...\n\n## Các điểm quan trọng...",
  "deadlines": [
    {
      "title": "Bài tập 1",
      "due_date": "2026-05-20T23:59:59Z",
      "description": "Làm bài tập về nhà chương 5"
    },
    {
      "title": "Project due",
      "due_date": "2026-05-25T23:59:59Z",
      "description": "Nộp project cuối kỳ"
    }
  ]
  // NOTE: No "chart" field in recap flow
}
```

### Quiz Generation from Recap

**Trigger:** TA clicks "Tạo Quiz từ Recap"

**Flow:**
```
1. Recap draft exists → Enable "Tạo Quiz" button
2. TA clicks → Opens modal with quiz generation options
3. Modal contains:
   ┌─────────────────────────────────────────┐
   │  🤖 Tạo Quiz từ Recap                   │
   ├─────────────────────────────────────────┤
   │                                         │
   │  Chủ đề: [Responsible AI__________]    │
   │  (Auto-filled from recap summary)      │
   │                                         │
   │  Số lượng câu: [10___]                 │
   │  (1-20 câu)                            │
   │                                         │
   │  Context: Summary từ recap đã chọn     │
   │  (Read-only, hiển thị preview)         │
   │                                         │
   │  [Cancel]        [Generate Quiz]       │
   └─────────────────────────────────────────┘
4. Calls POST /api/ta/quiz/generate with:
   {
     "space_id": "uuid",
     "recap_id": "uuid",  // Reference to summary source
     "topic": "Responsible AI",
     "k_question": 10
   }
5. Opens QuizWorkflow in EDIT mode after generation
```

---

## Part 3: Quiz Interactive - Full Editing + AI Regenerate

### Quiz Editor Features

#### Question Editor Interface

```
┌─────────────────────────────────────────────────────────────┐
│  Câu 1: [What is Responsible AI?]                          │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  A) AI that follows ethical guidelines   [✓ Correct] │ │
│  │  B) AI that is very large                 [ ]         │ │
│  │  C) AI that is used by enterprises        [ ]         │ │
│  │  D) AI with open source code              [ ]         │ │
│  │                                                       │ │
│  │  [+ Thêm option]  [Xóa option]                       │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
│  Giải thích: [Responsible AI đảm bảo...___________]        │
│                                                             │
│  Độ khó: [Easy ▼]  Chủ đề: [AI Ethics______]              │
│                                                             │
│  [⬆️ Di chuyển lên]  [⬇️ Di chuyển xuống]  [🗑️ Xóa]      │
└─────────────────────────────────────────────────────────────┘
```

#### Data Model

```typescript
interface QuizQuestion {
  id?: string;              // Auto-generated on create
  question_text: string;
  options: QuizOption[];
  explanation?: string;     // Why correct answer(s) is correct
  difficulty: 'easy' | 'medium' | 'hard';
  topic?: string;
  order: number;
}

interface QuizOption {
  id: string;               // 'a', 'b', 'c', 'd', ...
  text: string;
  is_correct: boolean;      // Can have MULTIPLE correct answers!
  weight?: number;          // Optional: partial credit (default: 1)
  order: number;
}

interface Quiz {
  id: string;
  space_id: string;
  lesson_id?: string;       // Reference to recap_id
  title: string;
  description?: string;
  questions: QuizQuestion[];
  passing_score: number;    // Percentage (default: 60)
  total_questions: number;
  status: 'draft' | 'published' | 'archived';
  metadata: {
    generation_source: 'fastapi' | 'orchestrator' | 'fallback';
    k_question: number;
  };
}
```

### AI Quiz Regeneration

#### UI for Regeneration

```
┌─────────────────────────────────────────────────────────────┐
│  🔄 Làm lại câu hỏi                                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Chọn phạm vi:                                              │
│  ○ Toàn bộ quiz                                             │
│  ○ Câu hỏi cụ thể: [5, 7, 8] (nhập số)                    │
│                                                             │
│  Chọn preset:                                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ ☐ Tăng độ khó (chuyển câu dễ → trung bình/khó)     │   │
│  │ ☐ Giảm độ khó (làm cho dễ hơn)                     │   │
│  │ ☐ Thay đổi focus topic (chủ đề khác)               │   │
│  │ ☐ Tăng số lượng option (4 → 5-6 đáp án)            │   │
│  │ ☐ Rút gọn câu hỏi (ngắn gọn hơn)                   │   │
│  │ ☐ Thêm giải thích chi tiết                         │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  Hướng dẫn tùy chỉnh:                                       │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ Thêm 2 câu về topic "AI Bias"                      │   │
│  │ Giảm độ khó câu 5-7                                │   │
│  │ Câu 3 nên có thêm ví dụ thực tế                   │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  [🚫 Hủy]              [🔄 Preview thay đổi]               │
│  (Preview hiển thị side-by-side, TA confirm mới apply)    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### API Call

```typescript
POST /api/ta/quiz/:quizId/regenerate
{
  "scope": {
    "type": "specific_questions",
    "question_ids": ["uuid-1", "uuid-3"]
    // OR "type": "all"
  },
  "preset": "increase_difficulty",
  "custom_instructions": "Thêm 2 câu về topic AI Bias",
  "context": {
    "summary": "...",      // From recap
    "current_quiz": {...}  // Current quiz state
  }
}
```

#### Response Flow

```
1. Call AI with regeneration instructions
2. AI returns preview_changes:
   {
     "added_questions": [...],
     "modified_questions": [...],
     "removed_questions": [...]
   }
3. Show side-by-side preview (before vs after)
4. TA clicks "Confirm" → Apply changes
5. Update quiz in database
6. Toast: "Quiz đã được cập nhật"
```

---

## Implementation Phases

### Phase 1: At-Risk Scoring Enhancement (Priority: High)

**Tasks:**
1. Create `at_risk_settings` table migration
2. Add `score_breakdown` and `weights_applied` to `at_risk_snapshots`
3. Implement normalization functions in `ta.service.ts`
4. Create `/api/ta/settings/at-risk-weights` endpoint
5. Update `scan-at-risk` to use 3-source scoring
6. Add settings UI in AI Settings panel
7. Update frontend `getAtRisk()` to display score breakdown

**Estimated Effort:** 4-6 hours

---

### Phase 2: Recap Workflow Simplification (Priority: Medium)

**Tasks:**
1. Update AI prompt to remove chart request
2. Update `parseAiRecapResponse()` to handle 2-zone format
3. Update RecapWorkflow.jsx to render 2 columns instead of 3
4. Remove/deprecate chart-related code
5. Update documentation

**Estimated Effort:** 2-3 hours

---

### Phase 3: Quiz Editor Enhancement (Priority: High)

**Tasks:**
1. Update `QuizQuestion` DTO to support multiple correct answers
2. Add `explanation` and `difficulty` fields to question model
3. Build QuizEditor component with drag-drop reordering
4. Implement option management (add/edit/delete, mark multiple correct)
5. Create AI regeneration endpoint
6. Build regeneration modal UI
7. Add confirmation flow for regeneration
8. Update `QuizWorkflow.jsx` with new editor

**Estimated Effort:** 8-10 hours

---

## Testing Strategy

### At-Risk Testing

**Unit Tests:**
```typescript
describe('normalizeLastSeen', () => {
  it('should return 0 for < 24h', () => {
    expect(normalizeLastSeen(12)).toBe(0);
  });
  
  it('should return 5 for exactly 48h', () => {
    expect(normalizeLastSeen(48)).toBe(5);
  });
  
  it('should return 10 for >= 72h', () => {
    expect(normalizeLastSeen(72)).toBe(10);
    expect(normalizeLastSeen(100)).toBe(10);
  });
});

describe('calculateTotalScore', () => {
  it('should apply correct weights', () => {
    const weights = { last_seen: 0.3, fastapi_signals: 0.4, quiz_avg_score: 0.3 };
    const score = calculateTotalScore(8, 6, 4, weights);
    expect(score).toBeCloseTo(5.4); // (8*0.3) + (6*0.4) + (4*0.3)
  });
});
```

**Integration Tests:**
- Scan at-risk with sample data → Verify 3-source scoring
- Change weights → Verify recalculation
- Verify threshold classification matches score

### Quiz Editor Testing

**Unit Tests:**
```typescript
describe('Quiz Question Validation', () => {
  it('should allow multiple correct answers', () => {
    const question = {
      options: [
        { id: 'a', text: 'A', is_correct: true },
        { id: 'b', text: 'B', is_correct: false },
        { id: 'c', text: 'C', is_correct: true }
      ]
    };
    expect(validateQuestion(question)).toBe(true);
  });
});
```

**E2E Tests:**
1. TA opens quiz → Edit mode → Add question
2. Mark multiple options as correct
3. Save question → Verify database
4. Regenerate quiz → Preview → Confirm
5. Verify changes applied correctly

---

## Risk Assessment

| Risk | Impact | Mitigation |
|------|--------|------------|
| **Score normalization feels unfair** | Medium | Allow TA to adjust weights, show breakdown |
| **Quiz editor complexity** | High | Start with MVP, iterate based on feedback |
| **AI regeneration quality** | Medium | Always show preview, TA must confirm |
| **Performance with large quizzes** | Medium | Virtualize question list, lazy load |
| **Backward compatibility** | Low | Handle old quiz format with single correct answer |

---

## Success Metrics

### At-Risk Monitoring
- ✅ TA can configure weights in settings
- ✅ Score breakdown displayed for each student
- ✅ Threshold classification accurate (safe/warning/critical)
- ✅ 3-source scoring correctly calculated

### Recap Workflow
- ✅ 2-zone layout renders correctly
- ✅ Chart-related code removed/deprecated
- ✅ Summary + Deadlines extracted properly

### Quiz Editor
- ✅ TA can add/edit/delete questions
- ✅ Multiple correct answers supported
- ✅ AI regeneration with presets + custom instructions
- ✅ Preview before confirming changes
- ✅ All changes saved to database

---

## Appendix: API Contract Summary

### At-Risk Endpoints
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/ta/scan-at-risk` | Trigger scan |
| GET | `/api/ta/at-risk` | Fetch at-risk list |
| POST | `/api/ta/at-risk/:id/resolve` | Resolve alert |
| POST | `/api/ta/settings/at-risk-weights` | Configure weights |

### Recap Endpoints
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/ta/summary-queue/draft` | Create recap draft |
| POST | `/api/ta/summary-queue/:id/approve` | Approve & send |
| PATCH | `/api/ta/summary-queue/:id` | Update draft |

### Quiz Endpoints
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/ta/quiz/generate` | Generate quiz from recap |
| GET | `/api/ta/quiz/:id` | Get quiz details |
| PUT | `/api/ta/quiz/:id` | Update quiz |
| POST | `/api/ta/quiz/:id/regenerate` | AI regenerate |
| POST | `/api/ta/quiz/:id/send` | Send to chat |

---

**Design Status:** Draft - Awaiting Review  
**Next Step:** User review and approval before implementation