"""Inter-agent message bus with pub/sub and direct messaging."""

from collections import defaultdict
from typing import Any, Callable, Optional
import asyncio
import time
import uuid


class MessageBus:
    """
    Async message bus for inter-agent communication.

    Supports:
    - Direct agent-to-agent messaging
    - Topic-based pub/sub
    - Message history and replay
    """

    def __init__(self):
        self.subscriptions: dict[str, list[Callable]] = defaultdict(list)
        self.direct_queues: dict[str, asyncio.Queue] = {}
        self.message_log: list[dict] = []
        self.total_messages = 0

    def subscribe(self, agent_id: str, callback: Callable) -> None:
        """Subscribe an agent to messages."""
        self.subscriptions[agent_id].append(callback)

    def subscribe_topic(self, topic: str, callback: Callable) -> None:
        """Subscribe to a broadcast topic."""
        self.subscriptions[f"topic:{topic}"].append(callback)

    async def send_direct(self, sender: str, receiver: str, content: Any) -> str:
        """Send a direct message to a specific agent."""
        msg_id = str(uuid.uuid4())[:8]
        message = {
            "id": msg_id,
            "sender": sender,
            "receiver": receiver,
            "content": content,
            "timestamp": time.time(),
            "type": "direct",
        }
        self.message_log.append(message)
        self.total_messages += 1

        if receiver in self.subscriptions:
            for callback in self.subscriptions[receiver]:
                await callback(message)

        return msg_id

    async def broadcast(self, sender: str, topic: str, content: Any) -> str:
        """Broadcast a message to all subscribers of a topic."""
        msg_id = str(uuid.uuid4())[:8]
        message = {
            "id": msg_id,
            "sender": sender,
            "topic": topic,
            "content": content,
            "timestamp": time.time(),
            "type": "broadcast",
        }
        self.message_log.append(message)
        self.total_messages += 1

        topic_key = f"topic:{topic}"
        if topic_key in self.subscriptions:
            for callback in self.subscriptions[topic_key]:
                await callback(message)

        return msg_id

    def get_stats(self) -> dict:
        return {
            "total_messages": self.total_messages,
            "subscribers": len(self.subscriptions),
            "log_size": len(self.message_log),
        }
