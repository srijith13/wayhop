from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from fastapi import APIRouter, Request
from starlette.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from app.config.config import BASE_DIR, make_token
from app.db.database import routes_data,buses_data, tickets_data

templates = Jinja2Templates(directory=BASE_DIR + '/app/templates')

router = APIRouter(
    prefix = "/conductor",
    tags = ['Conductor']
)


@router.get("", response_class=HTMLResponse)
async def conductor_page(request: Request):
    buses = buses_data
    for b in buses:
        b["route_name"]= next((r["name"] for r in routes_data if r["route_id"] == b["route_id"] ))
    return templates.TemplateResponse("conductor.html", {"request": request, "buses": buses})

@router.post("/auth")
async def conductor_auth(request: Request):
    data = await request.json()
    bus = next((b for b in buses_data if b["bus_id"] == data.get("bus_id") ))
    route = next((r for r in routes_data if r["route_id"] == bus["route_id"] ))
    print("0 auth ",bus, route)
    # db.query(Bus).filter(Bus.id == data.get("bus_id")).first()
    if not bus or bus["conductor_pin"] != data.get("pin"):
        return JSONResponse({"success": False, "message": "Invalid credentials"}, status_code=401)
    return {"success": True, "bus": {
        "id": bus["bus_id"], "number": bus["bus_number"],
        "conductor": bus["conductor_name"], "driver": bus["driver_name"],
        "route": route["name"],
        "from": route["from_stop"], "to": route["to_stop"]
    }}
    
@router.post("/verify-ticket")
async def verify_ticket(request: Request):
    data = await request.json()
    raw = data.get("qr", "")
    parts = raw.split(":")
    if len(parts) != 3 or parts[0] != "BUSTICKET":
        return {"valid": False, "message": "Invalid QR format"}

    ticket_uid, token = parts[1], parts[2]
    ticket = next((tkt for tkt in tickets_data if tkt["ticket_uid"] == ticket_uid ),None) 
    print("TKKT ",ticket)
    if not ticket:
        return {"valid": False, "message": "Ticket not found"}
    if make_token(ticket_uid) != token:
        return {"valid": False, "message": "Tampered ticket – rejected"}
    if ticket["is_verified"]:
        return {"valid": False, "already_used": True, "message": "Ticket already verified",
                "ticket": {"passenger": ticket["passenger_name"], "verified_at": str(ticket["is_verified"])}}

    ticket["is_verified"] = True
    ticket["verified_at"] = datetime.now(ZoneInfo("Asia/Kolkata"))

    return {"valid": True, "message": "Ticket verified ✓", "ticket": {
        "uid": ticket["ticket_uid"],
        "passenger": ticket["passenger_name"],
        "phone": ticket["phone"],
        "from": ticket["from_stop"],
        "to": ticket["to_stop"],
        "passengers": ticket["num_passengers"],
        "price": ticket["price"]
    }}
