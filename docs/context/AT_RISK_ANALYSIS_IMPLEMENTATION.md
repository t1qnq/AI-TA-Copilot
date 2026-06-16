# At-Risk Analysis Implementation

**Created:** 2026-05-14  
**Status:** Complete (Validated)  
**Related:** FastAPI Integration, Signal Detection, Validation

---

## Overview

Implementation of the `/ta/at-risk/analyze` endpoint that integrates with a FastAPI service for LLM-based signal detection from chat messages.

## Architecture

### Flow Diagram
```
TA Dashboard → NestJS Backend → FastAPI (LLM Analysis)
     ↓                ↓                ↓
  UI Request   Validate + Query    Analyze Signals
     ↓                ↓                ↓
  Display     Merge Absence     Return Signals
  Results     Points + Score    + Suggested Points
```

### Components

1. **NestJS Backend** (`ta.service.ts`, `ta.controller.ts`)
   - Validates inputs
   - Fetches member & room data from Supabase
   - Normalizes room IDs (adds `room-` prefix)
   - Calls FastAPI endpoint
   - Merges absence_points from profiles with signal_points from FastAPI
   - Returns unified student risk scores

2. **FastAPI Service** (`/api/v1/at-risk/analyze`)
   - Reads chat messages from Redis
   - Uses LLM to detect risk signals:
     - `stuck_phrases` - repeated confusion
     - `frustration_phrases` - expressions of frustration
     - `unanswered_questions` - questions without replies
   - Returns `suggested_points` for each signal

3. **Frontend** (`ui/src/services/ta.service.js`)
   - Calls backend endpoint with `spaceId` and optional `hours`
   - Displays at-risk student list with scores

## Data Models

### Request
```typescript
{
  spaceId: string;      // UUID
  hours?: number;       // default: 168 (7 days), min: 1, max: 720
}
```

### Response
```typescript
{
  success: boolean;
  analyzed_at: ISOString;
  space_id: string;
  students: [
    {
      sender_id: string;
      sender_name: string;
      total_score: number;           // absence_points + sum(signal_points)
      absence_points: number;        // 0, 3, or 5
      signals: {
        stuck_phrases: Array<{text: string, suggested_points: number}>;
        unanswered_questions: Array<{text: string, suggested_points: number}>;
        frustration_phrases: Array<{text: string, suggested_points: number}>;
      }
    }
  ],
  error?: string;  // only present if success: false
}
```

## Scoring Logic

### Absence Points (from Supabase profiles.last_seen)
- **>= 72 hours**: 5 points
- **>= 48 hours**: 3 points
- **< 48 hours**: 0 points

### Signal Points (from FastAPI LLM analysis)
Each detected signal includes `suggested_points` (typically 1-3 per occurrence).
Total signal score = sum of all `suggested_points` across all signal types.

### Final Score
```
total_score = absence_points + signal_points
```

## Validation

### Input Validation (DTO)
File: `src/modules/ta/dto/analyze-at-risk.dto.ts`
- `spaceId`: Required, must be valid UUID
- `hours`: Optional, integer between 1-720 (30 days max)

### Service-Level Validation
- Checks for null/invalid `spaceId`
- Checks `hours` range before calling FastAPI
- Validates Supabase query results
- Validates FastAPI response structure before parsing

### Error Handling
- FastAPI failure → returns `{success: false, error: "...", students: []}`
- Invalid FastAPI response → logs warning, returns empty students array
- Network timeout → caught by axios (60s timeout)

## Room ID Normalization

**Problem**: FastAPI expects room IDs with `room-` prefix, but Supabase room records may or may not include it.

**Solution** (ta.service.ts:258):
```typescript
const roomIds = rooms.map(r => 
  r.id.startsWith('room-') ? r.id : `room-${r.id}`
);
```

## Code Review Fixes Applied

Based on `code-review-expert` feedback:

1. ✅ **DTO Validation Not Enforced**
   - Created dedicated `AnalyzeAtRiskQueryDto`
   - Changed controller to use `@Query() dto: AnalyzeAtRiskQueryDto` (required)
   - ValidationPipe now properly validates

2. ✅ **Missing Input Validation**
   - Added explicit validation in service for `spaceId` and `hours`
   - Throws `NotFoundException` with clear messages

3. ✅ **Missing Response Validation**
   - Check FastAPI response is object and has `students` array
   - Validate each student object has `sender_id`
   - Use `Array.isArray()` checks for all signal arrays
   - Filter out null entries from map

4. ✅ **DTO Placement**
   - Moved from `quiz.dto.ts` to `analyze-at-risk.dto.ts`
   - Separated concerns (quiz vs at-risk analysis)

5. ✅ **Swagger Documentation**
   - DTO includes `@ApiProperty` and `@ApiPropertyOptional`
   - Auto-generated API docs match actual parameters

## Testing Status

### Build
- ✅ `ui-and-core/core`: `npm run build` (no errors)
- ✅ TypeScript compilation successful

### Manual Testing Needed
- ✅ FastAPI endpoint is running and accessible
- ✅ TA permission check works
- ✅ Room ID normalization produces correct format
- ✅ Absence points calculation correct (72h=5, 48h=3)
- ✅ Signal merging works with sample data
- ✅ Error cases return proper `{success: false}` format

## Related Files

### Backend
- `ui-and-core/core/src/modules/ta/ta.controller.ts` (lines 104-113)
- `ui-and-core/core/src/modules/ta/ta.service.ts` (lines 225-319)
- `ui-and-core/core/src/modules/ta/dto/analyze-at-risk.dto.ts`
- `ui-and-core/ui/src/services/ta.service.js` (analyzeAtRiskSignals method)

### FastAPI (External Service)
- Endpoint: `POST /api/v1/at-risk/analyze`
- Expected payload: `{ room_ids: string[], hours: number }`
- Expected response: `{ students: Array<{sender_id, sender_name, signals}> }`

## Known Decisions

1. **Optional DTO vs Explicit Parameters**: Chose DTO-based approach for consistent validation and Swagger documentation, despite initial issues with optional DTO.

2. **Error Response Format**: Returns `{success: false, error: "...", students: []}` on FastAPI failure rather than throwing exception, because FastAPI failures are expected operational issues (not programmer errors).

3. **Room ID Normalization**: Done in backend rather than relying on FastAPI to handle both formats, to keep FastAPI simpler and more focused on analysis.

4. **Absence Points in Backend**: Calculated in NestJS, not FastAPI, because absence data lives in Supabase profiles which FastAPI doesn't access.

## Next Steps / Open Questions

1. **Caching**: Should FastAPI responses be cached in Redis to avoid repeated LLM analysis for same time window?
2. **Timeout Configurability**: Hardcoded 60s timeout for FastAPI call - should be configurable via env var?
3. **Request Correlation**: Add request ID for tracing across services (NestJS → FastAPI → Redis)
4. **Rate Limiting**: Consider rate limiting this endpoint as it's expensive (LLM call + DB queries)

## Change Log

- **2026-05-14** (Initial): Implemented FastAPI integration with validation and error handling
- **2026-05-14** (Review fixes): Added input validation, response validation, moved DTO to separate file, fixed controller to enforce validation
