# Hướng Dẫn Sử Dụng API Chat — Study Group Assistant

Tài liệu này hướng dẫn cách gọi endpoint chat chính của Study Group Assistant API.

---

## 1. Tổng quan

| | |
|---|---|
| **Base URL** | `http://localhost:8000` (mặc định) |
| **Endpoint** | `POST /api/v1/chat` |
| **Content-Type** | `application/json` |
| **CORS** | Cho phép tất cả origins (`*`) |

API nhận một câu hỏi/yêu cầu từ ngưới dùng, phân loại ý định, gọi tool nếu cần, rồi trả về câu trả lờ tự nhiên.

---

## 2. Khởi động Server

```bash
uvicorn src.api:app --host 0.0.0.0 --port 8000 --reload
```

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 3. Endpoint `POST /api/v1/chat`

### 3.1 Request Body

```json
{
  "conversation_id": "98996225-512c-4491-96a2-bc71552328ca",
  "sender_id": "@Hoang",
  "query": "Tóm tắt cuộc trò chuyện hôm nay"
}
```

| Field | Type | Bắt buộc | Mô tả |
|---|---|---|---|
| `conversation_id` | `string` | ✅ | ID cuộc hội thoại (dùng để xác định phòng/DM khi tra cứu lịch sử) |
| `sender_id` | `string` | ✅ | ID hoặc tên ngưới gửi. Có thể là UUID (`user-abc-123`) hoặc username (`@Hoang`) |
| `query` | `string` | ✅ | Câu hỏi hoặc yêu cầu gửi đến Agent |

> **Lưu ý `sender_id`**: API chỉ nhận **1 string duy nhất**. Bạn có thể truyền user ID hoặc username — tùy hệ thống của bạn. Agent dùng `sender_id` để log và đưa vào prompt LLM, không dùng để query DB.

### 3.2 Response Body (200 OK)

```json
{
  "answer": "Cuộc trò chuyện hôm nay tập trung vào Transformer và self-attention. Cả nhóm đã thống nhất focus tuần này vào attention mechanism...",
  "processing_time": "1.23s",
  "conversation_id": "98996225-512c-4491-96a2-bc71552328ca",
  "sender_id": "@Hoang"
}
```

| Field | Type | Mô tả |
|---|---|---|
| `answer` | `string` | Câu trả lờ từ Agent (đã được tổng hợp từ LLM) |
| `processing_time` | `string` | Thờ gian xử lý, dạng `"1.23s"` |
| `conversation_id` | `string` | Echo lại từ request |
| `sender_id` | `string` | Echo lại từ request |

---

## 4. Ví dụ sử dụng với `curl`

### 4.1 Hỏi kiến thức — Agent trả lờ trực tiếp

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "conversation_id": "conv_001",
    "sender_id": "@Minh",
    "query": "Self-attention trong Transformer hoạt động như thế nào?"
  }'
```

**Kết quả mong đợi**:
```json
{
  "answer": "Self-attention là cơ chế giúp model nhìn vào tất cả các từ trong câu cùng lúc để tạo representation...",
  "processing_time": "0.85s",
  "conversation_id": "conv_001",
  "sender_id": "@Minh"
}
```

> Agent phân loại query này là `"respond"` → trả lờ trực tiếp bằng LLM, không gọi tool.

---

### 4.2 Tóm tắt cuộc trò chuyện — Agent gọi tool

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "conversation_id": "room_a20",
    "sender_id": "@Hoang",
    "query": "Tóm tắt cuộc trò chuyện hôm nay"
  }'
```

**Kết quả mong đợi**:
```json
{
  "answer": "📋 Tóm tắt cuộc trò chuyện trong room_a20:\n\n1. **Chủ đề**: Transformer & Self-attention\n2. **Quyết định**: Focus tuần này vào attention mechanism và positional encoding\n3. **Task**: ...",
  "processing_time": "2.45s",
  "conversation_id": "room_a20",
  "sender_id": "@Hoang"
}
```

> Agent phân loại query này là `"summary"` → gọi tool `summarize_chat` để lấy lịch sử chat từ Redis, rồi tổng hợp câu trả lờ.

---

### 4.3 Tra cứu lịch trình

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "conversation_id": "conv_001",
    "sender_id": "@Linh",
    "query": "Lịch họp tuần này của nhóm là khi nào?"
  }'
```

> Agent sẽ gọi tool `get_schedule` để tra cứu sự kiện từ Redis.

---

### 4.4 Ghi nhớ thông tin

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "conversation_id": "conv_001",
    "sender_id": "@Hoang",
    "query": "Nhớ rằng tôi thích học buổi tối"
  }'
```

> Agent sẽ gọi tool `save_memory` để lưu thông tin vào Redis.

---

## 5. Xử lý lỗi

### 5.1 422 Unprocessable Entity — Tham số không hợp lệ

```json
{
  "error": "Unprocessable Entity",
  "detail": "conversation_id không được để trống.",
  "request_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
}
```

**Nguyên nhân**: Thiếu field bắt buộc, hoặc gửi string rỗng.

### 5.2 500 Internal Server Error

```json
{
  "error": "Internal Server Error",
  "detail": "Lỗi xử lý nội bộ. Vui lòng thử lại.",
  "request_id": "b2c3d4e5-f6a7-8901-bcde-f12345678901"
}
```

**Nguyên nhân**: Lỗi từ LLM, Redis, hoặc tool execution.

### 5.3 Bảng mã lỗi

| Status | Ý nghĩa | Cách xử lý |
|---|---|---|
| `200` | Thành công | Đọc `answer` |
| `422` | Validation error | Kiểm tra request body, đảm bảo 3 field đều có giá trị |
| `500` | Lỗi nội bộ | Thử lại sau. Nếu lặp lại, kiểm tra log server |
| `503` | Service unavailable | Server đang quá tải hoặc Redis/LLM không khả dụng |

---

## 6. Luồng xử lý bên trong (tóm tắt)

```
Request → RouterNode (phân loại)
    ├── "respond" → LLMResponseNode → trả lờ trực tiếp
    └── "summary" → OrchestratorNode → gọi Tool(s) → FinalResponseNode
```

Các tool Agent có thể tự động gọi:

| Tool | Khi nào dùng |
|---|---|
| `summarize_chat` | Tóm tắt lịch sử chat, trích xuất quyết định & task |
| `get_schedule` | Tra cứu lịch họp/sự kiện |
| `add_event` | Thêm sự kiện mới |
| `save_memory` | Ghi nhớ thông tin |
| `get_memories` | Tìm lại thông tin đã lưu |
| `read_link` | Đọc nội dung từ URL |

---

## 7. Lưu ý quan trọng

1. **`sender_id`**: Có thể là bất kỳ string nào — UUID, username (`@Ten`), email... Miễn là không rỗng.

2. **`conversation_id`**: Khi muốn tóm tắt chat, `conversation_id` trong request sẽ được truyền vào tool `summarize_chat` để xác định lấy tin nhắn từ phòng/DM nào.

3. **Header `X-Request-ID`**: Mỗi response đều có header này. Dùng để trace log khi cần debug.

4. **Timeout**: Request có thể mất 1–5 giây tùy độ phức tạp của query và số tool được gọi.

5. **Ngôn ngữ**: Agent mặc định trả lờ bằng tiếng Việt. Nếu `query` bằng ngôn ngữ khác, Agent sẽ tự điều chỉnh.
