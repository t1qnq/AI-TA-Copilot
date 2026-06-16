# API Reference - TA Dashboard

**Created:** 2026-05-13  
**Purpose:** Central reference for all TA Dashboard API endpoints

---

## At-Risk Endpoints

### POST `/ta/scan-at-risk`

Trigger at-risk scan for a space and return analysis.

**Query Parameters:**
- `spaceId` (UUID, required) - ID of the space to scan

**Response:**
```json
{
  "success": true,
  "scan_timestamp": "2026-05-13T16:00:00Z",
  "space_id": "uuid",
  "scanned_count": 50,
  "data": [...],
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

### GET `/ta/at-risk`

Fetch cached at-risk snapshots from database.

**Query Parameters:**
- `spaceId` (UUID, required)

**Response:**
```json
{
  "success": true,
  "data": [...]
}
```

---

### POST `/ta/at-risk/:id/resolve`

Mark an at-risk alert as resolved.

**Path Parameters:**
- `id` (UUID) - Snapshot ID

**Query Parameters:**
- `spaceId` (UUID, required)

**Response:**
```json
{ "success": true }
```

---

### GET `/ta/at-risk/:snapshotId/context`

Get detailed context for AI message composition.

**Path Parameters:**
- `snapshotId` (UUID) - Snapshot ID

**Query Parameters:**
- `spaceId` (UUID, required)

**Response:**
```json
{
  "success": true,
  "data": {
    "student_info": { "id", "name", "last_seen" },
    "at_risk_data": { "space_id", "level", "score", "reason" },
    "signals": { ... }
  }
}
```

---

## Summary & Chart Endpoints

### POST `/ta/summary-queue/draft`

Create a summary draft.

**Body:**
```json
{
  "spaceId": "uuid",
  "content": "Summary content",
  "draft_type": "lesson_recap",
  "metadata": {}
}
```

---

### POST `/api/v1/summary_chart`

**External FastAPI Endpoint** - Generate chart data from chat analysis.

**Request:**
```json
{
  "conversation_id": "space-uuid",
  "query": "Vẽ biểu đồ cột thống kê nghề nghiệp thành viên",
  "sender_id": "user-uuid"
}
```

**Response:**
```json
{
  "answer": "Dưới đây là biểu đồ thống kê...",
  "processing_time": "2.3s",
  "conversation_id": "space-uuid",
  "sender_id": "user-uuid",
  "chart_type": "column",
  "chart_data": "[{\"name\":\"IT\",\"value\":15},{\"name\":\"Teaching\",\"value\":8}]"
}
```

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| `chart_type` | string | `"column"` or `"pie"` |
| `chart_data` | string | JSON array of `{name, value}` objects |

---

## Agent Endpoints

### POST `/ta/agent/chat`

Call agent for chat-based queries.

**Body:**
```json
{
  "spaceId": "uuid",
  "query": "Question text",
  "senderId": "user-uuid"
}
```

**Response:**
```json
{
  "success": true,
  "answer": "Agent response",
  "processing_time": "1.5s",
  "conversation_id": "...",
  "sender_id": "..."
}
```

---

### POST `/ta/agent/chat-with-file`

Call agent with file upload.

**Query Parameters:**
- `spaceId` (UUID)
- `query` (string)
- `senderId` (string)

**Body:**
- `file` (multipart/form-data)

---

### GET `/ta/agent/smart-message/:snapshotId`

Generate smart message draft for at-risk student.

**Path Parameters:**
- `snapshotId` (UUID)

**Query Parameters:**
- `tone` (string)
- `instruction` (string, optional)
- `pronouns` (string, optional)
- `taName` (string, optional)

---

## Summary Queue Endpoints

### GET `/ta/summary-queue`

Get pending/scheduled summary drafts.

**Query Parameters:**
- `spaceId` (UUID, required)

---

### POST `/ta/summary-queue/:id/approve`

Approve and send summary to room.

**Path Parameters:**
- `id` (UUID) - Draft ID

**Query Parameters:**
- `spaceId` (UUID, required)

---

### POST `/ta/summary-queue/:id/schedule`

Schedule summary for later delivery.

**Path Parameters:**
- `id` (UUID) - Draft ID

**Query Parameters:**
- `spaceId` (UUID, required)

**Body:**
```json
{ "scheduled_at": "2026-05-13T18:00:00Z" }
```

---

### POST `/ta/summary-queue/:id/cancel-schedule`

Cancel scheduled delivery.

**Path Parameters:**
- `id` (UUID) - Draft ID

**Query Parameters:**
- `spaceId` (UUID, required)

---

### PATCH `/ta/summary-queue/:id`

Update summary draft content.

**Path Parameters:**
- `id` (UUID) - Draft ID

**Query Parameters:**
- `spaceId` (UUID, required)

**Body:**
```json
{ "content": "Updated content" }
```

---

## Action Logs

### GET `/ta/action-logs`

Get TA action history.

**Query Parameters:**
- `spaceId` (UUID, required)

---

## Smart Messages

### POST `/ta/send-smart-message`

Send AI-composed message to at-risk student.

**Query Parameters:**
- `spaceId` (UUID, required)

**Body:**
```json
{
  "studentId": "uuid",
  "content": "Message text",
  "snapshotId": "uuid (optional)"
}
```

---

## File Upload

### POST `/ta/upload-slide`

Upload lecture slide/PDF.

**Query Parameters:**
- `spaceId` (UUID, required)

**Body:**
- `file` (multipart/form-data)

**Response:**
```json
{
  "success": true,
  "filename": "slide.pdf",
  "uploaded_at": "2026-05-13T16:00:00Z"
}
```

---

## ta.service.js Methods

```javascript
// At-Risk
scanAtRisk(spaceId)
getAtRiskList(spaceId)
resolveAlert(snapshotId, spaceId)
getAtRiskContext(snapshotId, spaceId)

// Summary Queue
getSummaryQueue(spaceId)
approveSummary(draftId, spaceId)
scheduleSummary(draftId, spaceId, scheduledAt)
cancelSchedule(draftId, spaceId)
updateSummaryDraft(draftId, spaceId, updates)
createSummaryDraft(dto)

// Agent
callAgentChat(spaceId, query, senderId)
callAgentWithFile(spaceId, query, senderId, file)
generateSmartMessage(snapshotId, tone, config)

// Smart Messages
sendSmartMessage(spaceId, dto)

// File Upload
uploadSlide(spaceId, file)

// Action Logs
getActionLogs(spaceId)

// Test
generateStressData(spaceId)
```

---

*Last updated: 2026-05-13*