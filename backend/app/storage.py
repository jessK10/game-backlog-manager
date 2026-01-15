import json
import os
import tempfile
from pathlib import Path
from typing import Optional

from .models import Ticket, TicketCreate, TicketUpdate

APP_DIR = Path(__file__).parent
DATA_FILE = APP_DIR / "data.json"
SEED_FILE = APP_DIR / "seed.txt"


def parse_seed_file() -> list[dict]:
    tickets = []
    current_ticket = {}

    with open(SEED_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                if current_ticket:
                    tickets.append(current_ticket)
                    current_ticket = {}
                continue

            if ": " in line:
                key, value = line.split(": ", 1)
                if key == "id":
                    current_ticket[key] = int(value)
                else:
                    current_ticket[key] = value

        if current_ticket:
            tickets.append(current_ticket)

    return tickets


def _atomic_write(data: list[dict]) -> None:
    fd, temp_path = tempfile.mkstemp(dir=APP_DIR, suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        if DATA_FILE.exists():
            DATA_FILE.unlink()
        os.rename(temp_path, DATA_FILE)
    except Exception:
        if os.path.exists(temp_path):
            os.unlink(temp_path)
        raise


def initialize_data() -> None:
    if not DATA_FILE.exists():
        tickets = parse_seed_file()
        _atomic_write(tickets)


def load_tickets() -> list[dict]:
    if not DATA_FILE.exists():
        initialize_data()

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tickets(tickets: list[dict]) -> None:
    _atomic_write(tickets)


def get_all_tickets() -> list[Ticket]:
    data = load_tickets()
    return [Ticket(**t) for t in data]


def get_ticket_by_id(ticket_id: int) -> Optional[Ticket]:
    data = load_tickets()
    for t in data:
        if t["id"] == ticket_id:
            return Ticket(**t)
    return None


def update_ticket(ticket_id: int, update: TicketUpdate) -> Optional[Ticket]:
    data = load_tickets()

    for i, t in enumerate(data):
        if t["id"] == ticket_id:
            t["status"] = update.status.value
            t["severity"] = update.severity.value
            t["assignee"] = update.assignee
            save_tickets(data)
            return Ticket(**t)

    return None


def create_ticket(create: TicketCreate) -> Ticket:
    data = load_tickets()

    max_id = max((t["id"] for t in data), default=1000)
    new_id = max_id + 1

    new_ticket = {
        "id": new_id,
        "title": create.title,
        "type": create.type.value,
        "status": "open",
        "severity": "medium",
        "assignee": "none",
    }

    data.append(new_ticket)
    save_tickets(data)

    return Ticket(**new_ticket)
