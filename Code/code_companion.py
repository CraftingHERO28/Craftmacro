import asyncio
import sys
import time
import serial
import serial.tools.list_ports

try:
    from winsdk.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as MediaManager
    HAS_WINSDK = True
except Exception:
    HAS_WINSDK = False


def find_pico_port():
    ports = list(serial.tools.list_ports.comports())
    for p in ports:
        desc = (p.description or "").lower()
        hwid = (p.hwid or "").lower()
        if "pico" in desc or "circuitpython" in desc or "2e8a" in hwid:
            return p.device
    for p in ports:
        if "usb" in (p.description or "").lower() or "com" in p.device.lower():
            return p.device
    return None


async def get_spotify_info():
    if not HAS_WINSDK:
        return None, None
    try:
        sessions = await MediaManager.request_async()
        current = sessions.get_current_session()
        all_sessions = sessions.get_sessions()
        target = None
        for s in all_sessions:
            app_id = (s.source_app_user_model_id or "").lower()
            if "spotify" in app_id:
                target = s
                break
        if target is None:
            target = current
        if target is None:
            return "Kein Lied aktiv", ""
        props = await target.try_get_media_properties_async()
        title = (props.title or "").strip()
        artist = (props.artist or "").strip()
        if not title and not artist:
            return "Kein Lied aktiv", ""
        return title or "Unbekannt", artist
    except Exception:
        return "Spotify Info n/a", ""


async def seek_spotify_seconds(delta_seconds):
    if not HAS_WINSDK:
        return
    try:
        sessions = await MediaManager.request_async()
        for s in sessions.get_sessions():
            if "spotify" in (s.source_app_user_model_id or "").lower():
                timeline = s.get_timeline_properties()
                pos_ns = timeline.position.total_seconds() * 1_000_000_000
                delta_ns = delta_seconds * 1_000_000_000
                new_pos = max(0, int(pos_ns + delta_ns))
                await s.try_change_playback_position_async(new_pos)
                break
    except Exception:
        pass


def get_discord_call_users():
    # Hier kannst du bei Bedarf dynamisch Namen aus einem eigenen Overlay/Helper eintragen
    return "Kein Live-Feed"


def handle_pico_command(cmd):
    if cmd == "CMD:SP_SEEK_PLUS_10":
        asyncio.run(seek_spotify_seconds(10))
    elif cmd == "CMD:SP_SEEK_MINUS_10":
        asyncio.run(seek_spotify_seconds(-10))
    elif cmd.startswith("CMD:"):
        print(f"[PICO] {cmd}")


def main():
    port_name = sys.argv[1] if len(sys.argv) > 1 else find_pico_port()
    if not port_name:
        print("Kein serieller Port gefunden. Uebergabe moeglich mit: python pc_companion.py COMx")
        return

    print(f"Verbinde mit {port_name}...")
    ser = serial.Serial(port_name, baudrate=115200, timeout=0.05)
    time.sleep(1.0)

    last_sp = None
    last_dc = None
    last_poll = 0.0
    rx_buf = ""

    try:
        while True:
            now = time.monotonic()

            if ser.in_waiting > 0:
                rx_buf += ser.read(ser.in_waiting).decode("utf-8", "ignore")
                while "\n" in rx_buf:
                    line, rx_buf = rx_buf.split("\n", 1)
                    clean = line.strip()
                    if clean:
                        handle_pico_command(clean)

            if now - last_poll >= 0.6:
                last_poll = now
                title, artist = asyncio.run(get_spotify_info())
                if title is not None:
                    sp_msg = f"SP:{title}|{artist}"
                    if sp_msg != last_sp:
                        ser.write((sp_msg + "\n").encode("utf-8"))
                        last_sp = sp_msg

                dc_users = get_discord_call_users()
                dc_msg = f"DC:{dc_users}"
                if dc_msg != last_dc:
                    ser.write((dc_msg + "\n").encode("utf-8"))
                    last_dc = dc_msg

            time.sleep(0.02)
    except KeyboardInterrupt:
        print("\nBeendet.")
    finally:
        ser.close()


if __name__ == "__main__":
    main()
