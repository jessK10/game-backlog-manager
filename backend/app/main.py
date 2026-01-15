from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from .models import Ticket, TicketCreate, TicketUpdate
from . import storage

app = FastAPI(
    title="Game Backlog Manager API",
    description="API for managing game development tickets",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    storage.initialize_data()


@app.get("/tickets", response_model=list[Ticket])
async def get_tickets():
    return storage.get_all_tickets()


@app.put("/tickets/{ticket_id}", response_model=Ticket)
async def update_ticket(ticket_id: int, update: TicketUpdate):
    ticket = storage.update_ticket(ticket_id, update)
    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ticket with id {ticket_id} not found",
        )
    return ticket


@app.post("/tickets", response_model=Ticket, status_code=status.HTTP_201_CREATED)
async def create_ticket(create: TicketCreate):

    return storage.create_ticket(create)
