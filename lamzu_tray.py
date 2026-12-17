import threading
import time
import hid
import pystray
from PIL import Image, ImageDraw, ImageFont

VENDOR_ID = 0x3554
PRODUCT_ID = 0xF50D
USAGE_PAGE = 0xFF02
USAGE = 0x02

QUERY = bytes([0x08, 0x04] + [0] * 14 + [0x49])
POLL_SECONDS = 60
LOW_THRESHOLD = 20

state = {"level": None, "charging": False, "status": "Iniciando..."}


def query_battery():
    for dev_info in hid.enumerate(VENDOR_ID, PRODUCT_ID):
        if dev_info.get("usage_page") == USAGE_PAGE and dev_info.get("usage") == USAGE:
            try:
                dev = hid.device()
                dev.open_path(dev_info["path"])
                dev.write(QUERY)
                time.sleep(0.1)
                resp = dev.read(64, timeout_ms=500)
                dev.close()

                if resp and len(resp) >= 8 and resp[0] == 0x08 and resp[1] == 0x04:
                    level = resp[6]
                    charging = bool(resp[7])
                    if 0 <= level <= 100:
                        name = dev_info.get("product_string") or "LAMZU Pro 1K Receiver"
                        return level, charging, name
            except Exception:
                continue
    return None, False, "No detectado / Suspendido"


def make_icon(level, charging):
    # Lienzo con fondo blanco
    img = Image.new("RGBA", (64, 64), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)

    text_color = "white"

    if level is None:
        bg = (120, 120, 120, 255)  # Gris: desconectado / suspendido
        text = "?"
    elif level > 20:
        bg = (46, 204, 113, 255)   # Verde: 100 a 21
        text = f"{level}"
    elif level > 10:
        bg = (241, 196, 15, 255)   # Amarillo: 20 a 11
        text = f"{level}"
        text_color = (30, 30, 30, 255)  # Texto oscuro para mejor contraste
    else:
        bg = (231, 76, 60, 255)    # Rojo: 10 a 0
        text = f"{level}"

    # Cuadro de color redondeado dejando un borde blanco fino
    draw.rounded_rectangle([2, 2, 62, 62], radius=10, fill=bg)

    try:
        # Tamaños aumentados para llenar mejor el espacio (3 dígitos vs 1-2 dígitos)
        font_size = 36 if len(text) >= 3 else 50
        font = ImageFont.truetype("arialbd.ttf", font_size)
    except OSError:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((64 - w) / 2 - bbox[0], (64 - h) / 2 - bbox[1]), text, fill=text_color, font=font)
    return img

def update_icon(icon):
    level, charging, name = query_battery()
    if level is not None:
        state["level"] = level
        state["charging"] = charging
        estado = "Cargando" if charging else "Descargando"
        state["status"] = f"{name}: {level}% ({estado})"
    else:
        state["status"] = (
            f"{name} (último: {state['level']}%)"
            if state["level"] is not None
            else name
        )

    icon.icon = make_icon(state["level"], state["charging"])
    icon.title = state["status"]


def poll_loop(icon, stop_event):
    while not stop_event.is_set():
        update_icon(icon)
        stop_event.wait(POLL_SECONDS)


def main():
    stop_event = threading.Event()
    icon = pystray.Icon("lamzu_battery", make_icon(None, False), "LAMZU Battery")

    menu = pystray.Menu(
        pystray.MenuItem("Actualizar ahora", lambda i, item: update_icon(i)),
        pystray.MenuItem("Salir", lambda i, item: (stop_event.set(), i.stop())),
    )
    icon.menu = menu

    thread = threading.Thread(target=poll_loop, args=(icon, stop_event), daemon=True)
    thread.start()
    icon.run()


if __name__ == "__main__":
    main()