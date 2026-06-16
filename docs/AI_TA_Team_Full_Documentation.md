# AI Teaching Assistant Team - Full Project Documentation

**Project Name:** Nền tảng Trợ giảng AI Đa nhiệm (AI Teaching Assistant Team)
**Members:** Quách Ngọc Quang, Phạm Việt Hoàng, Phan Anh Khôi
**Product Concept:** AI TA Copilot — Nền tảng Web Chat B2B EdTech với intelligence layer ambient, tự động phát hiện học viên at-risk, tóm tắt nội dung và follow-up cá nhân hóa.

---

## 1. Project Strategy & Positioning

### 1.1 Core Insight

Phần lớn các trung tâm luyện thi không thiếu nội dung giảng dạy hay giáo viên giỏi. Họ thiếu **khả năng theo sát từng học viên ở quy mô lớn**.

Khi một lớp có 80 học viên và 1 TA, không ai có thể biết ai đang tụt lại, ai đang miss nội dung quan trọng, ai sắp bỏ khóa — cho đến khi đã quá muộn. TA quá tải với câu hỏi lặp và tóm tắt thủ công, không còn thời gian cho những việc thực sự tạo giá trị: follow-up cá nhân hóa và giữ chân học viên at-risk.

> **Pain thật sự:** Không phải "quá nhiều tin nhắn" — mà là "không ai follow từng học viên và hệ thống không biết ai đang tụt lại."

**Giải pháp:** AI TA Copilot — một lớp intelligence ambient chạy nền trên Web Chat Platform, liên tục đọc tín hiệu hành vi, tự động tóm tắt, phân loại thông tin và chủ động cảnh báo TA khi học viên có dấu hiệu at-risk — tất cả mà không yêu cầu bất kỳ ai phải bấm gì hay thay đổi thói quen. Sản phẩm không thay thế TA — nó biến 1 TA thành người có thể quản lý hiệu quả gấp đôi số học viên với cùng chất lượng chăm sóc.

### 1.2 Strategy Statement

**For** các doanh nghiệp EdTech / Trung tâm luyện thi quy mô vừa và lớn,
**who struggle with** TA quá tải không thể theo sát từng học viên, học viên tụt lại âm thầm mà không ai phát hiện, dẫn đến dropout cao và tỷ lệ hoàn thành thấp,
**our product helps them** tự động hóa việc giám sát và follow-up cá nhân hóa thông qua đội ngũ AI TA Copilot chạy ambient,
**through** Web Chat Platform với intelligence layer phát hiện sớm học viên at-risk, tự động tóm tắt và push thông tin đúng người đúng lúc,
**unlike** chatbot bên thứ ba thụ động hoặc TA con người không thể theo sát 200 học viên cùng lúc,
**because** quyền sở hữu toàn bộ platform → đọc được toàn bộ behavior signal → kích hoạt AI agent ambient mà không cần user thay đổi hành vi.

### 1.3 Positioning

| | Mô tả |
|---|---|
| **Chúng tôi là** | AI TA Copilot — intelligence layer ambient chạy trên Web Chat Platform, giúp TA và Ops Manager biết ngay ai đang tụt lại, tự động follow-up cá nhân hóa, và giảm 40–50% workload lặp lại |
| **Chúng tôi không phải** | Chatbot FAQ đơn thuần, LMS truyền thống, ứng dụng chat chung chung, hay hệ thống thay thế hoàn toàn TA con người |
| **Giới hạn thật sự** | AI xử lý được ~40–50% workload TA — phần còn lại (cảm xúc, edge case, follow-up phức tạp) vẫn cần người |

### 1.4 Lý Do Xây Platform Riêng

**Ambient intelligence hoạt động được nhờ platform đọc được toàn bộ behavior signal trong thời gian thực:** ai online, ai join lại sau bao lâu, ai đọc tin nào, ai không phản hồi bao nhiêu tiếng. Các signal này không lấy được từ Zalo/Telegram do giới hạn API bên thứ ba. Không có signal, không có AI ambient.

**Rủi ro phân phối:** Yêu cầu học viên chuyển sang platform mới là rủi ro cao nhất của dự án. Kế hoạch giảm thiểu:

| Giai đoạn | Chiến thuật |
|---|---|
| Tháng 1–3 | Target trung tâm không lock-in Zalo: đang dùng Google Classroom, Microsoft Teams, hoặc đã có platform chat riêng. |
| Tháng 4–6 | Với trung tâm dùng Zalo: cung cấp migration kit. Platform cần có thứ Zalo không có: tài liệu + lịch học + bài tập + chat tập trung một nơi. |
| Trigger point | Nếu sau tháng 3, adoption rate <30% → cân nhắc hybrid: embed summary widget vào Zalo OA song song. |

---

## 2. Market & Customer Analysis

### 2.1 Bức Tranh Thị Trường EdTech Việt Nam

| Chỉ số | Con số | Nguồn |
|---|---|---|
| Tổng thị trường EdTech VN | ~$1.08 tỷ USD (2024) | Expert Market Research, 2024 |
| CAGR dự kiến | ~13% đến 2034 | Expert Market Research, 2024 |
| Phân khúc Online Education | ~$364–397 triệu USD (2024–2025) | Statista; JDI Group |
| Số công ty EdTech active | ~750 công ty | Vietnam EdTech White Paper 2024 |
| E-learning revenue 2023 | $328 triệu USD (+15% YoY) | B-Company Research |

**Beachhead phù hợp nhất:** Phân khúc luyện thi quốc tế (IELTS, SAT, CFA) — ARPU cao, pain point TA overload rõ nhất, sẵn sàng chi tiền cho công cụ nâng cao chất lượng.

### 2.2 Customer / Segment Card

- **Segment:** Quản lý Vận hành (Operations Manager) / Head of TA tại trung tâm luyện thi 500+ học viên active.
- **Pain moment:** Cuối tháng nhìn báo cáo, thấy 20% học viên không nộp bài tuần này — nhưng không biết tại sao, ai, và từ khi nào. Đến khi TA nhắn tin hỏi thì học viên đã âm thầm không online 10 ngày.
- **Câu hỏi cần trả lời mỗi ngày:** *"Hôm nay ai đang tụt lại? Ai cần được TA nhắn tin?"* — câu hỏi này hiện không có hệ thống nào trả lời tự động.
- **Access path:** B2B SaaS, chào hàng trực tiếp cho Ban Giám Đốc/Head of Ops. Mời thử miễn phí 1 tháng với 2–3 lớp pilot. Chứng minh ROI bằng dashboard thật.

### 2.3 Need Map

- **Need #1 — Ambient Summarizer:** Tự động tóm tắt nội dung đã bỏ lỡ và push đến học viên khi họ join lại — không cần bấm gì.
- **Need #2 — At-Risk Detection:** Phát hiện học viên inactive/miss deadline trong 24h và cảnh báo TA để follow-up đúng người, đúng lúc.
- **Need #3 — Q&A / Responder:** Xử lý Tier-1 Support (nhắc lịch, FAQ) để tốc độ phản hồi < 5 phút.
- **Need #4 — Facilitator / Motivator:** (Phase sau) Tạo Quiz, nhắc bài cá nhân hóa sâu theo hành vi từng học viên.

### 2.4 TAM / SAM / SOM

| Layer | Ước tính | Cơ sở |
|---|---|---|
| **TAM** | ~$50M/năm | ~5% thị trường EdTech B2B VN là chi phí vận hành TA và support. Benchmark: trung tâm lớn tốn 15–25% doanh thu cho nhân sự hỗ trợ. |
| **SAM** | ~$8–10M/năm | ~200–300 trung tâm ngoại ngữ & chứng chỉ quốc tế có 500+ học viên active. Mỗi trung tâm chi ~3–5M VNĐ/tháng cho TA. |
| **SOM Year 1** | ~$100K USD | 20 trung tâm × 10M VNĐ/tháng = ~2.4 tỷ VNĐ/năm. |

### 2.5 ROI Pitch Cho Khách Hàng

Không claim "thay hoàn toàn TA" — AI là Copilot, TA vẫn quyết định cuối cùng. Claim thực tế và defensible: **AI amplify người, không thay người.**

| Chỉ số | Hiện tại | Với AI TA Copilot |
|---|---|---|
| Số lớp 1 TA quản hiệu quả | ~10 lớp/tháng | ~18–20 lớp/tháng |
| Chi phí TA cho 50 lớp | 5 TA × 10M = 50M VNĐ/tháng | 3 TA × 10M + 10M SaaS = 40M VNĐ/tháng |
| **Tiết kiệm** | — | **~10–15M VNĐ/tháng (20–30% cost reduction)** |
| Tốc độ phát hiện at-risk | Cuối tuần (quá muộn) | Trong vòng 24h |

**ROI gói Growth (10M VNĐ/tháng):** Tiết kiệm ~10–15M lương TA → payback trong tháng đầu, ROI thuần ~1.5–2×.

### 2.6 Competitive Landscape

| Nhóm | Đại diện | Điểm yếu vs chúng ta |
|---|---|---|
| **Global AI Tutor (B2C)** | Khanmigo, Tutor AI | B2C thuần, không có TA dashboard, không có tiếng Việt, không ambient |
| **Global LMS + AI** | LearnWise AI, Adaptemy | Quá lớn và đắt, không phù hợp quy mô VN, không có at-risk detection |
| **DIY / Low-code** | n8n + Zalo OA bot | Không có intelligence layer, cần kỹ thuật duy trì, không có ambient trigger |
| **Đối thủ nội địa** | Startup chatbot VN | Chưa có vertical EdTech sâu, không có behavior signal từ owned platform |

**Lợi thế khác biệt:** Ambient intelligence từ owned platform, at-risk detection real-time 24h, human-in-the-loop đúng chỗ, workspace isolation hoàn toàn.

---

## 3. Product Requirements (PRD)

### 3.1 Nguyên Tắc Thiết Kế Cốt Lõi

- **Zero-click experience:** AI tự chạy, tự trigger, tự push thông tin đến đúng người — không yêu cầu user thay đổi hành vi hay nhớ bấm gì.
- **Ship nhanh, iterate nhanh:** Ambient summary chất lượng 70% nhưng tự động mỗi ngày tạo ra nhiều giá trị hơn Summarizer chất lượng 95% nhưng không ai bấm.
- **Instrument everything:** Mọi interaction đều đo được. Mọi output AI đều có thể TA label đúng/sai — data từ production là nguyên liệu cải thiện model.

### 3.2 MVP Boundary Sheet

| Thành phần | Trạng thái | Lý do |
|---|---|---|
| **Web Chat UI (PWA)** | ✅ In-scope | Foundation để đo tất cả behavior signal |
| **Ambient Summarizer** | ✅ In-scope | Auto trigger khi user join lại sau >4h; TA approve → pin |
| **At-Risk Dashboard** | ✅ In-scope | Trả lời "Hôm nay ai cần được nhắn tin?" — mission critical |
| AI Responder (Human-in-the-loop) | 🔄 Defer v1.1 | Cần TA Dashboard phức tạp hơn |
| AI Facilitator (Quiz) | ❌ Phase 2 | Nice-to-have sau khi validate adoption |
| AI Motivator (nhắc bài deep) | ❌ Phase 3 | Cần tích hợp sâu với LMS |
| Voice/Audio Chat | ❌ Out-of-scope | Tốn API, không phải luồng tương tác chính |

**Non-Goals:** Thay thế giảng viên chuyên môn, mạng xã hội chung chung, command-driven interface.

### 3.3 User Stories

**Học viên:**
> Khi tôi mở app sau một buổi tối bận, tôi muốn thấy ngay bản tóm tắt những gì đã diễn ra hôm qua — không cần cuộn lại, không cần bấm gì — để tôi biết mình cần làm gì trước buổi học tiếp theo.

**Trợ giảng (TA):**
> Tôi muốn mở đầu ngày làm việc bằng một danh sách ngắn: hôm nay ai đang tụt lại, ai chưa đọc bài tóm tắt, ai chưa nộp bài — để tôi ưu tiên nhắn đúng người thay vì check từng group thủ công.

**Operations Manager:**
> Tôi muốn báo cáo tuần tự động: tỷ lệ engagement theo từng lớp, số học viên at-risk, thời gian TA tiết kiệm — để chứng minh ROI với Ban Giám Đốc mà không cần tự tổng hợp số liệu.

### 3.4 AI-Specific Implementation

**Model:** Gemini 2.0 Flash — Low latency, low cost, large context window phù hợp đọc trọn vẹn lịch sử chat nhóm.

**Kiến trúc MVP:** Summarization pipeline đơn giản (ingest → summarize → trigger). LangGraph được setup từ MVP với 1 node để Phase 2 thêm agent không cần refactor lớn.

**Trigger types:**
- **Join-alert:** User join lại sau >4h → auto hiện summary ngay màn hình đầu tiên.
- **End-of-day:** 21:00 hàng ngày → AI tạo draft, TA approve → auto pin lên đầu group.
- **Morning digest:** 7:30 sáng → push tóm gọn deadline, bài tập, lịch học đến toàn bộ học viên.

**Fallback UX:**
- **Responder (Phase 2):** Draft hiển thị trên TA Dashboard — Approve/Edit/Reject. Message gửi dưới tên TA, không phải tên AI.
- **Summarizer:** Luôn đi kèm tooltip: *"Bản tóm tắt do AI tạo có thể bỏ sót chi tiết nhỏ."*
- **LLM failover:** Abstraction layer tự route sang Claude/GPT-4o Mini khi Gemini error >5% trong 10 phút.

**At-Risk Dashboard — Criteria:**

| Flag | Điều kiện |
|---|---|
| 🔴 Critical | Inactive >72h VÀ miss >1 deadline |
| 🔴 Critical | Chưa nộp bài >3 ngày sau deadline |
| 🟡 Warning | Inactive >48h |
| 🟡 Warning | Chưa đọc summary >24h |
| 🟡 Warning | Engagement giảm >50% so với tuần trước |

### 3.5 Stickiness Loop

```
Học viên vào app mỗi sáng
        ↓
Thấy morning digest tự động (không bấm gì)
        ↓
Biết hôm nay có deadline → nộp bài / hỏi TA
        ↓
TA nhận at-risk alert → nhắn đúng người trong 30 giây
        ↓
Học viên được follow-up → cảm thấy được quan tâm → ở lại khóa học
        ↓
Data behavior tích lũy → at-risk detection chính xác hơn
        ↓
TA thấy dashboard ngày càng hữu ích → switching cost tăng
        ↓
(loop lặp lại mỗi ngày)
```

### 3.6 Success Metrics

| Metric | Target 4 tuần | Cách đo |
|---|---|---|
| **Ambient summary read rate** | >50% học viên đọc mỗi ngày | Event: summary_shown vs summary_scrolled |
| **At-risk follow-up rate** | >70% được TA nhắn trong 24h | Dashboard alert vs TA action log |
| **TA approve rate** | >65% summary approve không sửa | Approve / Edit / Reject log |
| **Homework completion** | +10% so với baseline | Data từ trung tâm |
| **DAU/WAU ratio** | >50% (dùng >3 ngày/tuần) | Platform analytics |
| **Latency — join alert** | <3 giây | AI action log |

---

## 4. Validation & PMF Scorecard

### 4.1 Riskiest Assumptions

| # | Assumption | Cách test | Kill signal |
|---|---|---|---|
| 1 | Học viên đọc ambient summary hàng ngày mà không cần bấm gì | Deploy 2 tuần, đo read rate | Read rate <30% sau 2 tuần |
| 2 | TA dùng At-Risk Dashboard mỗi sáng và hành động theo | Đo dashboard open rate & follow-up action | Dashboard open rate <50% DAU |
| 3 | Trung tâm sẵn sàng đưa học viên lên platform mới | Onboard 1 lớp pilot, đo activation rate | Activation rate <40% sau 1 tuần |
| 4 | Summarizer output đủ chính xác để TA approve không cần sửa nhiều | Đo TA edit rate | Edit rate >60% |

### 4.2 Hypothesis & RAT

**Hypothesis:** Ambient summary push-based sẽ được dùng hàng ngày và tạo habit đủ mạnh để giữ retention.

**RAT (Cheapest test):** Deploy ambient summary cho 1–2 lớp pilot trong 2 tuần. Đo:
- Tỷ lệ học viên cuộn đọc summary trong 30 phút đầu mỗi ngày.
- Số câu hỏi lặp gửi TA trước và sau khi có summary.
- TA có approve và pin summary không, hay vẫn tự viết tay?

### 4.3 PMF Scorecard

**Aha Moment:**
> TA mở dashboard lúc 8 giờ sáng, thấy "Nguyễn Văn A chưa online 3 ngày và miss deadline bài Writing." TA nhắn tin cho A trong 30 giây. Buổi tối A nộp bài. TA nhận ra: đây là việc trước đây không thể làm vì không biết ai cần được nhắn — giờ AI phát hiện, TA chỉ cần hành động.

**Actionable Metrics:**
- WAU ratio trên tổng học viên đăng ký — đo habit formation.
- TA Approval Rate — đo AI tiết kiệm bao nhiêu thời gian thực sự.
- Retention Curve: >40% sau 4 tuần.

**Vanity Metrics không dùng:**
- Số tin nhắn AI sinh ra (AI có thể đang spam).
- Số group chat được tạo (trung tâm có thể tạo nhiều nhưng học viên không tương tác).

**PMF Signal thật sự:**
- Ít nhất 1 trung tâm nói: *"Nếu không có tool này, tôi phải thuê thêm 1 TA."*
- Retention sau 3 tháng >80% trong nhóm pilot.
- NPS từ Operations Manager >40.

---

## 5. AI Critique, Roadmap & Business Model

### 5.1 Moat Hypothesis

Moat được xây theo 3 lớp:

1. **Workflow Lock-in:** TA dùng dashboard at-risk hàng ngày → workflow dependency → không thể bỏ tool mà không mất productivity.
2. **Structured Behavior Data:** Dữ liệu hành vi đã được label (ai đọc summary, ai nộp bài, ai at-risk và TA đã làm gì) — rất khó replicate, khác hoàn toàn với chat history thô.
3. **Knowledge Flywheel:** Knowledge base của từng trung tâm được làm giàu liên tục bởi chính TA và học viên — tài sản thuộc về trung tâm, khó export và rebuild ở hệ thống khác.

### 5.2 Pricing & Business Model

**Per Workspace (Per Trung Tâm):**

| Tier | Giá | Giới hạn | Phù hợp |
|---|---|---|---|
| **Pilot** | Miễn phí | 3 lớp, 1 TA account | Seed customers — đổi lấy feedback |
| **Starter** | 5M VNĐ/tháng | 20 lớp, 500 học viên | Trung tâm nhỏ |
| **Growth** | 10M VNĐ/tháng | 50 lớp, 2.000 học viên | Sweet spot |
| **Scale** | 20M VNĐ/tháng | Unlimited | Trung tâm lớn, nhiều cơ sở |

**Gross Margin ước tính (gói Growth):** Cost ~2M VNĐ/tháng (Gemini API + infra) → Margin ~80%.

### 5.3 Open Questions Cần Quyết Định

1. **Ambient trigger threshold:** >2h, >4h, hay >6h offline? → A/B test ngay sprint đầu.
2. **Summary format:** Gạch đầu dòng ngắn hay highlight message quan trọng? → A/B test song song.
3. **At-risk criteria chính xác:** Inactive >48h, miss deadline, chưa đọc summary >24h, engagement giảm >50% — xác định rõ trước khi build dashboard.
4. **TA approve flow:** Approve trước pin, hay auto-pin + timeout 4h nếu TA không action?
5. **Multi-tenancy:** `workspace_id` prefix toàn bộ query, state, cache, vector namespace — thiết kế từ ngày đầu, không retrofit sau.

### 5.4 Lộ Trình Phát Triển

| Phase | Timeline | Milestone |
|---|---|---|
| **MVP** | Tháng 1–3 | Ambient Summarizer + At-Risk Dashboard. 3–5 trung tâm pilot. Validate: ambient summary DAU >50%. |
| **v1.1** | Tháng 4–6 | AI Responder (Human-in-the-loop) + LangGraph Multi-Agent + RAG. Convert 10 trung tâm paid. |
| **Phase 2** | Tháng 7–12 | AI Facilitator (Quiz). Mở rộng phân khúc CFA, luyện thi ĐH. Mục tiêu: ~2.4 tỷ VNĐ ARR (~$100K USD). |
| **Phase 3** | Năm 2 | AI Motivator (nhắc bài cá nhân hóa sâu). Predictive Dropout ML. Multi-Agent 4 agent đầy đủ. |

### 5.5 Ma Trận Rủi Ro

| Rủi ro | Mức độ | Kế hoạch ứng phó |
|---|---|---|
| **Học viên không lên platform mới** | Rất cao | Target trung tâm không lock-in Zalo; platform có value ngoài chat; trigger point: <30% activation → test hybrid Zalo widget |
| **Ambient summary bị ignore** | Cao | A/B test timing và format; thêm personalized mention (@tên học viên) nếu cần |
| **At-risk detection không chính xác** | Trung bình | Rule-based MVP, TA feedback loop cải thiện dần; TA có thể dismiss false positive |
| **Gemini downtime mùa thi** | Thấp | LLM abstraction layer → auto failover sang Claude/GPT-4o Mini |
| **Đối thủ copy tính năng** | Thấp (ngắn hạn) | Lock-in 10 khách hàng đầu bằng workflow integration sâu; behavior data tích lũy tạo moat dài hạn |

---

*Tài liệu project report — AI Teaching Assistant Team. Phiên bản tiếp theo sau sprint đầu tiên (2 tuần pilot).*
