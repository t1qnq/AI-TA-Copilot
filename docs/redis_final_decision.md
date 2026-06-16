# Quyết định Cuối cùng: Chiến lược Dữ liệu Redis
> **Trạng thái:** ✅ CHỐT | **Ngày:** 24/04/2026

---

## Bối cảnh

Trong quá trình phát triển MVP, nhóm đã brainstorm 2 phương án xử lý dữ liệu:

| # | Phương án | Tài liệu |
|:--|:--|:--|
| A | Redis-to-JSON Auto Sync (Cache cục bộ bằng file JSON) | [redis_to_json_sync_plan.md](file:///c:/Users/Admin/Documents/Vin/A20-App-092/docs/redis_to_json_sync_plan.md) |
| B | Giữ nguyên Redis làm nguồn duy nhất (Keep it Simple) | [redis_json_sync_critique.md](file:///c:/Users/Admin/Documents/Vin/A20-App-092/docs/redis_json_sync_critique.md) |

Sau khi phân tích, đánh giá và phản biện cả 2 phương án, quyết định cuối cùng như sau:

---

## Quyết định: Chọn Phương án B — Redis là Nguồn Duy nhất

### Nguyên tắc cốt lõi
> **"Đọc từ Redis, Ghi lên Redis, Không cache ra file."**

### Lý do chốt

1. **Redis đã đủ nhanh cho MVP.** Redis là In-Memory Database, latency chỉ ~10-50ms/request. Trong khi đó, LLM (Gemini) mất 2-5 giây để xử lý. Tối ưu vài chục ms ở tầng DB là vô nghĩa khi nút thắt thật sự nằm ở tầng AI.

2. **Tránh nợ kỹ thuật (Technical Debt).** Phương án A yêu cầu viết thêm Delta Sync, File Locking, Pruning — tăng ~2.5 giờ code nhưng tạo ra rủi ro về Race Condition, Inconsistent Data, và phá vỡ khả năng Scale ngang.

3. **Đơn giản = Ít bug.** Mỗi dòng code phức tạp thêm vào là một cơ hội để bug xuất hiện. Ở giai đoạn MVP, ưu tiên số 1 là **chạy đúng**, không phải **chạy nhanh nhất**.

---

## Kiến trúc Redis Chính thức (Final Architecture)

```
┌──────────────┐     POST /chat      ┌──────────────┐
│   Frontend   │ ──────────────────> │  Python API  │
│   (Node.js)  │                     │  (FastAPI)   │
└──────────────┘                     └──────┬───────┘
                                            │
                                    graph.invoke(state)
                                            │
                                    ┌───────▼───────┐
                                    │   LangGraph   │
                                    │  Agent Loop   │
                                    └───────┬───────┘
                                            │
                               Tool gọi redis_client.*
                                            │
                                    ┌───────▼───────┐
                                    │     Redis     │
                                    │  (Railway)    │
                                    │  Source of    │
                                    │    Truth      │
                                    └───────────────┘
```

### Các hàm Redis đã sẵn sàng (đã test PASS)

| Nhóm | Hàm | Mô tả |
|:--|:--|:--|
| **Chat** | `get_active_conversations()` | Liệt kê phòng đang hoạt động |
| | `get_chat_history(room_id, limit)` | Lấy N tin nhắn gần nhất |
| | `get_room_messages(room_id, limit)` | Lấy tin nhắn phòng |
| | `get_dm_messages(dm_id, limit)` | Lấy tin nhắn DM |
| **Facilitator** | `save_decision(room_id, data)` | Lưu quyết định |
| | `list_decisions(room_id, limit)` | Liệt kê quyết định |
| | `save_task(room_id, data)` | Lưu công việc |
| | `list_tasks(room_id, status, limit)` | Liệt kê công việc |
| | `update_task_status(room_id, idx, status)` | Cập nhật trạng thái task |
| **Gamification** | `add_reward(room_id, user, points)` | Cộng điểm thưởng |
| | `get_leaderboard(room_id, top_n)` | Bảng xếp hạng |
| **Scheduler** | `save_event(data)` / `list_events()` | Quản lý sự kiện |
| | `delete_event(event_id)` | Xóa sự kiện |
| | `save_reminder(data)` / `list_reminders()` | Quản lý nhắc nhở |
| **Memory** | `save_memory(data)` / `list_memories(query)` | Bộ nhớ dài hạn |
| | `delete_memory(memory_id)` | Xóa memory |

---

## Phương án Dự phòng (Nếu cần tối ưu sau MVP)

Nếu trong tương lai Redis Cloud trở thành bottleneck thực sự (ví dụ: hàng nghìn user đồng thời), chúng ta sẽ áp dụng **In-Memory Caching** bằng Python thay vì cache ra file:

```python
from cachetools import TTLCache

# Cache tối đa 100 phòng, mỗi bản cache sống 30 giây
_room_cache = TTLCache(maxsize=100, ttl=30)

def get_messages_cached(room_id, limit=100):
    key = f"{room_id}:{limit}"
    if key not in _room_cache:
        _room_cache[key] = redis_client.get_chat_history(room_id, limit)
    return _room_cache[key]
```

> Giải pháp này chỉ cần ~5 dòng code, không tạo file, không cần File Locking, và tự động hết hạn (TTL) nên dữ liệu luôn tươi mới.

---

## Trạng thái các file liên quan

| File | Trạng thái |
|:--|:--|
| `docs/redis_to_json_sync_plan.md` | ❌ **HỦY BỎ** — Không triển khai |
| `docs/redis_json_sync_critique.md` | 📝 Lưu trữ để tham khảo |
| `docs/redis_final_decision.md` | ✅ **TÀI LIỆU CHÍNH THỨC** |
