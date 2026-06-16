# At-Risk Scan API Contract

**Version:** 1.0.0  
**Last Updated:** 2026-05-13  
**Status:** Production Ready

---

## 📡 Endpoint Overview

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `POST` | `/ta/scan-at-risk` | JWT | Trigger at-risk scan and return full analysis |
| `GET` | `/ta/at-risk` | JWT | Fetch cached at-risk snapshots from database |
| `POST` | `/ta/at-risk/:id/resolve` | JWT | Mark snapshot as resolved |
| `GET` | `/ta/at-risk/:snapshotId/context` | JWT | Get detailed context for AI message composition |

---

## 1. POST /ta/scan-at-risk

### Request

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `spaceId` | UUID | ✅ Yes | ID of the space/class to scan |

**Headers:**
```
Authorization: Bearer <jwt_token>
Content-Type: application/json
```

### Response - Success (200 OK)

```json
{
  "success": true,
  "scan_timestamp": "2026-05-13T16:00:00Z",
  "space_id": "550e8400-e29b-41d4-a716-446655440000",
  "scanned_count": 50,
  "data": [
    {
      "id": "snapshot-uuid-here",
      "space_id": "space-uuid-here",
      "user_id": "student-uuid-here",
      "level": "critical",
      "reason": "Vắng mặt > 72h, Stuck: 'không hiểu bài 3'",
      "hours_since_active": 74,
      "is_resolved": false,
      "resolved_by": null,
      "resolved_at": null,
      "created_at": "2026-05-13T16:00:00Z",
      "updated_at": "2026-05-13T16:00:00Z",
      "profiles": {
        "id": "student-uuid-here",
        "display_name": "Nguyễn Văn A",
        "avatar_url": "https://supabase-storage/.../avatar.jpg",
        "last_seen": "2026-05-10T10:00:00Z"
      },
      "metadata": {
        "score": 11,
        "signals": {
          "absence_points": 5,
          "stuck_points": 4,
          "unanswered_q_points": 2,
          "frustration_points": 0,
          "stuck_phrases": [
            {
              "text": "Em không hiểu bài tập 3",
              "points": 4,
              "room_id": "room-uuid-123"
            }
          ],
          "unanswered_questions": [
            {
              "text": "Bài 5 phần B làm thế nào ạ?",
              "points": 2,
              "room_id": "room-uuid-123"
            }
          ],
          "frustration_phrases": []
        }
      }
    }
  ],
  "summary": {
    "total_students": 50,
    "at_risk_count": 8,
    "critical_count": 3,
    "high_count": 2,
    "warning_count": 3
  }
}
```

### Response Fields - Top Level

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `success` | boolean | ✅ Yes | Always `true` on success |
| `scan_timestamp` | string (ISO) | ✅ Yes | Timestamp when scan was executed |
| `space_id` | string (UUID) | ✅ Yes | ID of the scanned space |
| `scanned_count` | number | ✅ Yes | Number of students scanned |
| `data` | array | ✅ Yes | Array of at-risk student snapshots |
| `summary` | object | ✅ Yes | Aggregated statistics |

### Response Fields - Student Object (data[])

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string (UUID) | ✅ Yes | Snapshot ID (used for resolve actions) |
| `space_id` | string (UUID) | ✅ Yes | Parent space ID |
| `user_id` | string (UUID) | ✅ Yes | Student's profile ID |
| `level` | string | ✅ Yes | Risk level: `critical` \| `high` \| `warning` |
| `reason` | string | ✅ Yes | Human-readable summary of risk factors |
| `hours_since_active` | number | ✅ Yes | Hours since last activity (from `last_seen`) |
| `is_resolved` | boolean | ✅ Yes | Whether this alert has been handled |
| `resolved_by` | string (UUID)\|null | ❌ No | TA user ID who resolved |
| `resolved_at` | string (ISO)\|null | ❌ No | Timestamp of resolution |
| `created_at` | string (ISO) | ✅ Yes | Snapshot creation timestamp |
| `updated_at` | string (ISO) | ✅ Yes | Last update timestamp |
| `profiles` | object | ✅ Yes | Student profile data |
| `metadata` | object | ✅ Yes | Detailed signal breakdown |

### Response Fields - profiles

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string (UUID) | ✅ Yes | Student ID |
| `display_name` | string | ✅ Yes | Full name to display |
| `avatar_url` | string\|null | ❌ No | Profile picture URL |
| `last_seen` | string (ISO)\|null | ❌ No | Last activity timestamp |

### Response Fields - metadata

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `score` | number | ✅ Yes | Total at-risk score |
| `signals` | object | ✅ Yes | Detailed signal breakdown |

### Response Fields - signals

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `absence_points` | number | ✅ Yes | Points from inactivity (0-5) |
| `stuck_points` | number | ✅ Yes | Points from stuck phrases (0-4 per phrase) |
| `unanswered_q_points` | number | ✅ Yes | Points from unanswered questions |
| `frustration_points` | number | ✅ Yes | Points from frustration signals |
| `stuck_phrases[]` | array | ✅ Yes | List of detected stuck phrases |
| `unanswered_questions[]` | array | ✅ Yes | List of unanswered questions |
| `frustration_phrases[]` | array | ✅ Yes | List of frustration signals |

### Response Fields - stuck_phrases[]

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `text` | string | ✅ Yes | The actual phrase from chat |
| `points` | number | ✅ Yes | Points contributed (typically 2-4) |
| `room_id` | string (UUID) | ✅ Yes | Source room ID (UI queries for room name) |

### Response Fields - unanswered_questions[]

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `text` | string | ✅ Yes | The actual question text |
| `points` | number | ✅ Yes | Points contributed based on wait time |
| `room_id` | string (UUID) | ✅ Yes | Source room ID |

### Response Fields - summary

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `total_students` | number | ✅ Yes | Total students in space |
| `at_risk_count` | number | ✅ Yes | Students with score >= 2 |
| `critical_count` | number | ✅ Yes | Students with level = critical |
| `high_count` | number | ✅ Yes | Students with level = high |
| `warning_count` | number | ✅ Yes | Students with level = warning |

---

## 2. GET /ta/at-risk

### Request

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `spaceId` | UUID | ✅ Yes | Filter by space |

### Response - Success (200 OK)

```json
{
  "success": true,
  "data": [
    {
      "id": "snapshot-uuid",
      "space_id": "space-uuid",
      "user_id": "student-uuid",
      "level": "critical",
      "reason": "...",
      "hours_since_active": 74,
      "is_resolved": false,
      "created_at": "2026-05-13T16:00:00Z",
      "profiles": {
        "id": "student-uuid",
        "display_name": "Nguyễn Văn A",
        "avatar_url": "https://..."
      },
      "metadata": {
        "score": 11,
        "signals": { ... }
      }
    }
  ]
}
```

---

## 3. POST /ta/at-risk/:id/resolve

### Request

**URL Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | UUID | ✅ Yes | Snapshot ID to resolve |

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `spaceId` | UUID | ✅ Yes | Space ID for permission check |

### Response - Success (200 OK)

```json
{
  "success": true
}
```

---

## 4. GET /ta/at-risk/:snapshotId/context

### Request

**URL Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `snapshotId` | UUID | ✅ Yes | Snapshot ID |

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `spaceId` | UUID | ✅ Yes | Space ID for permission check |

### Response - Success (200 OK)

```json
{
  "success": true,
  "data": {
    "student_info": {
      "id": "student-uuid",
      "name": "Nguyễn Văn A",
      "last_seen": "2026-05-10T10:00:00Z"
    },
    "at_risk_data": {
      "space_id": "space-uuid",
      "level": "critical",
      "score": 11,
      "reason": "Vắng mặt > 72h, Stuck: 'không hiểu bài 3'"
    },
    "signals": {
      "absence_points": 5,
      "stuck_phrases": [
        {
          "text": "Em không hiểu bài tập 3",
          "points": 4,
          "room_id": "room-uuid"
        }
      ],
      "unanswered_questions": [
        {
          "text": "Bài 5 làm sao ạ?",
          "points": 2,
          "room_id": "room-uuid"
        }
      ]
    }
  }
}
```

---

## 🎨 Risk Level Calculation

### Score to Level Mapping

| Total Score | Level | Color |
|-------------|-------|-------|
| >= 7 | `critical` | 🔴 Red |
| >= 5 + 2+ signals | `critical` | 🔴 Red |
| >= 5 + 1 signal | `high` | 🟠 Orange |
| 2 - 4 | `warning` | 🟡 Yellow |
| < 2 | `normal` | 🟢 Green (hidden) |

### Point Breakdown by Signal Type

| Signal Type | Condition | Points |
|-------------|-----------|--------|
| **Absence** | hours_offline >= 72h | +5 |
| **Absence** | 48h <= hours_offline < 72h | +3 |
| **Stuck Phrase** | Despair/confusion detected | +2 to +4 |
| **Unanswered Q** | Wait 15-30 min | +1 |
| **Unanswered Q** | Wait 30-60 min | +2 |
| **Unanswered Q** | Wait 1-2 hours | +3 |
| **Unanswered Q** | Wait > 2 hours | +4 |
| **Frustration** | Frustration keywords | +2 to +3 |

---

## 🔄 UI Integration Notes

### Room Name Resolution

The API returns `room_id` for each signal. UI must resolve room names:

1. **Preferred:** Cache room list when loading space
   ```javascript
   const { data: rooms } = useQuery(['rooms', spaceId], () => 
     spacesApi.getRooms(spaceId)
   );
   const roomName = rooms.find(r => r.id === signal.room_id)?.name;
   ```

2. **Fallback:** Query individual room if not cached
   ```javascript
   const { data: room } = useQuery(['room', spaceId, roomId], () => 
     spacesApi.getRoom(spaceId, roomId)
   );
   ```

### Scan Triggers

| Event | Action |
|-------|--------|
| Dashboard load (first time) | `POST /ta/scan-at-risk` |
| Manual refresh button | `POST /ta/scan-at-risk` |
| Auto-refresh (60s interval) | `GET /ta/at-risk` (cached) |

### Action Flow

```
1. User views at-risk list
   └─> GET /ta/at-risk (or use data from scan)

2. User clicks "Soạn tin"
   └─> GET /ta/at-risk/:snapshotId/context
   └─> Open AI compose modal with context

3. User sends message
   └─> POST /ta/send-smart-message
   └─> Automatically resolve alert

4. User clicks "Đã xử lý"
   └─> POST /ta/at-risk/:id/resolve
   └─> Remove from list
```

---

## 📝 Implementation Checklist

### Backend (NestJS - ta.service.ts)

- [ ] Update `scanAtRiskStudents()` to:
  - [ ] Call FastAPI agent for message analysis
  - [ ] Build full signals object in metadata
  - [ ] Return response matching this contract

- [ ] Update `getAtRiskList()` to:
  - [ ] Include full metadata.signals in response
  - [ ] Join with profiles for display data

- [ ] Update `getAtRiskContext()` to:
  - [ ] Return detailed signals for AI compose

### Frontend (React - TADashboard.jsx)

- [ ] Update scan handler to parse new response structure
- [ ] Extract signals from `metadata.signals`
- [ ] Pass full student object to RiskCard
- [ ] Render signal chips from `stuck_phrases` and `unanswered_questions`

### Database (Supabase)

- [ ] Confirm `metadata JSONB` column exists in `at_risk_snapshots`
- [ ] Confirm `profiles` relation available via Supabase join

---

## 🔗 Related Documentation

- [TA Dashboard Plan](./TA_DASHBOARD_PLAN.md)
- [At-Risk Scoring Spec](./AT_RISK_SCORING_SPEC_FINAL.md)
- [AI TA Team Full Documentation](./AI_TA_Team_Full_Documentation.md)

---

*Document generated: 2026-05-13*