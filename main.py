from dotenv import load_dotenv
load_dotenv()

import json

import gradio as gr

from src.redis_client import redis_client
from src.core import final_answer


def _gradio_chat(conversation_id: str, sender_id: str, query: str) -> tuple[str, str]:
    """Wrapper cho Gradio: bắt ValueError thành thông báo thân thiện."""
    try:
        return final_answer(conversation_id, sender_id, query)
    except ValueError as e:
        return str(e), ""
    except Exception as e:
        return f"Lỗi: {e}", ""


# ── Seed helper (dùng để nạp dữ liệu thử nghiệm) ────────────────────────────

SAMPLE_MESSAGES = json.dumps(
    [
        {
            "roomId": "room_a20",
            "senderName": "@Hoang",
            "timestamp": "2024-06-01T09:00:00Z",
            "content": "Hôm nay mình học về Transformer nhé?",
        },
        {
            "roomId": "room_a20",
            "senderName": "@Linh",
            "timestamp": "2024-06-01T09:01:00Z",
            "content": "Ok, mình đồng ý. Self-attention là phần quan trọng nhất.",
        },
        {
            "roomId": "room_a20",
            "senderName": "@Minh",
            "timestamp": "2024-06-01T09:05:00Z",
            "content": "Chốt: tuần này focus vào attention mechanism và positional encoding.",
        },
    ],
    indent=2,
    ensure_ascii=False,
)


def load_messages(room_id: str, json_text: str) -> str:
    if not room_id.strip():
        return "Vui lòng nhập room_id."
    try:
        messages = json.loads(json_text)
    except json.JSONDecodeError as e:
        return f"JSON không hợp lệ: {e}"
    if not isinstance(messages, list):
        return "JSON phải là một mảng [...] các tin nhắn."

    for msg in messages:
        msg.setdefault("roomId", room_id)

    ok = redis_client.save_room_messages(room_id, messages)
    return f"Đã nạp {len(messages)} tin nhắn vào room '{room_id}'." if ok else "Lưu vào storage thất bại."


# ── Gradio UI ─────────────────────────────────────────────────────────────────

with gr.Blocks(title="Study Group Assistant") as demo:
    gr.Markdown("## Study Group Assistant")

    with gr.Tabs():
        with gr.Tab("Agent"):
            gr.Markdown("Nhập thông tin hội thoại và câu hỏi để Agent xử lý.")
            with gr.Row():
                conv_id = gr.Textbox(
                    label="conversation_id",
                    placeholder="98996225-512c-4491-96a2-bc71552328ca",
                )
                sender = gr.Textbox(
                    label="sender_id",
                    placeholder="user-uuid hoặc @TenNguoiDung",
                    value="@Hoang",
                )
            query_box = gr.Textbox(
                label="Câu hỏi",
                lines=3,
                placeholder="Tóm tắt cuộc trò chuyện trong hội thoại này...",
            )
            send_btn = gr.Button("Gửi", variant="primary")

            with gr.Row():
                answer_out = gr.Markdown(label="Câu trả lời")
                time_out = gr.Textbox(label="Thời gian xử lý", interactive=False, scale=0, min_width=140)

            send_btn.click(
                fn=_gradio_chat,
                inputs=[conv_id, sender, query_box],
                outputs=[answer_out, time_out],
            )

        with gr.Tab("Seed dữ liệu (Room)"):
            gr.Markdown("Nạp tin nhắn mẫu vào Redis để kiểm thử.")
            seed_room = gr.Textbox(label="room_id", value="room_a20")
            seed_json = gr.Textbox(
                label="Tin nhắn (JSON array)",
                value=SAMPLE_MESSAGES,
                lines=14,
            )
            seed_btn = gr.Button("Nạp vào Redis", variant="primary")
            seed_status = gr.Textbox(label="Trạng thái", interactive=False, lines=1)

            seed_btn.click(
                fn=load_messages,
                inputs=[seed_room, seed_json],
                outputs=seed_status,
            )

if __name__ == "__main__":
    demo.launch()
