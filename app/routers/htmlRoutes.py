from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from fastapi import APIRouter, Request, HTTPException, Form
from starlette.templating import Jinja2Templates
# from starlette.response import RedirectResponse
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
import json
import uuid
from app.config.config import BASE_DIR, make_token
from app.db.database import routes_data,buses_data, tickets_data
from app.services.service import calc_price, generate_qr

 

templates = Jinja2Templates(directory=BASE_DIR + '/app/templates')

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    routes = routes_data
    for r in routes:
        r["stops_list"] = json.loads(r["stops"])

        r["bus_count"] = sum(1 for bus in buses_data if bus["route_id"] == r["route_id"] and bus["status"] == "active")
    return templates.TemplateResponse("index.html", {"request": request, "routes": routes})


@router.get("/book/{route_id}", response_class=HTMLResponse)
async def book_page(request: Request, route_id: int):
    route = next((r for r in routes_data if r["route_id"] == route_id), None)

    if not route:
        raise HTTPException(404, "Route not found")
    route["stops_list"] = json.loads(route["stops"])
    buses = [b for b in buses_data if b["route_id"] == route_id and b["status"] == "active"]
    print(buses)
    # db.query(Bus).filter(Bus.route_id == route_id, Bus.status == "active").all()
    return templates.TemplateResponse("book.html", {
        "request": request, "route": route, "buses": buses
    })


@router.post("/book/{route_id}")
async def purchase_ticket(
    request: Request, route_id: int,
    bus_id: int = Form(...),
    passenger_name: str = Form(...),
    phone: str = Form(...),
    from_stop: str = Form(...),
    to_stop: str = Form(...),
    num_passengers: int = Form(1)
):
    print(bus_id,passenger_name,phone,from_stop,to_stop,num_passengers)
    route = next((r for r in routes_data if r["route_id"] == route_id))
    
    price = calc_price(json.loads(route["stops"]), from_stop, to_stop, route["price_per_stop"], num_passengers)
    ticket_uid = str(uuid.uuid4()).replace("-", "")[:12].upper()
    token = make_token(ticket_uid)

    tickets_data.append(
    dict(
        ticket_uid=ticket_uid,
        bus_id=bus_id,
        passenger_name=passenger_name,
        phone=phone,
        from_stop=from_stop,
        to_stop=to_stop,
        num_passengers=num_passengers,
        price=price,
        qr_token=token,
        is_verified = False,
        verified_at = None,
        created_at = datetime.now(ZoneInfo("Asia/Kolkata")),
    )
)
    # db.add(ticket)
    # db.commit()
    return RedirectResponse(url=f"/ticket/{ticket_uid}", status_code=303)


@router.get("/ticket/{ticket_uid}", response_class=HTMLResponse)
async def view_ticket(request: Request, ticket_uid: str):
    # ticket = db.query(Ticket).filter(Ticket.ticket_uid == ticket_uid).first()
    ticket = next((t for t in tickets_data if t["ticket_uid"] == ticket_uid),None)
    if not ticket:
        raise HTTPException(404, "Ticket not found")
    print("ticket ",ticket)
    bus = next((b for b in buses_data if b["bus_id"] == ticket["bus_id"]))
    print("bus ", bus)
    route = next((r for r in routes_data if r["route_id"] == bus["route_id"]))
    qr_payload = f"BUSTICKET:{ticket["ticket_uid"]}:{ticket["qr_token"]}"
    qr_b64 = generate_qr(qr_payload)
    return templates.TemplateResponse("ticket.html", {
        "request": request, "ticket": ticket, "bus": bus,
        "route": route, "qr_b64": qr_b64
    })



