import json
import uuid
import qrcode
import io
import base64


def calc_price(stops_list: list, from_stop: str, to_stop: str,
               price_per_stop: float, num_passengers: int) -> float:
    fi = stops_list.index(from_stop)
    ti = stops_list.index(to_stop)
    return abs(ti - fi) * price_per_stop * num_passengers

def generate_qr(payload: str) -> str:
    qr = qrcode.QRCode(version=1, box_size=8, border=3,
                        error_correction=qrcode.constants.ERROR_CORRECT_H)
    qr.add_data(payload)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0d1117", back_color="#ffffff")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()