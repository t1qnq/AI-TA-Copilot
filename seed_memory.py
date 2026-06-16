"""
One-time script: seed Qdrant conversation_memory từ Redis.
Chạy: python seed_memory.py
"""

import sys
import os
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

sys.path.insert(0, os.path.dirname(__file__))

from src.redis_client import redis_client
from src.conversation_memory import seed_room, load

ROOM_IDS = [
    "room-7337836e-db7e-452a-9d90-e9b9af796976",
    "room-8f7675af-356b-4a80-908c-c253d886bdda",
    "room-56717223-061d-41d1-992b-1953dc33b0cd",
]

for room_id in ROOM_IDS:
    bare_id = room_id.removeprefix("room-")
    msgs = redis_client.get_room_messages(bare_id, limit=1000)
    print(f"\n[{room_id}] → {len(msgs)} tin nhắn từ Redis")

    if not msgs:
        print("  Bỏ qua (không có tin nhắn).")
        continue

    seed_room(room_id, msgs)

    summary, buffer = load(room_id)
    print(f"  Đã lưu: buffer={len(buffer)} tin | summary={'có' if summary else 'không'}")

print("\nXong.")
