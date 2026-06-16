# Kế hoạch Chi tiết — TA Dashboard (AI TA Copilot)

> **Triết lý thực thi:** Ship nhanh → Có data → Nâng cấp dần.
> Không build tính năng phức tạp khi chưa có user và dữ liệu lịch sử.

---

## TỔNG QUAN 3 GIAI ĐOẠN

| Giai đoạn | Timeline | Mục tiêu chính | Tính năng |
|---|---|---|---|
| **MVP v1** | Tuần 1–2 | Dashboard có thể dùng thật | At-risk cơ bản + Summary Queue + UI |
| **v1.1** | Tuần 3–5 | Thu thập Academic Signals | Deadline detection + Điểm danh + Scheduled Recap |
| **Phase 2** | Tháng 2+ | Hệ thống thông minh | Baseline cá nhân + Contextual AI + Feedback Loop |

---

## GIAI ĐOẠN 1 — MVP v1 (Tuần 1–2)
> **Mục tiêu:** TA mở Dashboard lúc 8 giờ sáng và biết ngay "Hôm nay ai cần nhắn tin?"

---

### 🗄️ TASK 1.1 — Database Migration (Ngày 1–2)
**File:** `migrations/017_ta_dashboard_tables.sql`

**Việc cần làm:**
- [ ] Tạo bảng `ai_summary_drafts`:
  ```sql
  CREATE TABLE ai_summary_drafts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    space_id UUID REFERENCES spaces(id),
    room_id  UUID REFERENCES rooms(id),
    content  TEXT NOT NULL,
    draft_type TEXT DEFAULT 'evening_recap', -- 'morning_digest' | 'evening_recap'
    status TEXT DEFAULT 'pending',           -- 'pending' | 'approved' | 'rejected'
    approved_by UUID REFERENCES profiles(id),
    approved_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
  );
  ```
- [ ] Tạo bảng `at_risk_snapshots`:
  ```sql
  CREATE TABLE at_risk_snapshots (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    space_id    UUID REFERENCES spaces(id),
    user_id     UUID REFERENCES profiles(id),
    level       TEXT NOT NULL,  -- 'critical' | 'warning' | 'normal'
    reason      TEXT,           -- Lý do cụ thể: 'offline_48h', 'missed_deadline'...
    hours_since_active INTEGER,
    is_resolved BOOLEAN DEFAULT false,
    resolved_by UUID REFERENCES profiles(id),
    created_at  TIMESTAMPTZ DEFAULT NOW()
  );
  ```
- [ ] Tạo bảng `ta_action_logs`:
  ```sql
  CREATE TABLE ta_action_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ta_id        UUID REFERENCES profiles(id),
    student_id   UUID REFERENCES profiles(id),
    action_type  TEXT NOT NULL, -- 'sent_dm' | 'approved_summary' | 'dismissed_alert'
    snapshot_id  UUID REFERENCES at_risk_snapshots(id),
    notes        TEXT,
    created_at   TIMESTAMPTZ DEFAULT NOW()
  );
  ```

**Kiểm tra:** Chạy migration trên Supabase SQL Editor, xác nhận 3 bảng xuất hiện.

---

### ⚙️ TASK 1.2 — NestJS Backend: At-Risk Engine (Ngày 2–4)
**File mới:** `ui-and-core/core/src/modules/ta/ta.service.ts`

**Việc cần làm:**
- [ ] **Viết hàm `scanAtRiskStudents(spaceId)`:**
  - Query tất cả members trong space.
  - So sánh `profiles.last_seen` với `NOW()`:
    - `> 72h` → level `'critical'`
    - `> 48h` → level `'warning'`
  - Ghi kết quả vào bảng `at_risk_snapshots`.
- [ ] **Viết hàm `getAtRiskList(spaceId)`:**
  - Lấy danh sách `at_risk_snapshots` chưa resolved, kèm thông tin profile.
  - Trả về: `[{ user_id, display_name, avatar_url, level, reason, hours_since_active }]`
- [ ] **Viết hàm `resolveAlert(snapshotId, taId)`:**
  - Cập nhật `is_resolved = true`, `resolved_by = taId`.
  - Ghi log vào `ta_action_logs`.

**File mới:** `ui-and-core/core/src/modules/ta/ta.controller.ts`

- [ ] `GET /ta/at-risk?spaceId=` → Trả danh sách học viên cần chú ý.
- [ ] `POST /ta/at-risk/:id/resolve` → Đánh dấu đã xử lý.
- [ ] `GET /ta/summary-queue?spaceId=` → Lấy danh sách bản tóm tắt chờ duyệt.
- [ ] `POST /ta/summary-queue/:id/approve` → Duyệt và đẩy vào Group.
- [ ] `POST /ta/summary-queue/:id/reject` → Từ chối.

**Lưu ý bảo mật:**
- [ ] Thêm guard kiểm tra `role = 'admin' | 'owner'` trong space trước khi cho phép gọi các API `/ta/*`.

---

### 🐍 TASK 1.3 — Python AI: Summary → Draft Mode (Ngày 3–5)
**File:** `src/api.py`

**Việc cần làm:**
- [ ] Thêm endpoint `POST /api/v1/generate_summary_draft`:
  - Nhận: `{ space_id, room_id, draft_type: 'evening_recap' | 'morning_digest' }`
  - Gọi `summarize_chat()` như hiện tại.
  - **KHÔNG** gửi tin nhắn vào Group.
  - Gọi API NestJS để lưu kết quả vào bảng `ai_summary_drafts` với `status = 'pending'`.
  - Trả về: `{ draft_id, content, status: 'pending' }`.

**Kiểm tra:** Gọi endpoint thủ công bằng Postman, xác nhận draft xuất hiện trong Supabase.

---

### 🎨 TASK 1.4 — React Frontend: Dashboard Layout (Ngày 3–7)
**File mới:** `ui-and-core/ui/src/pages/TADashboard.jsx`

**Việc cần làm:**
- [ ] **Tạo route mới `/dashboard`** trong `App.jsx`:
  - Chỉ hiển thị với user có `role = 'admin' | 'owner'`.
  - Redirect về `'/'` nếu không đủ quyền.

- [ ] **Component `AtRiskPanel`:**
  - Gọi `GET /ta/at-risk?spaceId=`.
  - Hiển thị danh sách cards:
    - Avatar + Tên học viên.
    - Badge màu: 🔴 Critical / 🟡 Warning.
    - Text: "Không online X giờ".
    - Nút **"Nhắn tin"** → Mở DM với học viên đó.
    - Nút **"Đã xử lý"** → Gọi `POST /ta/at-risk/:id/resolve`.

- [ ] **Component `SummaryQueuePanel`:**
  - Gọi `GET /ta/summary-queue?spaceId=`.
  - Hiển thị từng card bản nháp:
    - Preview nội dung (300 ký tự đầu).
    - Nút **"Xem & Sửa"** → Mở modal editor.
    - Nút **"Duyệt"** → Approve và Pin vào Group.
    - Nút **"Bỏ qua"** → Reject.

- [ ] **Layout tổng thể:**
  ```
  ┌─────────────────────────────────────┐
  │  TA Dashboard — [Tên Space]         │
  ├──────────────┬──────────────────────┤
  │ At-Risk (3)  │ Summary Queue (1)    │
  │ 🔴 Nguyễn A │ Evening Recap        │
  │ 🟡 Trần B   │ [Xem & Sửa] [Duyệt] │
  │ 🟡 Lê C     │                      │
  └──────────────┴──────────────────────┘
  ```

**Kiểm tra hoàn chỉnh Task 1:**
- [ ] TA đăng nhập → Thấy menu "Dashboard".
- [ ] Dashboard hiển thị danh sách học viên offline > 48h.
- [ ] Nhấn "Nhắn tin" → Mở đúng khung DM.
- [ ] AI tạo draft summary → Xuất hiện trong Queue → TA duyệt → Pin vào Group.

---

## GIAI ĐOẠN 2 — v1.1: Academic Signals (Tuần 3–5)
> **Mục tiêu:** Dashboard có dữ liệu học thuật thật, giảm false positive.

---

### 🗄️ TASK 2.1 — Database: Academic Tables (Ngày 1)
**File:** `migrations/018_academic_signals.sql`

- [ ] Bảng `academic_deadlines`:
  ```sql
  CREATE TABLE academic_deadlines (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    space_id UUID REFERENCES spaces(id),
    room_id  UUID REFERENCES rooms(id),
    message_id UUID REFERENCES messages(id), -- Tin nhắn gốc của TA
    title    TEXT NOT NULL,
    due_at   TIMESTAMPTZ NOT NULL,
    created_by UUID REFERENCES profiles(id),
    created_at TIMESTAMPTZ DEFAULT NOW()
  );
  ```
- [ ] Bảng `academic_submissions`:
  ```sql
  CREATE TABLE academic_submissions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deadline_id UUID REFERENCES academic_deadlines(id),
    user_id     UUID REFERENCES profiles(id),
    status      TEXT DEFAULT 'pending',  -- 'pending' | 'submitted' | 'late'
    confirmed_at TIMESTAMPTZ,
    created_at   TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(deadline_id, user_id)
  );
  ```
- [ ] Bảng `attendance_records`:
  ```sql
  CREATE TABLE attendance_records (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    space_id   UUID REFERENCES spaces(id),
    room_id    UUID REFERENCES rooms(id),
    message_id UUID REFERENCES messages(id),
    user_id    UUID REFERENCES profiles(id),
    is_present BOOLEAN DEFAULT false,
    session_date DATE DEFAULT CURRENT_DATE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(message_id, user_id)
  );
  ```

---

### ⚙️ TASK 2.2 — NestJS: Deadline Detection (Ngày 2–4)
**File:** `ui-and-core/core/src/gateways/chat.gateway.ts`

**Việc cần làm:**
- [ ] Trong event handler `sendMessage`, sau khi lưu tin nhắn:
  - Kiểm tra `user role` là `admin | owner`.
  - Nếu đúng, gọi Python AI endpoint `/api/v1/detect_intent` với nội dung tin nhắn.
  - Nếu AI trả về intent `assignment_deadline`:
    - Emit event Socket.io **chỉ về phía TA**: `{ event: 'deadline_detected', data: { deadline_text, message_id } }`.
    - TA nhìn thấy Quick Action: **"📌 Phát hiện deadline. Bạn có muốn track không?"**

**File:** `ui-and-core/core/src/modules/ta/ta.service.ts`
- [ ] Hàm `createDeadline(dto)` → Ghi vào `academic_deadlines`.
- [ ] Hàm `scheduleSubmissionCheck(deadlineId)` → Lên lịch job sau `due_at + 2h`.

---

### 🐍 TASK 2.3 — Python AI: Intent Detection Endpoint (Ngày 2–3)
**File:** `src/api.py`

- [ ] Thêm endpoint `POST /api/v1/detect_intent`:
  - Nhận: `{ content: string, sender_role: string }`
  - Prompt LLM phân loại:
    - `assignment_deadline`: "Nộp bài trước...", "Deadline...", "Hạn chót..."
    - `attendance_call`: "Điểm danh", "Check in"
    - `none`: Tin nhắn thường
  - Trả về: `{ intent: string, extracted: { deadline_text?, due_at? } }`

---

### ⚙️ TASK 2.4 — NestJS: Reaction-based Attendance & Submission (Ngày 3–5)
**File:** `ui-and-core/core/src/gateways/chat.gateway.ts`

**Việc cần làm:**
- [ ] Trong event `addReaction`:
  - Nếu `emoji = '✅'`:
    - Kiểm tra message gốc có chứa keyword "điểm danh" không (hoặc có flag `is_attendance_call`).
    - Nếu đúng → Ghi vào `attendance_records` với `is_present = true`.
- [ ] Sau khi submission check job chạy:
  - AI DM tự động tới học viên đã react ✅ vào tin nhắn bài tập.
  - Tin nhắn DM có 2 nút: **Đã nộp** / **Chưa nộp**.
  - Kết quả ghi vào `academic_submissions`.

---

### 🎨 TASK 2.5 — Frontend: Quick Action & Enhanced Dashboard (Ngày 4–7)
**Việc cần làm:**
- [ ] **Quick Action Prompt trong Chat:**
  - Khi nhận Socket event `deadline_detected`, hiển thị banner nhỏ phía trên input chat của TA: "📌 Phát hiện: *[deadline_text]*. [Track ngay]"
  - Click "Track ngay" → Gọi `POST /ta/deadlines` với nội dung trích xuất.

- [ ] **Cập nhật AtRiskPanel:**
  - Thêm cột "Lý do cụ thể":
    - `offline_48h` → "Không online 2 ngày"
    - `missed_deadline` → "Chưa nộp bài: [tên bài]"
    - `absent` → "Vắng buổi học hôm qua"
  - Cập nhật nút "Nhắn tin" để load draft message từ AI.

**Kiểm tra hoàn chỉnh Task 2:**
- [ ] TA nhắn "Nộp bài Writing trước 23:59" → Xuất hiện Quick Action → Click Track.
- [ ] Deadline lưu vào Supabase.
- [ ] 2h sau deadline: AI DM tới học viên chưa xác nhận.
- [ ] Dashboard hiển thị tên deadline cụ thể trong lý do At-risk.

---

## GIAI ĐOẠN 3 — Phase 2: Intelligent Scoring (Tháng 2+)
> **Điều kiện tiên quyết:** Có ít nhất 4 tuần dữ liệu thật từ Giai đoạn 1 & 2.

| Task | Mô tả | Dependency |
|---|---|---|
| Tính Behavioral Baseline | Tính trung bình hoạt động 4 tuần gần nhất / học viên | Cần ≥ 4 tuần data |
| Composite Score Engine | Kết hợp Behavioral (30%) + Academic (50%) + Contextual (20%) | Cần baseline + academic_signals |
| Contextual Extraction | AI quét tin nhắn "xin phép nghỉ" để giảm điểm at-risk | Cần prompt fine-tuning |
| Feedback Loop UI | Pop-up TA: "Học viên có phản hồi không?" | Cần ta_action_logs đủ dữ liệu |
| ML Auto-tune | Dùng labeled data từ feedback loop để tinh chỉnh threshold | Cần ≥ 200 labeled cases |

---

## ĐỊNH NGHĨA "DONE" CHO MỖI GIAI ĐOẠN

### MVP v1 Done khi:
- [ ] TA vào `/dashboard` thấy danh sách học viên offline > 48h.
- [ ] Nhấn "Nhắn tin" mở đúng DM.
- [ ] AI tạo được bản nháp tóm tắt, TA duyệt và pin vào group.

### v1.1 Done khi:
- [ ] TA nhắn "Nộp bài..." → Hệ thống bắt được deadline.
- [ ] Học viên react ✅ → Ghi nhận điểm danh.
- [ ] Dashboard hiển thị lý do at-risk cụ thể (không chỉ "offline N giờ").

---

## RỦI RO & PHƯƠNG ÁN DỰ PHÒNG

| Rủi ro | Mức độ | Phương án dự phòng |
|---|---|---|
| AI detect intent sai (tiếng Việt không dấu) | Cao | Luôn có bước TA confirm trước khi lưu deadline |
| `last_seen` không cập nhật real-time | Trung | Fallback sang đọc từ Redis (`user:status:{id}`) thay vì Supabase |
| TA không quen dùng Dashboard | Cao | Onboarding: Demo 5 phút khi setup. Gửi daily digest qua DM nếu TA không mở Dashboard |
| Socket.io emit event về phía TA bị miss | Trung | Đặt thêm badge số lượng deadline cần track trên icon Dashboard |

---

*Phiên bản: v2.0 — Cập nhật theo PRD Con đường B + Đánh giá khả thi thực tế.*
*Người tạo: Antigravity AI Assistant — 06/05/2026*
