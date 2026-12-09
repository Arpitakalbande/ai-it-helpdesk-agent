
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.employee import Employee
from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketRead


router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)


@router.post(
    "/",
    response_model=TicketRead,
    status_code=status.HTTP_201_CREATED
)
def create_ticket(
    ticket_data: TicketCreate,
    db: Session = Depends(get_db)
):
    employee = db.get(Employee, ticket_data.employee_id)

    if employee is None or not employee.is_active:
        raise HTTPException(
            status_code=404,
            detail="Active employee not found"
        )

    ticket = Ticket(
        title=ticket_data.title,
        description=ticket_data.description,
        category=ticket_data.category,
        priority=ticket_data.priority,
        employee_id=ticket_data.employee_id
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket


@router.get("/", response_model=list[TicketRead])
def get_tickets(db: Session = Depends(get_db)):
    return db.scalars(
        select(Ticket).order_by(Ticket.created_at.desc())
    ).all()


@router.get("/{ticket_id}", response_model=TicketRead)
def get_ticket(
    ticket_id: UUID,
    db: Session = Depends(get_db)
):
    ticket = db.get(Ticket, ticket_id)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket