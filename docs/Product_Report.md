# AI TA Copilot — Báo Cáo Sản Phẩm Toàn Cảnh

> **Dành cho:** Nội bộ nhóm phát triển  
> **Phiên bản:** 1.0 — Tháng 4/2026  
> **Thành viên:** Quách Ngọc Quang · Phạm Việt Hoàng · Phan Anh Khôi

---

## Mục lục

1. [Chúng ta đang build cái gì](#1-chúng-ta-đang-build-cái-gì)
2. [Hai nhóm người dùng — ai dùng, dùng khi nào, dùng để làm gì](#2-hai-nhóm-người-dùng)
3. [Sản phẩm hoạt động như thế nào trong một ngày thực tế](#4-vòng-vận-hành-một-ngày-thực-tế)
4. [Kiến trúc hệ thống — nhìn từ góc PM](#4-kiến-trúc-hệ-thống-nhìn-từ-góc-pm)

---

## 1. Chúng ta đang build cái gì

### Định nghĩa sản phẩm

**AI TA Copilot** là nền tảng web chat B2B dành cho trung tâm luyện thi, tích hợp lớp AI ambient giúp:

| Cho ai | Làm được gì |
|---|---|
| **Học viên** | Chat hỏi AI, tự động nhận tóm tắt bài bỏ lỡ, tra cứu tài liệu, đặt lịch nhắc nhở, xem tiến độ bản thân |
| **Trợ giảng (TA)** | Tất cả tính năng học viên + dashboard at-risk, approve summary, xem hành vi toàn lớp, broadcast thông báo |
| **Ops Manager** | Analytics tổng quan: retention, engagement, submission rate theo lớp và theo thời gian |

### Sản phẩm KHÔNG phải là gì

- Không phải chatbot FAQ đơn thuần
- Không phải LMS truyền thống (không thay thế Google Classroom)
- Không phải ứng dụng chat chung chung (không phải Zalo/Telegram thứ hai)
- Không phải hệ thống thay thế hoàn toàn con người — AI xử lý ~40–50% workload lặp lại, phần còn lại vẫn cần TA

### Tại sao phải tự build platform

AI ambient cần đọc được **toàn bộ behavior signal trong thời gian thực**: ai online, ai join lại sau bao lâu, ai đọc tin nào, ai không phản hồi bao nhiêu tiếng. Các signal này không lấy được từ Zalo/Telegram do giới hạn API. Không có signal → không có AI ambient.

---

## 2. Hai nhóm người dùng

### 2.1 Học viên — "Người bạn học biết mọi thứ về lớp"

**Chân dung:** Đang ôn IELTS/SAT, đi làm full-time hoặc học đại học song song. Thời gian ít, áp lực cao, hay bỏ lỡ buổi học.

**Họ mở app khi nào:**
- Sáng sớm → xem hôm nay có deadline gì không
- Giờ trưa → tranh thủ ôn lại bài
- Tối muộn → làm bài tập, hỏi câu chưa hiểu
- Sau khi vắng mấy ngày → không biết mình đang miss gì

**Những việc họ sẽ làm trên sản phẩm:**

| Tính năng | Câu người dùng sẽ gõ | Cách AI xử lý |
|---|---|---|
| Tóm tắt bài bỏ lỡ | "Tóm tắt buổi hôm qua cho mình" | Ambient (tự hiện) + on-demand khi gõ |
| Tra cứu slide/tài liệu | "Slide Writing Task 2 tuần trước đâu?" | RAG search trong knowledge base lớp |
| Hỏi nội dung chuyên môn | "Giải thích lại coherence là gì?" | RAG + knowledge base của trung tâm |
| Xem deadline còn lại | "Tuần này mình còn bài gì chưa nộp?" | Query submission log của user đó |
| Đặt lịch nhắc nhở | "Nhắc mình 9h tối làm mock test" | Tạo reminder, hỏi có add calendar không |
| Xem tiến độ bản thân | "Mình đã nộp đủ bài chưa?" | Progress report cá nhân |

**Khoảnh khắc "aha" của học viên:**  
Mở app sau 3 ngày vắng → thấy ngay bản tóm tắt 3 buổi bỏ lỡ, danh sách việc cần làm trước buổi học tiếp theo — **không cần gõ gì, không cần cuộn lên đọc 300 tin nhắn cũ.**

---

### 2.2 Trợ giảng (TA) — "Người có siêu năng lực quan sát"

**Chân dung:** Quản 3–5 lớp, 150–250 học viên. Mỗi ngày dành 2–3 tiếng để check group, tóm tắt, nhắc bài — phần lớn là việc lặp lại không tạo giá trị.

**Họ mở app khi nào:**
- 8h sáng → check ai cần được nhắn hôm nay
- Trong ngày → trả lời câu hỏi chuyên môn, review bài nộp
- Sau buổi học → kiểm tra summary AI có cần chỉnh không
- Cuối tuần → xem học viên nào đang có xu hướng drop

**TA có tất cả tính năng của học viên, cộng thêm:**

| Tính năng mở rộng | Mô tả | Ví dụ thực tế |
|---|---|---|
| **At-risk dashboard** | Danh sách học viên cần follow-up, có lý do cụ thể | "Nguyễn Văn A: inactive 4 ngày, miss deadline Writing" |
| **Approve/edit summary** | Duyệt bản tóm tắt AI trước khi pin cho cả lớp | Draft AI → TA xem → Approve hoặc chỉnh nhỏ → Pin |
| **Student profile** | Hỏi về 1 học viên cụ thể qua chat | "Bạn A đang học thế nào?" → AI trả submission rate, lần cuối active |
| **Broadcast thông báo** | Gửi nhắc đến cả lớp 1 lần | Gõ lệnh → AI soạn draft → TA approve → gửi |
| **Class analytics** | Engagement, submission rate theo tuần | Xem lớp đang tăng hay giảm tương tác |
| **Quick follow-up** | Tap vào tên → nhắn trong 30 giây | Từ dashboard at-risk, bấm "Nhắn" là mở chat ngay |

**Interface quan trọng:** TA dùng **cùng một chat interface** với học viên — không phải màn hình riêng biệt. Khi cần xem analytics, TA có thêm tab dashboard. Đây là thiết kế đúng vì TA cũng là người dùng chat, chỉ có thêm quyền quan sát.

**Khoảnh khắc "aha" của TA:**  
8h sáng mở app, thấy ngay "hôm nay 3 học viên cần được nhắn tin" với lý do cụ thể. Nhắn xong trong 5 phút. Những ngày trước mất 45 phút check thủ công mà vẫn bỏ sót.

---

## 3. Vòng vận hành một ngày thực tế

Đây là cách sản phẩm "chạy" trong một ngày học bình thường — không có ai phải bấm gì để khởi động.

```
06:00  [AI]  Summarizer chạy qua đêm
             → Tóm tắt toàn bộ tin nhắn từ tối hôm trước
             → Tạo draft summary cho từng lớp
             → Behavior tracker quét: ai đã online, ai inactive bao lâu

07:30  [AI]  Morning digest push (tự động, không cần TA bấm)
             → Thông báo deadline hôm nay đến toàn bộ học viên
             → Nhắc lịch buổi học tiếp theo
             → Reminder bài tập chưa nộp (cá nhân hóa theo từng người)

08:00  [TA]  Mở dashboard — thấy ngay 3 việc cần làm:
             1. Danh sách at-risk: ai cần nhắn hôm nay và tại sao
             2. Summary chờ approve: đọc nhanh, click approve hoặc chỉnh nhỏ
             3. DAU sáng nay: lớp có active không hay đang drop?
             → Toàn bộ xử lý xong trong ~20 phút

08:00  [HV]  Học viên mở app
             → Nếu vắng >4h: thấy ngay summary buổi bỏ lỡ (không cần gõ gì)
             → Nếu có deadline hôm nay: thấy banner nhắc nhở
             → Gõ câu hỏi: AI trả lời dựa trên knowledge base lớp

09:00–22:00  [AI]  Monitor liên tục (mỗi 30 phút)
             → Quét behavior signal, cập nhật risk score
             → Nếu học viên vượt ngưỡng at-risk mới: push alert lên dashboard TA
             → TA không cần check thủ công — AI push khi có việc

23:00  [AI]  Tổng hợp cuối ngày
             → Gom tin nhắn, câu hỏi, thảo luận từ buổi học tối
             → Tạo draft summary cho ngày mai 6am
             → Vòng lặp khép lại
```

**Kết quả:** TA từ 2–3 tiếng check thủ công mỗi ngày → xuống còn ~20–30 phút, tập trung vào những follow-up thực sự tạo giá trị.

---

## 4. Kiến trúc hệ thống (nhìn từ góc PM)

Không cần hiểu code — chỉ cần hiểu **4 lớp và tại sao mỗi lớp tồn tại**.

### Lớp 1: Người dùng (Frontend)
Web app (PWA) chạy trên điện thoại và máy tính. Học viên thấy giao diện chat. TA thấy chat + dashboard. Thiết kế tối giản — mở ra là biết làm gì ngay.

### Lớp 2: Platform (Web Chat + API)
Nơi xử lý toàn bộ giao tiếp và **theo dõi hành vi**. Đây là lớp quan trọng nhất — không có lớp này, AI không có dữ liệu để hoạt động.

**Behavior Tracker** — thành phần cốt lõi, theo dõi:

| Signal | Ý nghĩa | Dùng để làm gì |
|---|---|---|
| `session_start / end` | Khi nào user mở/đóng app | Tính thời gian inactive |
| `last_seen_at` | Lần cuối user active | Cơ sở at-risk detection |
| `return_after_gap` | Join lại sau bao lâu vắng | Trigger Ambient Summarizer |
| `summary_scrolled` | Có thực sự đọc summary không | Đo read rate (khác với chỉ "thấy") |
| `assignment_submitted` | Nộp bài (kèm timestamp) | Tính đúng hạn hay trễ |
| `deadline_missed` | Deadline qua mà chưa nộp | Trigger cảnh báo at-risk |
| `weekly_engagement_score` | Tổng hợp hoạt động theo tuần | So sánh xu hướng, phát hiện drop sớm |

> **Lưu ý quan trọng:** Signal quan trọng nhất không phải "đang làm gì" mà là "ngừng làm gì". `last_seen_at` và `deadline_missed` tạo ra nhiều giá trị nhất.

### Lớp 3: AI (Intelligence Layer)
Ba "agent" chạy nền:

- **Ambient Summarizer:** Đọc toàn bộ tin nhắn → tóm tắt ngắn gọn → tạo draft → chờ TA approve
- **At-risk Detector:** Mỗi 30 phút chạy rule-based (inactive >48h, miss deadline, engagement giảm >50%) → cập nhật dashboard
- **Q&A Responder:** Khi học viên hỏi → tìm trong knowledge base (slide, tài liệu, ghi chú buổi học) → trả lời kèm nguồn

**Fallback:** Nếu Gemini lỗi, tự động chuyển sang Claude hoặc GPT-4o Mini — user không thấy gián đoạn.

### Lớp 4: Dữ liệu
- **PostgreSQL:** Lưu toàn bộ lịch sử (tin nhắn, hành vi, submission)
- **Vector DB:** Lưu embedding để AI tìm kiếm trong tài liệu nhanh
- **Redis:** Cache realtime — AI đọc từ đây để biết ngay lúc này ai đang online

**Quan trọng nhất về multi-tenancy:** Mỗi trung tâm là một `workspace` hoàn toàn tách biệt. Dữ liệu của trung tâm A không bao giờ "chạm" sang trung tâm B — thiết kế bắt buộc từ ngày đầu.

---