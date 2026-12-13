import time
import board
import digitalio
import rotaryio
import busio
import usb_cdc
import usb_hid
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
import displayio
import terminalio
from adafruit_display_text import label
import adafruit_displayio_ssd1306

displayio.release_displays()

KEY_PINS = [
    board.GP2,
    board.GP3,
    board.GP4,
    board.GP5,
    board.GP6,
    board.GP7,
]

ENC_A = board.GP8
ENC_B = board.GP9
ENC_BTN = board.GP10
PROFILE_PIN = board.GP11

LED_PINS = [board.GP16, board.GP17, board.GP18]

OLED_SDA = board.GP0
OLED_SCL = board.GP1

i2c = busio.I2C(OLED_SCL, OLED_SDA, frequency=400000)
display_bus = displayio.I2CDisplay(i2c, device_address=0x3C)
display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=128, height=64)

splash = displayio.Group()
display.root_group = splash

line_top = label.Label(terminalio.FONT, text="SPOTIFY", x=4, y=10)
line_mid = label.Label(terminalio.FONT, text="Warte auf PC...", x=4, y=28)
line_bot = label.Label(terminalio.FONT, text="", x=4, y=46)
splash.append(line_top)
splash.append(line_mid)
splash.append(line_bot)

cc = ConsumerControl(usb_hid.devices)
kbd = Keyboard(usb_hid.devices)
serial = usb_cdc.console

keys = []
for pin in KEY_PINS:
    dio = digitalio.DigitalInOut(pin)
    dio.direction = digitalio.Direction.INPUT
    dio.pull = digitalio.Pull.UP
    keys.append(dio)

enc_btn = digitalio.DigitalInOut(ENC_BTN)
enc_btn.direction = digitalio.Direction.INPUT
enc_btn.pull = digitalio.Pull.UP

profile_sw = digitalio.DigitalInOut(PROFILE_PIN)
profile_sw.direction = digitalio.Direction.INPUT
profile_sw.pull = digitalio.Pull.UP

leds = []
for pin in LED_PINS:
    led = digitalio.DigitalInOut(pin)
    led.direction = digitalio.Direction.OUTPUT
    led.value = False
    leds.append(led)

encoder = rotaryio.IncrementalEncoder(ENC_A, ENC_B)
last_enc_pos = encoder.position

PROFILES = ["SPOTIFY", "DISCORD"]
last_enc_btn = enc_btn.value
last_key_states = [k.value for k in keys]
serial_buf = ""
activity_timer = 0.0

spotify_track = "Kein Track"
spotify_artist = ""
discord_call = "Kein Call"


def current_profile():
    return 1 if not profile_sw.value else 0


def send_pc_cmd(cmd_str):
    if serial:
        try:
            serial.write((cmd_str + "\n").encode("utf-8"))
        except Exception:
            pass


def pulse_activity_led(duration=0.06):
    global activity_timer
    leds[2].value = True
    activity_timer = time.monotonic() + duration


def render_display(prof_idx):
    if prof_idx == 0:
        line_top.text = "SPOTIFY"
        line_mid.text = spotify_track[:21]
        line_bot.text = spotify_artist[:21]
    else:
        line_top.text = "DISCORD CALL"
        line_mid.text = discord_call[:21]
        line_bot.text = "SW1:Mute SW2:Deaf"


def apply_leds(prof_idx):
    leds[0].value = (prof_idx == 0)
    leds[1].value = (prof_idx == 1)


def handle_spotify_key(idx):
    # SW1 (0): Pause/Play
    # SW2 (1): Naechstes Lied
    # SW3 (2): Lied zurueck
    # SW4 (3): +10 Sekunden
    # SW5 (4): -10 Sekunden
    # SW6 (5): Stumm / Play-Pause
    if idx == 0:
        cc.send(ConsumerControlCode.PLAY_PAUSE)
    elif idx == 1:
        cc.send(ConsumerControlCode.SCAN_NEXT_TRACK)
    elif idx == 2:
        cc.send(ConsumerControlCode.SCAN_PREVIOUS_TRACK)
    elif idx == 3:
        send_pc_cmd("CMD:SP_SEEK_PLUS_10")
        kbd.send(Keycode.SHIFT, Keycode.RIGHT_ARROW)
    elif idx == 4:
        send_pc_cmd("CMD:SP_SEEK_MINUS_10")
        kbd.send(Keycode.SHIFT, Keycode.LEFT_ARROW)
    elif idx == 5:
        cc.send(ConsumerControlCode.MUTE)


def handle_discord_key(idx):
    # SW1 (0): Selbst stummschalten (Mute)
    # SW2 (1): Ein-/Ausgabe stumm (Deafen)
    # SW3 (2): Soundboard 1
    # SW4 (3): Soundboard 2
    # SW5 (4): Soundboard 3
    # SW6 (5): Andere stumm / Soundboard 4
    if idx == 0:
        kbd.send(Keycode.CONTROL, Keycode.SHIFT, Keycode.M)
        send_pc_cmd("CMD:DC_MUTE")
    elif idx == 1:
        kbd.send(Keycode.CONTROL, Keycode.SHIFT, Keycode.D)
        send_pc_cmd("CMD:DC_DEAF")
    elif idx == 2:
        kbd.send(Keycode.CONTROL, Keycode.ALT, Keycode.F1)
        send_pc_cmd("CMD:DC_SB_1")
    elif idx == 3:
        kbd.send(Keycode.CONTROL, Keycode.ALT, Keycode.F2)
        send_pc_cmd("CMD:DC_SB_2")
    elif idx == 4:
        kbd.send(Keycode.CONTROL, Keycode.ALT, Keycode.F3)
        send_pc_cmd("CMD:DC_SB_3")
    elif idx == 5:
        kbd.send(Keycode.CONTROL, Keycode.ALT, Keycode.F4)
        send_pc_cmd("CMD:DC_SB_4")


def change_volume(delta, prof_idx):
    steps = abs(delta)
    code = ConsumerControlCode.VOLUME_INCREMENT if delta > 0 else ConsumerControlCode.VOLUME_DECREMENT
    for _ in range(steps):
        cc.send(code)
    send_pc_cmd(f"CMD:VOL:{PROFILES[prof_idx]}:{delta}")


prof_idx = current_profile()
apply_leds(prof_idx)
render_display(prof_idx)
send_pc_cmd(f"STATE:PROFILE:{PROFILES[prof_idx]}")

while True:
    now = time.monotonic()
    if leds[2].value and now >= activity_timer:
        leds[2].value = False

    new_prof = current_profile()
    if new_prof != prof_idx:
        prof_idx = new_prof
        apply_leds(prof_idx)
        render_display(prof_idx)
        send_pc_cmd(f"STATE:PROFILE:{PROFILES[prof_idx]}")
        pulse_activity_led()
        time.sleep(0.05)

    enc_pos = encoder.position
    if enc_pos != last_enc_pos:
        diff = enc_pos - last_enc_pos
        change_volume(diff, prof_idx)
        pulse_activity_led()
        last_enc_pos = enc_pos

    btn_val = enc_btn.value
    if not btn_val and last_enc_btn:
        if prof_idx == 0:
            cc.send(ConsumerControlCode.PLAY_PAUSE)
        else:
            kbd.send(Keycode.CONTROL, Keycode.SHIFT, Keycode.M)
        pulse_activity_led()
        time.sleep(0.03)
    last_enc_btn = btn_val

    for i, k in enumerate(keys):
        val = k.value
        if not val and last_key_states[i]:
            if prof_idx == 0:
                handle_spotify_key(i)
            else:
                handle_discord_key(i)
            pulse_activity_led()
            time.sleep(0.03)
        last_key_states[i] = val

    if serial and serial.in_waiting > 0:
        chunk = serial.read(serial.in_waiting).decode("utf-8", "ignore")
        serial_buf += chunk
        while "\n" in serial_buf:
            raw, serial_buf = serial_buf.split("\n", 1)
            msg = raw.strip()
            if msg.startswith("SP:"):
                payload = msg[3:]
                if "|" in payload:
                    spotify_track, spotify_artist = payload.split("|", 1)
                else:
                    spotify_track = payload
                    spotify_artist = ""
                if prof_idx == 0:
                    render_display(prof_idx)
            elif msg.startswith("DC:"):
                discord_call = msg[3:] if msg[3:] else "Kein Call"
                if prof_idx == 1:
                    render_display(prof_idx)

    time.sleep(0.01)
