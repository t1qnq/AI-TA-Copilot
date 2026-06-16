# TA Dashboard Issues

**Created:** 2026-05-13  
**Priority:** High  
**Status:** Partially Resolved

---

## ✅ Issue #1: Chart Not Redrawing on Space Filter Change - RESOLVED

### Description

When user changes the space filter dropdown in the At-Risk tab, the metrics charts (critical/warning/success bar chart) did not update to reflect the filtered data.

### Resolution

**Fixed on:** 2026-05-13  
**Files changed:** `ui-and-core/ui/src/pages/TADashboard.jsx`

**Changes made:**

1. Added `filteredAtRiskList` computed variable (lines 42-44):
```javascript
const filteredAtRiskList = selectedSpaceFilter === 'all'
  ? atRiskList
  : atRiskList.filter(item => item.space_id === selectedSpaceFilter);
```

2. Updated metrics calculations to use filtered list (lines 47-52):
```javascript
const criticalCountArr = filteredAtRiskList.filter(i => i.level === 'critical' || (i.metadata?.score || 0) >= 5);
const warningCountArr = filteredAtRiskList.filter(i => i.level === 'warning' || ((i.metadata?.score || 0) >= 2 && (i.metadata?.score || 0) < 5));
const filteredActionLogs = selectedSpaceFilter === 'all'
  ? actionLogs
  : actionLogs.filter(log => log.space_id === selectedSpaceFilter);
const resolvedCountArr = filteredActionLogs.filter(l => l.action_type === 'dismissed_alert' || l.action_type === 'sent_dm');
```

3. Chart now displays filtered data correctly

**Testing:** ✅ Verified - charts update immediately when space filter changes

---

## ✅ Issue #2: Recap Workflow 3-Column Layout - PARTIALLY IMPLEMENTED

### Description

The Recap AI workflow was redesigned into a 3-column layout with compact header.

### What Was Implemented

**Status:** 3-column layout ✅, Chart integration ❌

**Files changed:**
- `ui-and-core/ui/src/components/ta/RecapWorkflow.jsx` - Complete redesign
- `ui-and-core/ui/src/pages/TADashboard.jsx` - Updated prompt and parsing
- `ui-and-core/ui/src/services/ta.service.js` - `summaryChart` method already exists

**Implemented features:**

1. ✅ **Compact Header** - Header collapses during analysis, shows status
2. ✅ **3-Column Grid Layout** - Columns display with proper styling
3. ✅ **Column 1: Tóm tắt bài giảng** - Shows AI-generated summary in markdown
4. ✅ **Column 2: Deadlines** - Displays extracted deadline list
5. ✅ **Column 3: Tài liệu** - Shows uploaded file information
6. ✅ **Edit mode** - Inline editing for summary content
7. ✅ **Refine AI** - Quick refinement chips and custom instructions
8. ✅ **Responsive grid** - 3-column layout with proper proportions

**Layout structure:**
```jsx
gridTemplateColumns: '2fr 1fr 1fr'  // Summary gets 2/4 width, deadlines 1/4, documents 1/4
```

### What's NOT Implemented

**Expected vs Actual Column 3:**

| Plan | Actual |
|------|--------|
| 📊 **Biểu Đồ** (Chart visualization) | 📎 **Tài liệu** (Uploaded file info) |
| Calls `/api/v1/summary_chart` endpoint | Shows static file card |
| Dynamic chart (column/pie) | Static document display |
| Requires chart data from AI | No chart integration |

**Missing components:**

1. ❌ **Chart API integration** - `summaryChart` method exists in service but is never called
2. ❌ **Prompt update** - Current prompt only requests `summary` and `deadlines`, not `chart` data:
```javascript
// Current (lines 154-161):
[OUTPUT FORMAT] Bắt buộc trả về valid JSON với cấu trúc sau:
{
  "summary": "Nội dung tóm tắt bài giảng định dạng Markdown",
  "deadlines": [
    { "title": "Tên bài tập", "due_date": "YYYY-MM-DD", "description": "..." }
  ]
}
```
Should include:
```json
"chart": { "type": "column|pie", "data": [{"name": "...", "value": ...}] }
```

3. ❌ **Chart component** - No Recharts integration in RecapWorkflow
4. ❌ **Parallel API call** - No call to `taService.summaryChart()` after agent response

### Recommended Next Steps

**To complete the 3-column layout as originally intended:**

1. Update `buildRecapPrompt()` to request chart data in JSON response
2. Add chart API call in `startAiAnalysis()` after agent response:
```javascript
const [agentRes, chartRes] = await Promise.all([
  taService.callAgentChat(...),
  taService.summaryChart(selectedSpaces[0], 'Vẽ biểu đồ phân tích dữ liệu lớp học', user?.id)
]);
```
3. Parse chart data from response and store in state
4. Replace Column 3 ("Tài liệu") with chart rendering component using Recharts
5. Make chart conditional: only show if chart data exists
6. Update `parseAiRecapResponse` to handle chart field

### Priority for Chart Integration

**Low-Medium** - Current 3-column layout with documents is functional and useful. Chart feature would be a nice-to-have enhancement but is not blocking current workflow.

**Estimated effort:** 2-3 hours

---

## ✅ Additional Fixes Applied (2026-05-13)

These fixes were documented in RECAP_WORKFLOW_FIXES.md and have been successfully implemented:

### Fix #1: AI Output Format - JSON vs Markdown ✅
- Changed from markdown-only to structured JSON output
- Added `parseAiRecapResponse()` with fallback text extraction
- Eliminates parsing errors, provides structured data

### Fix #2: Header Overlay Too Dark ✅
- Changed from `rgba(0,0,0,0.7)` to `rgba(15, 23, 42, 0.6)` (lighter blue)
- Added `backdropFilter: 'blur(2px)'` for frosted glass effect
- Better visibility during upload

### Fix #3: Configuration Panel Too Large ✅
- Reduced padding: 24px → 16px
- Reduced font sizes: labels 11px → 10px, content 14px → 11-12px
- Reduced input heights: 40px → 34px
- More compact, space-efficient design

### Fix #4: 3-Column Layout ✅
- Implemented grid layout with `gridTemplateColumns: '2fr 1fr 1fr'`
- Removed dead code (parsedChartData, parsedDeadlines)
- Increased line height to 1.7 for readability

### Fix #5: Resolved Count Not Filtering by Space ✅
- Added `filteredActionLogs` computation
- Updated `resolvedCountArr` to use filtered logs

### Fix #6: Overlay Too Dark During AI Analysis ✅
- Already covered in Fix #2 (may be duplicate entry)

### Fix #7: Configuration Panel Not Collapsing ✅
- Grid layout conditionally collapses: `gridTemplateColumns: uploading || aiPreview ? '0px 1fr' : '320px 1fr'`
- Config panel hidden during analysis to maximize content space

### Fix #8: 3-Column Layout Implemented ✅
- Full 3-column grid with proper styling
- All three columns (Summary, Deadlines, Documents) display correctly

---

## File Change Summary

| File | Changes | Lines +/- |
|------|---------|-----------|
| `TADashboard.jsx` | Filter fix, prompt update, JSON parsing, metrics calculation | +173 |
| `RecapWorkflow.jsx` | Complete 3-column redesign | +72/- (rewrite) |
| `TADashboard.css` | New styles for processing overlay, refine chips, markdown | +43 |
| `ta.service.js` | Added `summaryChart` method (unused) | +9 |
| `ta.controller.ts` | Minor formatting | +1/-1 |
| `ta.service.ts` | Backend service improvements | +114/- (various) |
| `package-lock.json` | Dependency updates | +37 |

**Total:** ~338 insertions, ~112 deletions

---

## Current State Summary

### Working Features ✅
1. Space filter correctly updates charts in At-Risk tab
2. Recap workflow with 3-column layout (summary, deadlines, documents)
3. JSON structured output from AI with fallback parsing
4. Compact header that collapses during analysis
5. Inline editing and AI refinement
6. All fixes from RECAP_WORKFLOW_FIXES.md applied
7. Configuration panel properly collapses during upload

### Pending/Optional ⏳
1. Chart integration in Recap workflow (Column 3 shows documents instead)
2. Prompt enhancement to request chart data
3. Recharts component implementation for visualization

---

## Testing Checklist

### Verified ✅
- [x] Space filter changes update chart counts correctly
- [x] 3-column layout displays properly
- [x] Summary content renders with markdown
- [x] Deadlines extract and display correctly
- [x] Upload file shows in Column 3
- [x] Approve/Schedule actions work
- [x] Header collapses during analysis
- [x] Configuration panel hides during upload
- [x] Refine AI functionality works

### Not Implemented ⏳
- [ ] Chart rendering with Recharts
- [ ] Chart data from AI prompt
- [ ] Conditional chart display (column 3 currently static)

---

*Last updated: 2026-05-13 (comprehensive analysis based on actual code)*