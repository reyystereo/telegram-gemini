from dataclasses import dataclass, field
from datetime import datetime

from src.models.message import Message
from src.models.role import Role


SUMMARY_THRESHOLD = 20


@dataclass
class Conversation:
    """
    Menyimpan seluruh percakapan
    seorang user.
    """

    messages: list[Message] = field(default_factory=list)

    def add_message(self, message: Message):

        self.messages.append(message)

    def clear(self):

        self.messages.clear()

    def last_message(self):

        if not self.messages:
            return None

        return self.messages[-1]

    def is_empty(self) -> bool:

        return len(self.messages) == 0

    def message_count(self) -> int:

        return len(self.messages)

    def user_message_count(self) -> int:

        return sum(
            1
            for message in self.messages
            if message.role == Role.USER
        )

    def assistant_message_count(self) -> int:

        return sum(
            1
            for message in self.messages
            if message.role == Role.ASSISTANT
        )

    def last_activity(self) -> datetime | None:

        last = self.last_message()

        if last is None:
            return None

        return last.timestamp

    def should_summarize(self) -> bool:

        return self.message_count() >= SUMMARY_THRESHOLD
