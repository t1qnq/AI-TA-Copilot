# Hướng dẫn sử dụng Tool

Tài liệu này là nguồn tham chiếu duy nhất và đầy đủ nhất về toàn bộ hệ thống công cụ (Tools). Nó bao gồm hướng dẫn vận hành hiện tại, tài liệu tích hợp cho Agent, và lộ trình phát triển tương lai.

---

## PHẦN 1: HỆ SINH THÁI CÔNG CỤ HIỆN TẠI (CURRENT TOOLS)

Hệ thống được xây dựng trên nền tảng **Unified Redis Architecture**, đảm bảo mọi Tool đều có chung tầm nhìn về dữ liệu.

### 1.1 Bộ Nhớ Tri Thức (Persistent Memory)
Giúp Agent học và nhớ các thông tin phi cấu trúc.
- **`save_memory(content, category)`**:
    - **Chức năng**: Lưu "insight" (sở thích, thói quen, ghi chú) vào Redis.
    - **Redis Key**: `chat:mem:{id}` (Hash) & `chat:mem:index` (Sorted Set).
    - **Cách dùng**: Khi người dùng cung cấp thông tin mang tính cá nhân hoặc hướng dẫn làm việc.
- **`get_memories(query, limit)`**:
    - **Chức năng**: Tìm kiếm tri thức cũ theo từ khóa.
    - **Cách dùng**: Trước khi trả lời về một vấn đề mà Agent nghi ngờ đã được thảo luận trong quá khứ.

### 1.2 Tóm Tắt & Phân Tích (Advanced Summarizer)
Không chỉ tóm tắt văn bản, mà còn phân tích cấu trúc cuộc gọi/chat.
- **`summarize_chat(room_id, limit)`**:
    - **Dữ liệu trích xuất**:
        - `summary`: Nội dung chính.
        - `conversation_flow`: Luồng diễn biến (Ai đề xuất -> Ai phản biện -> Kết quả).
        - `links_found`: Các URL xuất hiện trong phiên chat.
        - `files_found`: Các metadata về tệp đính kèm.
    - **Redis Source**: `chat:room:messages:{roomId}`.

### 1.3 Quản Lý Lịch Trình (Contextual Scheduler)
Kết hợp dữ liệu DB cứng và ngữ cảnh chat mềm.
- **`get_schedule(date_str, query, room_id)`**:
    - **Tính năng đặc biệt**: Tự động quét thêm 50 tin nhắn chat gần nhất để tìm các lịch hẹn chưa được lưu chính thức (`recent_discussions_context`).
- **`add_event(name, time_str, location, description)`**:
    - **Chức năng**: Thêm lịch mới bằng ngôn ngữ tự nhiên.

### 1.4 Đọc Website (Deep Web Explorer)
Cho phép Agent thực sự hiểu nội dung bên sau các liên kết.
- **`read_link(url)`**:
    - **Chức năng**: Truy cập URL, lọc quảng cáo/rác và lấy Markdown nội dung chính (tối đa 3000 ký tự).

---

## PHẦN 2: HƯỚNG DẪN TÍCH HỢP CHO NGƯỜI LÀM AGENT (HANDOVER)

Để Agent hoạt động thông minh, người lập trình Prompt cần hướng AI tuân thủ các quy tắc sau:

### 2.1 Prompt Kỹ Thuật (Prompt Engineering Tips)
- **Zero-Guessing**: Nhắc AI: *"Đừng bao giờ đoán nội dung Link hay thông tin cá nhân. Hãy luôn gọi `read_link` hoặc `get_memories` để đảm bảo độ tin cậy."*
- **Context Pairing**: Khuyến khích AI gọi `get_schedule` kèm theo `room_id` để có được cái nhìn toàn cảnh về cả lịch chốt và lịch đang thảo luận.

### 2.2 Quy trình xử lý đa bước (Multi-step Flow)
Khi nhận yêu cầu tóm tắt, Agent nên thực hiện:
1. Gọi `summarize_chat` để lấy danh sách link/file.
2. Nếu có link tài liệu quan trọng, chủ động đề xuất: *"Tôi thấy có link tài liệu X, bạn có muốn tôi đọc và tóm tắt kỹ hơn không?"*.

---

## PHẦN 3: LỘ TRÌNH PHÁT TRIỂN TƯƠNG LAI (FUTURE ROADMAP)

Đây là các bộ Tool tiếp theo cần được xây dựng để hoàn thiện sản phẩm.

### Giai Đoạn 3: Hệ thống Vinh danh & Tương tác (Gamification)
- **`get_rankings`**: Bảng xếp hạng thành viên tích cực dựa trên Redis Sorted Set.
- **`award_points`**: Tự động tính điểm cho những người đóng góp (được react nhiều).
- **Mục tiêu**: Tạo không khí sôi nổi cho nhóm chat.

### Giai Đoạn 4: Trợ lý Chủ động (Proactive Assistant)
- **`manage_reminders`**: Đặt lời nhắc cá nhân (nhỏ hơn lịch họp).
- **Active Worker**: Một logic chạy ngầm để Bot nhắn tin nhắc deadline: *"Hết hạn rồi nhé @Minh ơi!"*.

### Giai Đoạn 5: Trí tuệ Tài liệu (Document Intelligence)
- **`ocr_image`**: Sử dụng Gemini Vision để đọc chữ trong ảnh (thời khóa biểu, thông báo).
- **`parse_pdf`**: Đọc hiểu sâu các file PDF phức tạp.

---

## PHẦN 4: HƯỚNG DẪN TRÌNH BÀY (RETAIL LOG)

Toàn bộ kết quả từ Tool trả về đều chuẩn hóa JSON:
- `status`: "success" hoặc "error".
- `data`: Chứa kết quả logic.
- `message`: Câu thông báo thân thiện (nếu có).

---

