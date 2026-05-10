
from typing import Dict, List, Optional
import json

routes_data = [
            dict(route_id=1,name="City Express",   from_stop="Central Bus Stand", to_stop="Mangaluru Airport",
                 stops=json.dumps(["Central Bus Stand","KS Rao Road","Hampankatta","Lalbagh","Kankanady","Mangaluru Airport"]),
                 price_per_stop=12.0, distance_km=20),
            dict(route_id=2,name="Coastal Cruiser", from_stop="Panambur Beach", to_stop="Sasihithlu Beach",
                 stops=json.dumps(["Panambur Beach","Kulai","Surathkal","NITK","Mukka","Sasihithlu"]),
                 price_per_stop=10.0, distance_km=28),
            dict(route_id=3,name="Western Ghats Runner", from_stop="Mangaluru City", to_stop="Dharmasthala",
                 stops=json.dumps(["Mangaluru City","Uppinangady","Naravi","Sullia","Puttur","Dharmasthala"]),
                 price_per_stop=18.0, distance_km=76),
            dict(route_id=4,name="Udupi Express", from_stop="Mangaluru", to_stop="Udupi",
                 stops=json.dumps(["Mangaluru","Mulky","Kulur","Surathkal", "NITK", "Mulki","Padubidri","Kaup","Brahmavar","Udupi"]),
                 price_per_stop=14.0, distance_km=58),
        ]


buses_data = [
            dict(bus_id = 1,route_id=1, bus_number="KA-19-B-XXXX", driver_name="Rajesh Kumar",    conductor_name="Suresh M",  conductor_pin="1111", status="active"),
            dict(bus_id = 2,route_id=1, bus_number="KA-19-B-YYYY", driver_name="Mohan Das",        conductor_name="Prakash N", conductor_pin="2222", status="active"),
            dict(bus_id = 3,route_id=2, bus_number="KA-19-C-ZZZZ", driver_name="Venkat Rao",       conductor_name="Ravi S",    conductor_pin="3333", status="active"),
            dict(bus_id = 4,route_id=2, bus_number="KA-19-C-XXYY", driver_name="Dinesh Kumar",     conductor_name="Anil K",    conductor_pin="4444", status="idle"),
            dict(bus_id = 5,route_id=3, bus_number="KA-19-D-XXZZ", driver_name="Suresh Shetty",    conductor_name="Girish R",  conductor_pin="5555", status="active"),
            dict(bus_id = 6,route_id=4, bus_number="KA-19-E-YYZZ", driver_name="Ramesh Poojary",   conductor_name="Naveen S",  conductor_pin="6666", status="active"),
        ]

tickets_data =[]