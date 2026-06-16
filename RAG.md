# PDF RAG — Tài liệu kỹ thuật

Mô tả kiến trúc và luồng xử lý RAG (Retrieval-Augmented Generation) trong hệ thống.

---

## Tổng quan kiến trúc

Hệ thống có hai lớp xử lý PDF tách biệt:

| Lớp | Mục đích | Khi nào dùng |
|---|---|---|
| **Full-text** | Đưa toàn bộ PDF vào context LLM | Chat trực tiếp với một PDF cụ thể |
| **RAG (knowledge base)** | Chunk → embed → Qdrant → hybrid search | Hỏi về nhiều PDF, hỏi lại sau khi đã upload |

Cả hai lớp song song tồn tại. Khi PDF được gửi qua `chat_with_pdf`, nó **đồng thời** được xử lý theo cả hai lớp.

---

## Các điểm vào (Entry Points)

### 1. `POST /api/v1/chat_with_pdf`

PDF bắt buộc, query tùy chọn.

```
┌─────────────────────────────────────────────────────────┐
│  chat_with_pdf                                          │
│                                                         │
│  file = PDF (bắt buộc)                                  │
│  query = "" (mặc định) hoặc có nội dung                 │
└────────────────┬────────────────────────────────────────┘
                 │
        ┌────────┴──────────┐
        │                   │
   query rỗng          query có nội dung
        │                   │
        ▼                   ▼
   index_pdf()       index_pdf()  ← auto-index (idempotent)
        │                   │
        │             pdf_to_markdown()
        │             + chat history
        │                   │
        ▼                   ▼
  "Đã thêm abc.pdf   final_response_node(LLM)
   vào knowledge          │
   base."             câu trả lời
```

**Nhánh query rỗng:** Chỉ index vào Qdrant, không gọi LLM. Trả về thông báo `'Đã thêm "abc.pdf" vào knowledge base.'` để hiển thị vào chat.

**Nhánh query có nội dung:** Auto-index vào Qdrant (idempotent — gửi lại cùng file không tạo bản sao), sau đó xử lý full-text: toàn bộ nội dung PDF + lịch sử Redis → LLM → trả lời.

---

### 2. `POST /api/v1/index_pdf`

Chỉ index, không chat, không LLM. Dùng để build knowledge base hàng loạt cho room trước khi bắt đầu học.

```
file (PDF) + conversation_id
        │
        ▼
   index_pdf()
        │
        ▼
{ pdf_name, chunks_indexed, conversation_id }
```

---

### 3. `POST /api/v1/chat` (regular chat)

Không có PDF. Orchestrator quyết định có gọi `rag_search` không dựa trên nội dung câu hỏi.

```
query (không có PDF)
        │
        ▼
  orchestrator
        │
   hỏi về tài liệu        câu hỏi thông thường
   lớp học / slides?       hoặc cần tool khác?
        │                        │
        ▼                        ▼
  rag_search(query,        tool khác hoặc
  conversation_id)         direct_response
        │
        ▼
  hybrid_search()
        │
        ▼
  chunks → LLM → trả lời
```

Orchestrator nhận biết cần gọi `rag_search` khi câu hỏi liên quan đến: nội dung bài học, tài liệu đã chia sẻ, slides, đề cương, kiến thức chuyên ngành của lớp.

---

## Phase 1: Indexing

**Hàm:** `index_pdf(pdf_path, pdf_name, conversation_id)` trong `src/pdf_rag.py`

### Bước 1 — Chuyển PDF sang text

```
pdf_path → pdf_to_markdown() → plain text (Markdown)
```

### Bước 2 — Chunking

```
text → _chunk_text() → [chunk_0, chunk_1, chunk_2, ...]
```

| Hằng số | Giá trị | Ghi chú |
|---|---|---|
| `_CHUNK_SIZE` | 1000 ký tự | Độ dài tối đa mỗi chunk |
| `_CHUNK_OVERLAP` | 0 | Không cần — neighbor expansion xử lý ranh giới |

Chiến lược cắt: ưu tiên ranh giới ngữ nghĩa `\n\n` → `\n` → `.` → `!` → `?` trước khi cắt cứng.

### Bước 3 — Embedding song song (batch 32)

Mỗi chunk được embed theo **hai cách đồng thời**:

| | Dense | Sparse |
|---|---|---|
| **Model** | `text-embedding-3-small` (OpenAI) | `Qdrant/bm25` (fastembed) |
| **Output** | vector 1536 chiều | sparse vector (token indices + BM25 weights) |
| **Distance** | Cosine | Dot product |

### Bước 4 — Upsert vào Qdrant

Collection: `pdf_chunks_v2` (named vectors — dense + sparse).

```python
PointStruct(
    id     = UUID_v5(f"{conversation_id}::{pdf_name}::{chunk_index}"),
    vector = {
        "dense":  [...],                          # 1536 chiều
        "sparse": SparseVector(indices, values),  # BM25
    },
    payload = {
        "conversation_id": "...",   # filter khi search
        "pdf_name":        "...",   # dùng khi fetch neighbors
        "chunk_index":     42,      # thứ tự trong file, dùng cho neighbor expansion
        "chunk_text":      "...",   # nội dung trả về cho LLM
    }
)
```

**Idempotent:** UUID v5 từ `(conversation_id, pdf_name, chunk_index)` → gửi lại cùng file = upsert, không tạo bản sao.

---

## Phase 2: Retrieval — Hybrid Search

**Hàm:** `hybrid_search(query, conversation_id, top_k=5)` trong `src/pdf_rag.py`

Toàn bộ tìm kiếm được filter theo `conversation_id` — không lẫn dữ liệu giữa các conversation/room.

### 2a. Tìm kiếm song song (Dense + BM25)

```
query
  ├──► OpenAI embed  ──► Qdrant cosine search ──► top 15 hits + cosine score
  └──► fastembed BM25 ─► Qdrant dot product   ──► top 15 hits + BM25 score
```

Cả hai phía dùng `client.search()` với named vectors. Qdrant trả về score thực sự cho từng phía.

### 2b. RRF Merge

**Công thức** (Cormack et al., 2009):

```
RRF_score(chunk) = 1 / (60 + rank_dense) + 1 / (60 + rank_sparse)
```

Chunk xuất hiện ở cả hai phía được cộng điểm từ hai số hạng → được ưu tiên hơn chunk chỉ có một phía. `k=60` làm phẳng sự chênh lệch giữa các rank (rank 1 và rank 10 chỉ khác ~13%).

Ví dụ:
```
Chunk A  rank_dense=0, rank_sparse=2  →  1/60 + 1/62  = 0.0328  ← cao nhất
Chunk B  rank_dense=1, chỉ dense      →  1/61 + 0     = 0.0164
Chunk C  rank_sparse=0, chỉ BM25      →  0    + 1/60  = 0.0167
```

Lấy top-k ID theo RRF score.

### 2c. Neighbor Expansion

Thay vì trả về chunk đơn lẻ (~1000 ký tự), mỗi chunk được mở rộng sang các chunk lân cận trong cùng PDF.

```
chunk N (retrieved)
    │
    └──► fetch chunk_index ∈ {N-3, N-2, N-1, N, N+1, N+2, N+3}
         từ cùng pdf_name + conversation_id (1 lần scroll với MatchAny)
```

**Merge overlapping windows:** Nếu hai chunk retrieved có cửa sổ chồng nhau → gộp thành một đoạn liên tục, tránh text trùng lặp trong context.

```
top-k: chunk 5 và chunk 7 (cùng PDF)
  window(5) = {2,3,4,5,6,7,8}
  window(7) = {4,5,6,7,8,9,10}
  union     = {2,3,4,5,6,7,8,9,10}  →  1 đoạn liên tục
```

**Context mỗi window:** 7 chunk × 1000 ký tự ≈ 7000 ký tự. Trên thực tế ít hơn do merge và chunk biên.

---

## Phase 3: Generate

Chunks (đã expand) được nối và đưa vào state agent:

```python
# Qua tool rag_search (luồng /chat)
tool_result = "\n\n---\n\n".join(chunks)

# Qua chat_with_pdf (full-text, query có nội dung)
tool_content = f"[Nội dung PDF]\n{full_text}\n\n[Lịch sử trò chuyện]\n{chat_history}"
```

LLM (`final_response_node` hoặc `direct_response_node`) nhận context và tổng hợp câu trả lời.

---

## Bảng tóm tắt luồng

| Tình huống | Endpoint | Indexing | LLM | Trả về |
|---|---|---|---|---|
| Upload PDF, có câu hỏi | `chat_with_pdf` | ✅ auto-index | ✅ full-text | Câu trả lời |
| Upload PDF, không câu hỏi | `chat_with_pdf` | ✅ | ❌ | `"Đã thêm abc.pdf vào knowledge base."` |
| Build knowledge base | `index_pdf` | ✅ | ❌ | `{chunks_indexed, pdf_name}` |
| Hỏi về tài liệu cũ | `chat` | ❌ | ✅ RAG | Câu trả lời từ hybrid search |
| Chat thông thường | `chat` | ❌ | ✅ | Câu trả lời |

---

## Cấu hình

### Hằng số trong `src/pdf_rag.py`

| Hằng số | Mặc định | Điều chỉnh khi |
|---|---|---|
| `_CHUNK_SIZE` | 1000 ký tự | Tài liệu dài, câu phức tạp → tăng 1200–1500; slide, FAQ → giảm 400–600 |
| `_NEIGHBOR_WINDOW` | 3 | Muốn nhiều context hơn → tăng; tiết kiệm token → giảm |
| `_RRF_K` | 60 | Hiếm khi cần đổi |
| `_EMBED_BATCH` | 32 | Giảm nếu timeout OpenAI API |
| `top_k` | 5 | Tham số runtime của `hybrid_search()` |

### Biến môi trường

```env
OPENAI_API_KEY=sk-...     # dense embedding (text-embedding-3-small)
QDRANT_URL=https://...    # Qdrant Cloud endpoint
QDRANT_API_KEY=eyJ...     # Qdrant API key
```

### Lưu ý deploy

- `fastembed` tự download model `Qdrant/bm25` lần đầu khởi động. Môi trường không có internet cần pre-cache.
- Collection `pdf_chunks` (schema cũ) không tương thích với `pdf_chunks_v2` — xóa thủ công trên Qdrant dashboard nếu cần dọn dẹp.

---

## Giới hạn hiện tại

| Vấn đề | Mô tả |
|---|---|
| Index đồng bộ (blocking) | `index_pdf` chạy trong request thread. PDF lớn (>50 trang) có thể gây timeout — nên chuyển sang `BackgroundTasks`. |
| BM25 IDF cố định | `Qdrant/bm25` dùng IDF pre-computed từ corpus ngoài, không tính lại trên collection thực tế. Thuật ngữ chuyên ngành rất hiếm có thể bị underweight. |
| Không có endpoint xóa | Chưa có API xóa PDF đã index. Chunk cũ tồn tại trong Qdrant cho đến khi xóa thủ công. |
| Tiếng Việt BM25 | `Qdrant/bm25` train chủ yếu trên corpus tiếng Anh. Tiếng Việt hoạt động ở mức cơ bản (Latin script với dấu), không có stemming hay tách từ ghép. |
