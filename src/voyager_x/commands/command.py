
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4


class CommandStatus(Enum):
    PENDING = "PENDING"
    EXECUTING = "EXECUTING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    REJECTED = "REJECTED"


@dataclass
class Command:
    name: str
    parameters: dict = field(default_factory=dict)
    command_id: str = field(
        default_factory=lambda: str(uuid4())
    )
    status: CommandStatus = CommandStatus.PENDING
    timestamp: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    result: str = ""

    def __post_init__(self):
        self.name = self.name.upper()

    def to_dict(self):
        return {
            "command_id": self.command_id,
            "name": self.name,
            "parameters": self.parameters,
            "status": self.status.value,
            "timestamp": self.timestamp.isoformat(),
            "result": self.result,
        }
