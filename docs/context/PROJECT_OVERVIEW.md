# A20-App-092 - TA Dashboard Project Overview

**Created:** 2026-05-13  
**Purpose:** Central project reference and architecture documentation

---

## 📌 Project Summary

**A20-App-092** is a Teaching Assistant (TA) Dashboard for AI-powered classroom management. It helps TAs identify at-risk students, generate lesson recaps, send smart messages, and manage class analytics through AI automation.

---

## 🏗️ Architecture

### Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Python 3.11, FastAPI | REST API, async processing |
| **AI/ML** | LangGraph, LangChain | Agent workflows, LLM integration |
| **Vector DB** | Qdrant | Embeddings, semantic search |
| **Cache** | Redis | Session management, caching |
| **Frontend** | React 19, Vite | UI/UX, state management |
| **State** | Redux Toolkit | Global state |
| **Charts** | Recharts | Data visualization |
| **Real-time** | Socket.io | Live updates |

### Directory Structure

```
A20-App-092/
├── docs/context/           # Context and documentation
│   ├── API_REFERENCE.md    # API endpoints
│   ├── UI_IMPLEMENTATION_PLAN.md
│   ├── ISSUES.md
│   ├── RECAP_WORKFLOW_FIXES.md
│   └── PROJECT_OVERVIEW.md
├── ui-and-core/
│   ├── core/               # Backend (Python/FastAPI)
│   │   └── src/modules/ta/ # TA module
│   │       ├── ta.controller.ts
│   │       ├── ta.service.ts
│   │       └── ...
│   └── ui/                 # Frontend (React)
│       ├── src/
│       │   ├── pages/
│       │   │   └── TADashboard.jsx
│       │   ├── components/ta/
│       │   │   ├── RecapWorkflow.jsx
│       │   │   ├── RiskCard.jsx
│       │   │   └── ...
│       │   └── services/
│       │       └── ta.service.js
│       └── package.json
├── requirements.txt        # Python dependencies
└── AGENTS.md              # AI agent rules
```

---

## 🎯 Core Features

### 1. At-Risk Analysis
**Purpose:** Identify students who need intervention

**Endpoints:**
- `POST /ta/scan-at-risk` - Trigger at-risk scan
- `GET /ta/at-risk` - Fetch at-risk alerts
- `POST /ta/at-risk/:id/resolve` - Mark as resolved
- `GET /ta/at-risk/:snapshotId/context` - Get detailed context

**Workflow:**
1. TA selects space(s)
2. System analyzes student signals (engagement, performance)
3. Returns alerts categorized by severity (critical/warning)
4. TA can resolve alerts or send smart messages

### 2. Recap AI Workflow
**Purpose:** Generate lesson summaries automatically

**Current Implementation (3-column layout):**
- **Column 1 (2fr):** Summary content (markdown)
- **Column 2 (1fr):** Deadlines (extracted from AI)
- **Column 3 (1fr):** Uploaded documents info

**Features:**
- JSON structured output from AI
- Inline edit mode
- AI refinement chips (ngắn gọn, hài hước, chuyên nghiệp, etc.)
- Approve/Schedule actions
- Compact design with auto-collapsing panels

**Endpoints:**
- `POST /ta/summary-queue/draft` - Create summary draft
- `POST /ta/summary-queue/:id/approve` - Send to room
- `POST /ta/summary-queue/:id/schedule` - Schedule for later
- `PATCH /ta/summary-queue/:id` - Update draft

### 3. Agent Chat
**Purpose:** AI assistant for TA queries

**Endpoints:**
- `POST /ta/agent/chat` - Text queries
- `POST /ta/agent/chat-with-file` - File-based queries
- `GET /ta/agent/smart-message/:snapshotId` - Generate message draft

### 4. Smart Messages
**Purpose:** AI-composed messages for at-risk students

**Endpoints:**
- `POST /ta/send-smart-message` - Send AI-composed message
- `GET /ta/at-risk/:snapshotId/context` - Get context for composition

### 5. Action Logs
**Purpose:** Track TA actions for analytics

**Endpoint:**
- `GET /ta/action-logs` - Fetch action history

---

## 📊 Current Status

### ✅ Completed Features
- Space filter correctly updates charts in At-Risk tab
- Recap workflow with 3-column layout
- JSON structured output from AI with fallback parsing
- Compact header that collapses during analysis
- Inline editing and AI refinement
- Configuration panel auto-collapse during upload
- All fixes from RECAP_WORKFLOW_FIXES.md applied

### ⏳ Optional/Pending
- Chart integration in Recap workflow (Column 3 shows documents instead)
- Prompt enhancement to request chart data
- Recharts component implementation for visualization

---

## 🔧 Recent Changes (2026-05-13)

### Files Modified
| File | Change | Lines |
|------|--------|-------|
| `TADashboard.jsx` | Filter fix, prompt update, JSON parser | +173 |
| `RecapWorkflow.jsx` | 3-column redesign | +72/-xx |
| `TADashboard.css` | New styles for overlay, chips | +43 |
| `ta.service.js` | Added `summaryChart` method (unused) | +9 |
| `ta.controller.ts` | Minor formatting | ±2 |
| `ta.service.ts` | Backend improvements | +114 |

### Issues Resolved
1. ✅ Chart filter now updates correctly when space changes
2. ✅ Recap workflow has modern 3-column layout
3. ✅ JSON parsing is robust with fallback
4. ✅ UI is compact and professional
5. ✅ All action handlers verified

---

## 📚 Documentation Files

| File | Purpose | Status |
|------|---------|--------|
| `API_REFERENCE.md` | All API endpoints | ✅ Up to date |
| `UI_IMPLEMENTATION_PLAN.md` | Implementation report | ✅ Up to date |
| `ISSUES.md` | Issue tracking | ✅ Up to date |
| `RECAP_WORKFLOW_FIXES.md` | Fix documentation | ✅ Up to date |
| `QUIZ_FIX_PLAN.md` | Quiz Interactive UI fix plan | Planned |
| `PROJECT_OVERVIEW.md` | This file | ✅ Created |

---

## 🚀 Quick Start

### Backend Setup
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

pip install -r requirements.txt
python -m src.agent
```

### Frontend Setup
```bash
cd ui-and-core/ui
npm install
npm run dev
```

---

## 📝 AI Agent Rules

Refer to `AGENTS.md` for mandatory rules:
- AI prompts are **automatically logged** via hooks
- PRs must include clear descriptions
- Do not commit `.ai-log/*.jsonl` files

---

*Last updated: 2026-05-13*
