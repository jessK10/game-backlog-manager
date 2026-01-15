from enum import Enum
from typing import Literal

from pydantic import BaseModel, ConfigDict


class TicketType(str, Enum):
    BUG = "bug"
    FEATURE = "feature"


class TicketStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class TicketSeverity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Ticket(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    title: str
    type: TicketType
    status: TicketStatus
    severity: TicketSeverity
    assignee: str


class TicketUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: TicketStatus
    severity: TicketSeverity
    assignee: str


class TicketCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    type: TicketType
