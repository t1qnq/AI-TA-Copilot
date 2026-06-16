# At-Risk Score Implementation Context

**Created:** 2026-05-13  
**Status:** MVP Phase - Absence Only  
**Next Phase:** Agent Integration for Signal Detection

---

## 📊 Overview

The At-Risk system tracks students who may need intervention based on their activity patterns and engagement signals.

---

## 🎯 Current Implementation (MVP)

### Scoring Formula

```
Total Score = absence_points + stuck_points + unanswered_q_points + frustration_points
```

### Current Active Signals

| Signal Type | Points | Condition | Status |
|-------------|--------|-----------|--------|
| **Absence (72h+)** | +5 | `hours_offline >= 72` | ✅ Active |
| **Absence (48-72h)** | +3 | `48 <= hours_offline < 72` | ✅ Active |

### Pending Signals (Requires Agent)

| Signal Type | Points | Condition | Status |
|-------------|--------|-----------|--------|
| **Stuck Phrases** | +2-4 | LLM detects confusion/despair | ⏳ Pending |
| **Unanswered Questions** | +1-4 | Question > wait threshold | ⏳ Pending |
| **Frustration** | +2-3 | LLM detects frustration | ⏳ Pending |

---

## 📁 File Locations

### Backend (NestJS)
- `ui-and-core/core/src/modules/ta/ta.service.ts` - `scanAtRiskStudents()`
- `ui-and-core/core/src/modules/ta/ta.controller.ts` - `/ta/scan-at-risk` endpoint

### Frontend (React)
- `ui-and-core/ui/src/pages/TADashboard.jsx` - Main dashboard
- `ui-and-core/ui/src/components/ta/RiskCard.jsx` - Student card display
- `ui-and-core/ui/src/components/ta/SignalChip.jsx` - Signal badges
- `ui-and-core/ui/src/services/ta.service.js` - API client

### Database
- `ui-and-core/core/migrations/017_ta_dashboard_tables.sql` - Schema
- `ui-and-core/core/migrations/019_expand_ta_signals.sql` - Extended fields
- Table: `at_risk_snapshots`

### Documentation
- `docs/AT_RISK_SCAN_API.md` - API Contract
- `docs/AT_RISK_SCORING_SPEC_FINAL.md` - Scoring specification
- `docs/TA_DASHBOARD_PLAN.md` - Project plan

---

## 🔧 scanAtRiskStudents() Implementation

### Current Logic

```typescript
async scanAtRiskStudents(spaceId: string) {
  // 1. Get all space members
  const members = await getSpaceMembers(spaceId);

  // 2. For each member, calculate absence points
  for (const member of members) {
    const hours = hoursSinceLastSeen(member.last_seen);
    
    let score = 0;
    if (hours >= 72) score += 5;
    else if (hours >= 48) score += 3;

    // 3. Create signals object (mock empty for pending signals)
    const signals = {
      absence_points: score,
      stuck_points: 0,
      unanswered_q_points: 0,
      frustration_points: 0,
      stuck_phrases: [],
      unanswered_questions: [],
      frustration_phrases: []
    };

    // 4. Only create snapshot if score >= 2
    if (score >= 2) {
      const level = score >= 5 ? 'critical' : 'warning';
      const reason = score >= 5 ? 'Vắng mặt > 72h' : 'Vắng mặt > 48h';

      await upsertSnapshot({
        space_id,
        user_id: member.id,
        level,
        reason,
        hours_since_active: Math.round(hours),
        metadata: { score, signals }
      });
    }
  }
}
```

### Response Contract

```json
{
  "success": true,
  "scan_timestamp": "2026-05-13T16:00:00Z",
  "space_id": "uuid",
  "scanned_count": 50,
  "data": [
    {
      "id": "snapshot-uuid",
      "user_id": "student-uuid",
      "level": "critical",
      "reason": "Vắng mặt > 72h",
      "hours_since_active": 74,
      "is_resolved": false,
      "metadata": {
        "score": 5,
        "signals": {
          "absence_points": 5,
          "stuck_points": 0,
          "unanswered_q_points": 0,
          "frustration_points": 0,
          "stuck_phrases": [],
          "unanswered_questions": [],
          "frustration_phrases": []
        }
      }
    }
  ],
  "summary": {
    "total_students": 50,
    "at_risk_count": 8,
    "critical_count": 3,
    "high_count": 0,
    "warning_count": 5
  }
}
```

---

## 🎨 Risk Level Mapping

| Score Range | Level | Color | Display |
|-------------|-------|-------|---------|
| >= 7 | critical | 🔴 Red | Show prominently |
| >= 5 + 2+ signals | critical | 🔴 Red | Show prominently |
| >= 5 + 1 signal | high | 🟠 Orange | Show |
| 2 - 4 | warning | 🟡 Yellow | Show |
| < 2 | normal | 🟢 Green | Hide |

---

## 🔄 Integration Points

### When Agent is Ready

```typescript
// Add after absence calculation:
const agentAnalysis = await axios.post(AGENT_API + '/analyze-messages-for-risk', {
  space_id: spaceId,
  messages: recentMessages
});

// Update signals with agent data:
signals.stuck_points = agentAnalysis.stuck_total;
signals.stuck_phrases = agentAnalysis.stuck_phrases;

signals.unanswered_q_points = agentAnalysis.unanswered_total;
signals.unanswered_questions = agentAnalysis.unanswered_questions;

signals.frustration_points = agentAnalysis.frustration_total;
signals.frustration_phrases = agentAnalysis.frustration_phrases;

// Recalculate total score
const totalScore = signals.absence_points + 
                   signals.stuck_points + 
                   signals.unanswered_q_points + 
                   signals.frustration_points;
```

---

## 📝 Notes

1. **Graceful Degradation**: System works with only absence data; other signals are optional
2. **Type Safety**: All `any` types have been replaced with proper types
3. **Empty Arrays**: Mock empty arrays allow frontend to render consistently
4. **No TODOs**: No placeholder comments in production code
5. **Backward Compatible**: Existing snapshots remain valid

---

*Last updated: 2026-05-13*