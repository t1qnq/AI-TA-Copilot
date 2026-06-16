# Đặc tả Công thức At-Risk Score (Giai đoạn MVP)

Tài liệu này định nghĩa công thức tính điểm rủi ro học viên và các yêu cầu về dữ liệu đầu vào/đầu ra hiện đang áp dụng trong hệ thống.

---

## 1. Công thức Tính điểm (Scoring Formula)

Hệ thống tính điểm rủi ro thô (`Raw Score`) dựa trên 3 thành phần chính:

**`Raw Score = Absence_Points + Stuck_Points + Manual_Adjustment`**

### Chi tiết các thành phần:
1.  **Absence (Vắng mặt)**:
    - Nếu `hours_offline >= 72h`: **+5 điểm**
    - Nếu `48h <= hours_offline < 72h`: **+3 điểm**
2.  **Stuck (Bế tắc)**:
    - Nếu phát hiện từ khóa bế tắc trong tin nhắn 24h qua: **+3 điểm**
3.  **Manual Adjustment (Điều chỉnh thủ công)**:
    - Mỗi hành động can thiệp trước đó của TA (Log): **+2 điểm/lần** (Nhằm theo dõi các ca tái phát).

---

## 2. Yêu cầu Đầu vào (Input Requirements)

Để công thức trên hoạt động, hệ thống cần các trường dữ liệu sau từ Database/API:

| Trường dữ liệu | Kiểu dữ liệu | Mô tả |
| :--- | :--- | :--- |
| `profiles.last_seen` | `Timestamp (ISO)` | Thời điểm cuối cùng học viên hoạt động. |
| `messages.content` | `String` | Nội dung các tin nhắn trong vòng 24h qua. |
| `messages.space_id` | `UUID` | ID lớp học để lọc phạm vi tin nhắn. |
| `ta_action_logs` | `Array` | Danh sách các hành động TA đã xử lý cho học viên này. |

---

## 3. Đặc tả Đầu ra (Output Requirements)

Kết quả tính toán được trả về Frontend và phân loại theo quy tắc sau:

### A. Phân cấp Rủi ro (Risk Levels)
| Cấp độ | Điều kiện | Hiển thị (Color) |
| :--- | :--- | :--- |
| **CRITICAL** | `Score >= 7` HOẶC (`Score >= 5` VÀ có 2+ tín hiệu) | Đỏ 🔴 |
| **HIGH** | `Score >= 5` VÀ chỉ có 1 tín hiệu duy nhất | Cam 🟠 |
| **WARNING** | `2 <= Score < 5` | Vàng 🟡 |
| **NORMAL** | `Score < 2` | Ẩn/Xanh 🟢 |

### B. Cấu trúc Payload trả về:
```json
{
  "student_id": "UUID",
  "final_score": 8,
  "level": "critical",
  "signals": [
    "Vắng mặt > 72h",
    "Bế tắc/Cầu cứu"
  ],
  "last_meaningful_seen": "2026-05-08T...",
  "is_processed": false // Trạng thái xử lý tạm thời (localStorage)
}
```

---
*Ghi chú: Điểm số sẽ được Reset và tính toán lại từ đầu mỗi khi dữ liệu được làm mới (Refresh-on-demand).*
