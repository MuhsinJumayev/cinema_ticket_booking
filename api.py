from fastapi import APIRouter, HTTPException
from schemas import TicketOut, TicketCreate

api_router = APIRouter(prefix='/api/tickets')

tickets = []
current_ticket_id = 1

@api_router.post('/', response_model=TicketOut)
def create_ticket(ticket_in : TicketCreate):
    global current_ticket_id
    
    for sold_ticket in tickets:
        if (sold_ticket["seat_number"] == ticket_in.seat_number and
            sold_ticket["movie_name"] == ticket_in.movie_name
            ):
            raise HTTPException(status_code=404, detail="BU bilet allaqachon sotilgan")
        
    price = 80000.00 if ticket_in.is_vip else 40000.00
    
    new_ticket = {
        "ticket_id": current_ticket_id,
        "customer_name": ticket_in.customer_name,
        "seat_number": ticket_in.seat_number,
        "movie_name": ticket_in.movie_name,
        "is_vip": ticket_in.is_vip,
        "price": price
    }
    tickets.append(new_ticket)
    current_ticket_id += 1
    
    return new_ticket

@api_router.get('/', response_model=list[TicketOut])
def get_all_tickets():
    return tickets


@api_router.get('/{ticket_id}', response_model=TicketOut)
def get_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket
    
    raise HTTPException(status_code=404, detail="bilet topilmadi")


@api_router.patch('/{ticket_id}', response_model=TicketOut)
def update_seat(ticket_id: int, seat_number: int):
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            # Agar yangi seat allaqachon sotilgan bo'lsa tekshirish
            for sold_ticket in tickets:
                if (sold_ticket["seat_number"] == seat_number and
                    sold_ticket["movie_name"] == ticket["movie_name"]):
                    raise HTTPException(status_code=400, detail="Bu o‘rin allaqachon band")
            
            ticket["seat_number"] = seat_number
            return ticket

    raise HTTPException(status_code=404, detail="Ticket topilmadi")


@api_router.put('/{ticket_id}', response_model=TicketOut)
def update_ticket(ticket_id: int, ticket_in: TicketCreate):
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            ticket["customer_name"] = ticket_in.customer_name
            ticket["seat_number"] = ticket_in.seat_number
            ticket["movie_name"] = ticket_in.movie_name
            ticket["is_vip"] = ticket_in.is_vip
            
            return ticket
    
    raise HTTPException(status_code=404, detail="Ticket topilmadi")


@api_router.delete('/{ticket_id}')
def delete_ticket(ticket_id: int):
    for index, ticket in enumerate(tickets):
        if ticket["ticket_id"] == ticket_id:
            tickets.pop(index)
            return {"message": "Ticket o‘chirildi"}
    
    raise HTTPException(status_code=404, detail="Ticket topilmadi")

