# 🧠 Brainstorm: Các Vấn Đề Cần Giải Quyết Để Hoàn Thiện AI TA Copilot

**Dự án:** A20-App-092 — Nền tảng Trợ giảng AI Đa nhiệm  
**Ngày:** 02/05/2026  
**Phương pháp:** Đối chiếu Docs (Vision) ↔ Source Code (Reality) → Tìm GAP

---

## Tổng Quan Nhanh Về Hiện Trạng

| Thành phần | Trạng thái | Ghi chú |
|:--|:--|:--|
| **Docs / Vision** | ✅ Rất mạnh | PRD, Product Report, Value Report, Strategy — tất cả đều chi tiết và chuyên nghiệp |
| **AI Agent (Python)** | ✅ Hoạt động | LangGraph pipeline: Router → Orchestrator → Tools → FinalResponse. 10 tools đã implement |
| **Backend/Core (NestJS)** | ✅ Có sẵn | Chat gateway (WebSocket), Auth, Rooms, Spaces, DMs, Members, Messages, Files, Notifications, Search |
| **Frontend/UI (React + Vite)** | ⚠️ Cơ bản | Chat UI, Sidebar, RoomList, MemberList, LoginPage. **Chưa có At-Risk Dashboard, TA Dashboard** |
| **Kết nối AI ↔ Core** | 🔴 Chưa tích hợp | AI Agent (FastAPI/Gradio) và Core (NestJS) chạy hoàn toàn tách biệt |

---

## I. VẤN ĐỀ KIẾN TRÚC — "Hai hệ thống chưa nói chuyện với nhau"

### 1.1 🔴 AI Agent và Chat Platform đang là 2 ứng dụng rời rạc

**Hiện trạng:**
- `ui-and-core/core/` = NestJS backend (chat, auth, rooms, WebSocket gateway — 49KB chat.gateway.ts)
- `src/` = Python AI Agent (FastAPI + LangGraph + Gradio)
- Hai hệ thống đều đọc Redis nhưng **không có cầu nối chính thức**

**Vấn đề:**
- Không có API gateway hoặc internal service call giữa NestJS ↔ Python
- Khi user gửi tin nhắn qua WebSocket (NestJS) → AI Agent (Python) không biết
- Ambient trigger (user join lại sau >4h) không có cơ chế nào kích hoạt

**Cần làm:**
- [ ] Thiết kế Inter-Service Communication: NestJS gọi Python API khi cần AI xử lý
- [ ] Hoặc dùng Redis Pub/Sub / Message Queue (BullMQ) để NestJS publish event → Python subscribe
- [ ] Viết tài liệu `docs/INTEGRATION_ARCHITECTURE.md`

---

### 1.2 🔴 Thiếu Event Bus cho Behavior Tracking

**Docs yêu cầu (Product_Report.md, mục 4 - Lớp 2):**
> Behavior Tracker theo dõi: `session_start/end`, `last_seen_at`, `return_after_gap`, `summary_scrolled`, `assignment_submitted`, `deadline_missed`, `weekly_engagement_score`

**Hiện trạng code:**
- `chat.gateway.ts` xử lý connection/disconnection WebSocket nhưng **KHÔNG emit behavior event** nào ra ngoài
- Không có endpoint hay mechanism để Frontend bắn tracking signal (`summary_scrolled`, `assignment_submitted`)
- Python Agent không có listener nào để nhận behavior signal

**Cần làm:**
- [ ] Thêm behavior tracking vào `chat.gateway.ts`: emit event khi user connect/disconnect, đọc tin, v.v.
- [ ] Tạo Redis key pattern cho behavior data: `behavior:{userId}:last_seen`, `behavior:{userId}:sessions`
- [ ] Tạo API endpoint (hoặc WebSocket event) cho Frontend bắn signal: `POST /api/v1/tracking/event`
- [ ] Thiết kế debounce/throttle cho scroll tracking (tránh spam)

---

## II. VẤN ĐỀ TÍNH NĂNG — "Tính năng MVP chưa đủ"

### 2.1 🔴 Chưa có At-Risk Detection System

**Docs yêu cầu (AI_TA_Team_Full_Documentation.md, mục 3.4):**
> - 🔴 Critical: Inactive >72h VÀ miss >1 deadline
> - 🟡 Warning: Inactive >48h, chưa đọc summary >24h, engagement giảm >50%
> - Quét mỗi 30 phút

**Hiện trạng code:**
- **Hoàn toàn chưa có.** Không tìm thấy bất kỳ file nào liên quan đến at-risk detection.
- Không có cronjob, celery worker, hay background task nào.

**Cần làm:**
- [ ] Tạo `src/tools/at_risk_detector.py` — Logic rule-based để tính risk score
- [ ] Tạo background scheduler (APScheduler hoặc Celery Beat) chạy mỗi 30 phút
- [ ] Thiết kế Redis data structure cho risk score: `atrisk:{workspace_id}:{user_id}`
- [ ] Tạo API endpoint: `GET /api/v1/dashboard/at-risk?workspace_id=xxx`

---

### 2.2 🔴 Chưa có Ambient Summarizer (Auto-trigger)

**Docs yêu cầu:**
> - Join-alert: User join lại sau >4h → auto hiện summary
> - End-of-day: 21:00 → AI tạo draft, TA approve → auto pin
> - Morning digest: 7:30 → push deadline, bài tập, lịch học

**Hiện trạng code:**
- Tool `summarize_chat` đã có và hoạt động — nhưng chỉ khi user **chủ động gọi** (on-demand)
- **Không có scheduler/cron** nào tự động chạy tóm tắt theo giờ
- Không có logic "detect user return after gap" để auto trigger

**Cần làm:**
- [ ] Tạo `src/scheduler/ambient_summarizer.py` — Chạy cron 06:00, 07:30, 21:00
- [ ] Logic phát hiện "user return after gap" — Hook vào WebSocket connection event
- [ ] Cơ chế TA approve/pin summary — UI + API
- [ ] Push notification mechanism (WebSocket event hoặc Server-Sent Events)

---

### 2.3 🟡 Chưa có TA Dashboard UI

**Docs yêu cầu (Product_Report.md, mục 2.2):**
> TA có dashboard: danh sách at-risk, approve summary, student profile, class analytics, quick follow-up

**Hiện trạng code:**
- Frontend (`ui-and-core/ui/`) chỉ có: ChatArea, Sidebar, RoomList, MemberList, LoginPage
- **Không có component hay page nào cho Dashboard**

**Cần làm:**
- [ ] Tạo `pages/TADashboard.jsx` — Trang chính cho TA
- [ ] Component `AtRiskList.jsx` — Danh sách học viên cần follow-up
- [ ] Component `SummaryApproval.jsx` — Duyệt/sửa summary AI
- [ ] Component `ClassAnalytics.jsx` — Biểu đồ engagement, submission rate
- [ ] Component `StudentProfile.jsx` — Hồ sơ hành vi từng học viên
- [ ] Routing: Thêm route `/dashboard` cho TA role

---

### 2.4 🟡 Chưa có phân quyền Role (Student vs TA vs Ops Manager)

**Docs yêu cầu:**
> - Học viên: Chat, xem summary, xem deadline
> - TA: Tất cả của học viên + dashboard, approve summary, broadcast
> - Ops Manager: Analytics tổng quan

**Hiện trạng code:**
- Backend có module `auth/` nhưng chưa rõ có role-based access control chưa
- Frontend không có logic phân quyền hiển thị (tất cả user thấy cùng giao diện)

**Cần làm:**
- [ ] Kiểm tra và bổ sung RBAC trong `core/src/modules/auth/`
- [ ] Frontend: Conditional rendering dựa trên user role
- [ ] API middleware: Guard check role trước khi trả data dashboard

---

### 2.5 🟡 Tool `read_link` đã implement nhưng `search_web` chưa có

**TOOLS_DIRECTORY.md** liệt kê tool `search_web` (tìm kiếm Google), nhưng trong code:
- `chat_tools.py` chỉ cho phép: `summarize_chat`, `get_schedule`, `add_event`, `update_event`, `delete_event`, `add_reminder`, `get_reminders`, `save_memory`, `get_memories`, `read_link`
- **`search_web` không có trong `_ALLOWED` set** và không tìm thấy implementation

**Cần làm:**
- [ ] Implement `src/tools/search.py` — Dùng Brave Search API hoặc Google Custom Search
- [ ] Hoặc xóa `search_web` khỏi TOOLS_DIRECTORY.md nếu không cần cho MVP

---

### 2.6 🟡 Thiếu các tool quản lý phòng/space

**TOOLS_DIRECTORY.md, Module 5** liệt kê: `create_space`, `create_room`, `get_active_members`

**Hiện trạng:** Không có implementation nào cho 3 tool này trong `src/tools/`.

**Cần làm:**
- [ ] Nếu cần: Implement các tool này để AI có thể tạo phòng, xem member
- [ ] Nếu không cần cho MVP: Cập nhật TOOLS_DIRECTORY.md, đánh dấu "Phase 2"

---

## III. VẤN ĐỀ DỮ LIỆU — "Thiếu schema và multi-tenancy"

### 3.1 🔴 Chưa có PostgreSQL / Database schema chính thức

**Docs yêu cầu (Product_Report.md, Lớp 4):**
> PostgreSQL: Lưu toàn bộ lịch sử (tin nhắn, hành vi, submission)

**Hiện trạng:**
- Toàn bộ dữ liệu hiện chỉ lưu trong Redis (hoặc fallback local JSON)
- `ui-and-core/core/` có thư mục `database/` và `migrations/` → NestJS có thể đã có Postgres nhưng chưa rõ schema

**Vấn đề:**
- Redis là in-memory → Dữ liệu mất khi restart nếu không có persistence
- Không phù hợp cho historical analytics (engagement theo tuần/tháng)
- Không thể query phức tạp (JOIN, aggregation)

**Cần làm:**
- [ ] Xác nhận PostgreSQL schema trong NestJS (`core/src/database/`, `core/migrations/`)
- [ ] Thiết kế ERD cho: Users, Workspaces, Classes, Messages, Submissions, BehaviorLogs
- [ ] Tạo `docs/DATABASE_SCHEMA.md`
- [ ] Sync strategy: Redis (hot data) ↔ Postgres (cold storage)

---

### 3.2 🟡 Multi-tenancy chưa được triển khai

**Docs yêu cầu (AI_TA_Team_Full_Documentation.md, mục 5.3):**
> `workspace_id` prefix toàn bộ query, state, cache, vector namespace — thiết kế từ ngày đầu

**Hiện trạng code:**
- `redis_client.py`: Key prefix là `REDIS_KEY_PREFIX` (mặc định "ai_agent" hoặc "chat") — **KHÔNG có workspace_id**
- Tất cả events, memories, reminders đều là global, không phân biệt workspace
- Tool `summarize_chat` không nhận `workspace_id`

**Cần làm:**
- [ ] Thêm `workspace_id` vào tất cả Redis key patterns: `{prefix}:{workspace_id}:evt:{id}`
- [ ] Thêm `workspace_id` param vào tất cả tools
- [ ] API phải validate workspace_id trên mọi request
- [ ] Test data isolation giữa các workspace

---

## IV. VẤN ĐỀ CODE QUALITY — "Nợ kỹ thuật và inconsistency"

### 4.1 🟡 Hai LLM client khác nhau cho cùng model

**Hiện trạng:**
- `src/llm.py`: Dùng `ChatGoogleGenerativeAI(temperature=0, top_p=1, top_k=1)` → Agent chính
- `src/tools/base.py`: `get_llm()` cũng tạo `ChatGoogleGenerativeAI(temperature=0.1)` → Tools dùng riêng

**Vấn đề:**
- Tạo 2 LLM instance → tốn memory, config không nhất quán (temperature 0 vs 0.1)
- Nếu muốn switch model → phải sửa 2 chỗ

**Cần làm:**
- [ ] Dùng chung 1 LLM singleton qua `src/llm.py`
- [ ] Hoặc: `base.py` import từ `src/llm.py` thay vì tạo mới

---

### 4.2 🟡 Router chỉ hỗ trợ 2 nhãn, thiếu nhiều intent

**Hiện trạng (`nodes.py`):**
```python
VALID_LABELS = {"respond", "summary"}
```

**Vấn đề:**
- Docs mô tả Agent có khả năng: tra lịch, đặt nhắc nhở, ghi nhớ, đọc link...
- Nhưng Router chỉ phân loại "respond" (trả lời ngay) hoặc "summary" (tóm tắt)
- Tất cả các intent khác (schedule, memory, reminder, web) đều bị **fallback vào "respond"** → Agent sẽ trả lời bằng hallucination thay vì gọi tool

**Cần làm:**
- [ ] Mở rộng `QueryType` và `VALID_LABELS`: thêm `"schedule"`, `"memory"`, `"reminder"`, `"web"`
- [ ] Hoặc: Đổi Router thành binary: `"respond"` vs `"tool_use"` — đơn giản hơn

---

### 4.3 🟡 `MAX_ITERS = 1` — Agent chỉ gọi được 1 tool duy nhất

**Hiện trạng (`state.py`):**
```python
MAX_ITERS = 1
```

**Vấn đề:**
- Agent không thể thực hiện multi-step reasoning (VD: tìm lịch → không có → hỏi lại user)
- Không thể chain tools (VD: `summarize_chat` → phát hiện link → `read_link`)
- TOOLS_GUIDE.md mô tả quy trình đa bước nhưng code không hỗ trợ

**Cần làm:**
- [ ] Tăng `MAX_ITERS` lên 3-5 cho multi-step
- [ ] Thêm edge từ `tool_node` quay lại `orchestrator` (hiện tại `tool_node` → `final_response` → END, không loop)

---

### 4.4 🟡 LLM Failover chưa implement

**Docs yêu cầu:**
> LLM failover: Abstraction layer tự route sang Claude/GPT-4o Mini khi Gemini error >5% trong 10 phút

**Hiện trạng:**
- `base.py` có logic: Gemini → OpenRouter fallback, nhưng chỉ chạy **lúc khởi tạo**, không phải runtime failover
- `src/llm.py` hardcode Gemini, không có fallback

**Cần làm:**
- [ ] Tạo wrapper class `ResilientLLM` với circuit breaker pattern
- [ ] Track error rate, auto-switch khi vượt ngưỡng
- [ ] Hoặc: Dùng LiteLLM proxy (đã có sẵn library hỗ trợ multi-provider)

---

### 4.5 🟢 `.env.example` không khớp với `config.py`

**`.env.example`:**
- Liệt kê `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `QWEN_API_KEY` — không dùng trong code
- `DEFAULT_MODEL=claude-sonnet-4-20250514` — nhưng code dùng Gemini

**`config.py`:**
- Đọc `GEMINI_API_KEY`, `OPENROUTER_API_KEY`, `DEFAULT_MODEL`

**Cần làm:**
- [ ] Dọn `.env.example`: Xóa key không dùng, thêm key đúng
- [ ] Đồng bộ `DEFAULT_MODEL` mặc định

---

## V. VẤN ĐỀ TÀI LIỆU — "Docs tốt nhưng không khớp reality"

### 5.1 🟡 WORKLOG.md và JOURNAL.md chứa dữ liệu mẫu

**Hiện trạng:**
- Cả hai file đều chứa nội dung về "Nguyễn Văn A, Trần Thị B, Lê Văn C" — là **template ví dụ**, không phải tiến độ thật
- Đề cập TypeScript agent loop — trong khi dự án thực tế dùng Python

**Cần làm:**
- [ ] Xóa nội dung ví dụ, giữ template
- [ ] Cập nhật sprint thật: tiến độ AI Agent, Frontend, Core integration

---

### 5.2 🟡 Thiếu tài liệu kiến trúc tổng thể (Technical Architecture)

**Hiện trạng:**
- `redis_final_decision.md` có sơ đồ nhưng chỉ cho phần Redis
- Không có tài liệu nào mô tả: NestJS ↔ Python ↔ Redis ↔ Postgres ↔ Frontend

**Cần làm:**
- [ ] Tạo `docs/TECHNICAL_ARCHITECTURE.md` — Sơ đồ tổng thể, data flow, deployment diagram
- [ ] Mô tả rõ: Port nào, service nào, giao tiếp qua protocol gì

---

### 5.3 🟡 Thiếu API docs cho behavior tracking và at-risk endpoints

Hiện chỉ có `API_CHAT_GUIDE.md` cho endpoint `POST /api/v1/chat`.

**Cần làm:**
- [ ] Bổ sung docs cho: tracking events API, at-risk dashboard API, summary approval API
- [ ] Swagger auto-gen từ FastAPI đã có — cần bổ sung NestJS side

---

## VI. VẤN ĐỀ DEVOPS — "Chưa sẵn sàng deploy"

### 6.1 🟡 Chỉ có Dockerfile cho NestJS, không có cho Python Agent

**Hiện trạng:**
- `ui-and-core/core/Dockerfile` ✅
- `ui-and-core/core/docker-compose.yml` ✅ (chỉ cho NestJS)
- Python AI Agent (`src/`): **Không có Dockerfile**

**Cần làm:**
- [ ] Tạo `Dockerfile` cho Python Agent
- [ ] Tạo `docker-compose.yml` tổng hợp: Redis + Postgres + NestJS + Python Agent + Frontend
- [ ] Viết `docs/SETUP_GUIDE.md` — Hướng dẫn chạy toàn bộ hệ thống local trong 5 phút

---

### 6.2 🟡 Không có CI/CD pipeline

- `.github/` tồn tại nhưng chưa kiểm tra nội dung
- Không rõ có GitHub Actions hay không

**Cần làm:**
- [ ] Setup GitHub Actions: lint, test, build cho cả Python và NestJS
- [ ] Auto-deploy to Railway/Render khi merge to main

---

### 6.3 🟡 Tests chưa đủ

**Hiện trạng:**
- `tests/test_tools.py` (13KB) và `tests/test_stress_tools.py` (17KB) ✅
- Không có test cho: `nodes.py`, `graph.py`, `core.py`, `api.py`
- Không có integration test (gọi API end-to-end)

**Cần làm:**
- [ ] Unit test cho Router logic, Graph pipeline
- [ ] Integration test: FastAPI endpoint → LangGraph → Tool → Redis
- [ ] E2E test: Frontend → NestJS → Python Agent (nếu đã tích hợp)

---

## VII. MA TRẬN ƯU TIÊN

> Sắp xếp theo **Impact × Urgency** — việc nào nên làm trước.

| # | Vấn đề | Impact | Urgency | Ưu tiên |
|:--|:--|:--|:--|:--|
| 1 | AI Agent ↔ NestJS Core integration | 🔴 Rất cao | 🔴 Rất cao | **P0** |
| 2 | Behavior Tracking Event Bus | 🔴 Rất cao | 🔴 Rất cao | **P0** |
| 3 | At-Risk Detection System | 🔴 Rất cao | 🔴 Cao | **P0** |
| 4 | Ambient Summarizer (Auto-trigger) | 🔴 Rất cao | 🟡 Trung bình | **P1** |
| 5 | Router mở rộng intent + MAX_ITERS | 🟡 Cao | 🔴 Cao | **P1** |
| 6 | TA Dashboard UI | 🟡 Cao | 🟡 Trung bình | **P1** |
| 7 | Multi-tenancy (workspace_id) | 🟡 Cao | 🟡 Trung bình | **P1** |
| 8 | PostgreSQL schema + sync | 🟡 Trung bình | 🟡 Trung bình | **P2** |
| 9 | RBAC (Role-based access) | 🟡 Trung bình | 🟡 Trung bình | **P2** |
| 10 | LLM failover | 🟢 Thấp | 🟢 Thấp | **P2** |
| 11 | Docker-compose tổng hợp | 🟢 Thấp | 🟡 Trung bình | **P2** |
| 12 | Dọn WORKLOG/JOURNAL, .env.example | 🟢 Thấp | 🟢 Thấp | **P3** |
| 13 | CI/CD pipeline | 🟢 Thấp | 🟢 Thấp | **P3** |

---

## VIII. ĐỀ XUẤT LỘ TRÌNH HÀNH ĐỘNG

### Sprint A (Tuần 1-2): Foundation — "Nối hai thế giới"
1. **Thiết kế Integration Architecture** — NestJS gọi Python Agent qua HTTP hoặc Redis Pub/Sub
2. **Mở rộng Router** — Thêm intent types, tăng MAX_ITERS
3. **Behavior tracking basics** — `last_seen_at`, `session_start/end` vào Redis
4. **Dọn dẹp** — `.env.example`, LLM singleton, WORKLOG/JOURNAL

### Sprint B (Tuần 3-4): Core Features — "At-Risk + Ambient"
5. **At-Risk Detector** — Rule-based, chạy background mỗi 30 phút
6. **Ambient Summarizer scheduler** — Cron jobs cho morning digest, end-of-day
7. **TA Dashboard API** — Endpoints cho at-risk list, summary approval
8. **Multi-tenancy** — workspace_id prefix toàn bộ Redis keys

### Sprint C (Tuần 5-6): Polish — "UI + Deploy"
9. **TA Dashboard UI** — React components
10. **RBAC** — Phân quyền Student / TA / Ops
11. **Docker-compose** — One-command setup
12. **Tests + CI/CD** — GitHub Actions

---

> [!IMPORTANT]
> **Vấn đề lớn nhất của dự án hiện tại:** AI Agent (Python) và Chat Platform (NestJS) đang sống hoàn toàn tách biệt. Cho đến khi hai hệ thống này được nối với nhau, tất cả tính năng ambient (auto-summary, at-risk detection, behavior tracking) đều không thể hoạt động trong production. Đây là **blocke r số 1**.
