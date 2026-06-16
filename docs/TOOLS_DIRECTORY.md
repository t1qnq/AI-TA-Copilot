# 📕 Đại Từ Điển Công Cụ AI Agent (Ultimate Tools Reference)

Tài liệu này là "Source of Truth" cho toàn bộ hệ thống công cụ của Agent, cung cấp đặc tả kỹ thuật đầy đủ để lập trình viên và AI có thể phối hợp nhịp nhàng.

---

## 1. Module: Điều phối & Thư ký (Facilitator)
*Mục đích: Duy trì nhịp độ làm việc và ghi chép cho nhóm.*

| Tool | Mô tả | Tham số |
| :--- | :--- | :--- |
| `summarize_chat` | Tóm tắt & trích xuất dữ liệu | `room_id`, `limit`, `auto_save` |
| `save_decision` | Ghi nhật ký quyết định | `room_id`, `content`, `confirmed_by` |
| `save_task` | Giao việc & Deadline | `room_id`, `task`, `assignee`, `deadline` |
| `update_task` | Cập nhật trạng thái Task | `room_id`, `task_index`, `status` |
| `get_room_board` | Bảng tin tổng hợp | `room_id`, `limit` |
| `get_top_contributors` | Vinh danh thành viên | `room_id` |

### Chi tiết:
- **`summarize_chat`**: Sử dụng LLM để nhận diện các mẫu ngôn ngữ chốt vấn đề. 
    - Nếu `auto_save=True`: Agent tự động gọi các hàm lưu trữ.
    - Điểm thưởng: +2 (Decision), +3 (Task Assignment).
- **`save_decision`**: Lưu vào `room:decisions:{roomId}`. 
    - `confirmed_by`: Danh sách tên (ví dụ: `["Hùng", "Lan"]`).
- **`update_task`**: Đánh dấu hoàn thành (`done`) hoặc hủy bỏ. Nếu là `done`, người nhận việc sẽ được thưởng +5 điểm.

---

## 2. Module: Lịch trình & Sự kiện (Scheduler)
*Mục đích: Quản lý thời gian biểu chung của phòng và nhắc nhở cá nhân.*

| Tool | Mô tả | Tham số |
| :--- | :--- | :--- |
| `get_schedule` | Tra cứu lịch trình | `query`, `date_str`, `room_id`, `limit` |
| `add_event` | Tạo sự kiện nhóm | `name`, `time_str`, `description`, `location`, `room_id` |
| `update_event` | Sửa sự kiện | `event_id`, `name`, `time_str`, `description`, `location` |
| `delete_event` | Xóa sự kiện | `event_id` |
| `add_reminder` | Nhắc nhở cá nhân | `content`, `time_str` |
| `get_reminders` | Danh sách nhắc nhở | `limit` |

### Chi tiết:
- **`get_schedule`**: Tìm kiếm sự kiện theo thời gian hoặc từ khóa. Kết hợp NLP để hiểu `date_str` như "sáng mai", "cuối tuần này".
- **`add_event`**: Tự động đánh chỉ số vào `evt:index` để hỗ trợ tìm kiếm theo dải thời gian (Time-range query).

---

## 3. Module: Bộ nhớ & Tri thức (Memory)
*Mục đích: Lưu trữ các "Fact" (sự thật) để phục vụ cá nhân hóa.*

| Tool | Mô tả | Tham số |
| :--- | :--- | :--- |
| `save_memory` | Ghi nhớ thông tin | `content`, `category` |
| `get_memories` | Truy xuất bộ nhớ | `query`, `limit` |

### Chi tiết:
- **Category**:
    - `personal`: Thông tin về sở thích, tính cách người dùng.
    - `work`: Quy trình làm việc, dự án.
    - `taboo`: Những điều người dùng ghét (Ví dụ: "Không bao giờ dùng Azure").

---

## 4. Module: Trí tuệ Web (Web Intelligence)
*Mục đích: Thu thập dữ liệu từ Internet.*

| Tool | Mô tả | Tham số |
| :--- | :--- | :--- |
| `search_web` | Tìm kiếm Google | `query` |
| `read_link` | Đọc nội dung bài viết | `url` |

### Chi tiết:
- **`search_web`**: Trả về danh sách các snippets (đoạn trích) phù hợp nhất với câu hỏi.
- **`read_link`**: Trích xuất nội dung văn bản chính, loại bỏ quảng cáo/header/footer để AI xử lý tối ưu.

---

## 5. Module: Cấu trúc Không gian (Space & Room)
*Mục đích: Quản lý hạ tầng chat.*

| Tool | Mô tả | Tham số |
| :--- | :--- | :--- |
| `create_space` | Tạo Không gian | `name`, `description` |
| `create_room` | Tạo Phòng chat | `room_name`, `space_name` |

---

## 6. Module: Hạ tầng & Trạng thái (Presence)
*Mục đích: Kiểm tra sức khỏe hệ thống và người dùng.*

| Tool | Mô tả | Tham số |
| :--- | :--- | :--- |
| `get_active_members` | Xem ai đang online | `room_id` |

### Chi tiết:
- **`get_active_members`**: Kết hợp dữ liệu từ `room:members` (danh sách thành viên) và `user:status` (trạng thái online thực tế) để báo cáo.

---

## 🛠 Đặc tả Tham số Kỹ thuật (Technical Specs)

- **Định dạng thời gian (`time_str`, `date_str`)**: Luôn ưu tiên dùng tiếng Việt tự nhiên (Ví dụ: "15h chiều mai", "Thứ Hai tuần tới"). Agent sẽ tự xử lý thông qua `dateparser`.
- **ID**: Tất cả ID (`event_id`, `room_id`) đều là định dạng string duy nhất.
- **Redis Storage**:
    - `evt:index`, `rem:index`, `mem:index`: Các dải chỉ số để tìm kiếm nhanh.
    - `room:decisions`, `room:tasks`: Danh sách (List) lưu trữ theo trình tự thời gian.

---
*Bản cập nhật chi tiết ngày 21/04/2026 - Đã bao gồm toàn bộ tham số tool.*
