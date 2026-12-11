import time
import board
import digitalio
import rotaryio
import busio
import displayio
import terminalio
import usb_hid

from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_display_text import label
import adafruit_displayio_ssd1306

# ==============================================================================
# 1. PIN-BELEGUNG (Hier deine GP-Pins aus deinem KiCad-Schaltplan eintragen!)
# ==============================================================================
# 6 Cherry MX Tasten (SW1 - SW6) -> schalten gegen GND (Pull-Up aktiv)
KEY_PINS = [
    board.GP2,   # SW1
    board.GP3,   # SW2
    board.GP4,   # SW3
    board.GP5,   # SW4
    board.GP6,   # SW5
    board.GP7,   # SW6
]

# ALPS EC12 Rotary Encoder (SW7)
ENC_A_PIN = board.GP8
ENC_B_PIN = board.GP9
ENC_BTN_PIN = board.GP10  # Drucktaster im Encoder

# Schiebeschalter (SW8 - SPDT, 1 Pol an GP-Pin, anderer an GND)
MODE_SWITCH_PIN = board.GP11

# 3 Status-LEDs (D1 - D3 mit 330 Ohm Vorwiderstand)
LED_PINS = [
    board.GP12,  # D1
    board.GP13,  # D2
    board.GP14,  # D3
]

# 0.96" I2C OLED Display (J1: SDA / SCL)
OLED_SDA_PIN = board.GP16
OLED_SCL_PIN = board.GP17
OLED_I2C_ADDR = 0x3C  # Falls Display dunkel bleibt: 0x3D testen

# ==============================================================================
# 2. HARDWARE INITIALISIEREN
# ==============================================================================
cc = ConsumerControl(usb_hid.devices)
kbd = Keyboard(usb_hid.devices)

keys = []
for pin in KEY_PINS:
    btn = digitalio.DigitalInOut(pin)
    btn.direction = digitalio.Direction.INPUT
    btn.pull = digitalio.Pull.UP
    keys.append(btn)

last_key_states = [True] * len(keys)

encoder = rotaryio.IncrementalEncoder(ENC_A_PIN, ENC_B_PIN)
last_enc_pos = encoder.position

enc_btn = digitalio.DigitalInOut(ENC_BTN_PIN)
enc_btn.direction = digitalio.Direction.INPUT
enc_btn.pull = digitalio.Pull.UP
last_enc_btn = True

mode_sw = digitalio.DigitalInOut(MODE_SWITCH_PIN)
mode_sw.direction = digitalio.Direction.INPUT
mode_sw.pull = digitalio.Pull.UP

leds = []
for pin in LED_PINS:
    led = digitalio.DigitalInOut(pin)
    led.direction = digitalio.Direction.OUTPUT
    led.value = False
    leds.append(led)

# OLED Setup (128x64)
displayio.release_displays()
i2c = busio.I2C(OLED_SCL_PIN, OLED_SDA_PIN)
display_bus = displayio.I2CDisplay(i2c, device_address=OLED_I2C_ADDR)
display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=128, height=64)

splash = displayio.Group()
display.root_group = splash

lbl_mode = label.Label(terminalio.FONT, text="MODE: SPOTIFY", x=4, y=10)
lbl_action = label.Label(terminalio.FONT, text="Ready!", x=4, y=34)
lbl_hint = label.Label(terminalio.FONT, text="Turn: Vol | Press: Mute", x=4, y=54)
splash.append(lbl_mode)
splash.append(lbl_action)
splash.append(lbl_hint)

def show_status(mode_text, action_text):
    lbl_mode.text = mode_text
    lbl_action.text = action_text

def update_leds(mode_media, active_flash=None):
    # D1 leuchtet im Spotify-Modus, D2 im Desktop-Shortcut-Modus
    leds[0].value = mode_media
    leds[1].value = not mode_media
    # D3 blinkt kurz bei jeder Eingabe
    if active_flash is not None:
        leds[2].value = active_flash

# ==============================================================================
# 3. TASTENBELEGUNG (Modus 1: Spotify / Media | Modus 2: Desktop / Shortcuts)
# ==============================================================================
# Modus 1 (Schiebeschalter SW8 = Position A): Spotify & Media Control
MEDIA_ACTIONS = [
    ("Prev Track",  lambda: cc.send(ConsumerControlCode.SCAN_PREVIOUS_TRACK)),
    ("Play / Pause",lambda: cc.send(ConsumerControlCode.PLAY_PAUSE)),
    ("Next Track",  lambda: cc.send(ConsumerControlCode.SCAN_NEXT_TRACK)),
    ("Stop",        lambda: cc.send(ConsumerControlCode.STOP)),
    ("Like (Alt+Shift+B)", lambda: kbd.send(Keycode.ALT, Keycode.SHIFT, Keycode.B)), # Spotify Like-Shortcut
    ("Spotify App", lambda: cc.send(ConsumerControlCode.PLAY_PAUSE)),
]

# Modus 2 (Schiebeschalter SW8 = Position B): Allgemeine PC-Shortcuts (z. B. Discord/Browser)
SHORTCUT_ACTIONS = [
    ("Copy (Ctrl+C)",   lambda: kbd.send(Keycode.CONTROL, Keycode.C)),
    ("Paste (Ctrl+V)",  lambda: kbd.send(Keycode.CONTROL, Keycode.V)),
    ("Undo (Ctrl+Z)",   lambda: kbd.send(Keycode.CONTROL, Keycode.Z)),
    ("Win + D",         lambda: kbd.send(Keycode.GUI, Keycode.D)),
    ("Alt + Tab",       lambda: kbd.send(Keycode.ALT, Keycode.TAB)),
    ("Screenshot",      lambda: kbd.send(Keycode.GUI, Keycode.SHIFT, Keycode.S)),
]

last_mode = None
flash_until = 0.0

# ==============================================================================
# 4. HAUPTSCHLEIFE
# ==============================================================================
while True:
    now = time.monotonic()

    # Modus über Schiebeschalter SW8 prüfen
    is_media_mode = mode_sw.value
    if is_media_mode != last_mode:
        last_mode = is_media_mode
        mode_name = "MODE: SPOTIFY" if is_media_mode else "MODE: SHORTCUTS"
        show_status(mode_name, "Switched!")
        update_leds(is_media_mode, False)

    # LED D3 nach kurzem Aufblinken wieder ausschalten
    if flash_until > 0 and now > flash_until:
        leds[2].value = False
        flash_until = 0.0

    # --- 1. Die 6 Cherry MX Tasten (SW1 - SW6) ---
    actions = MEDIA_ACTIONS if is_media_mode else SHORTCUT_ACTIONS
    for i, btn in enumerate(keys):
        current = btn.value
        if not current and last_key_states[i]:  # Taste gedrückt (LOW)
            name, func = actions[i]
            func()
            show_status("MODE: SPOTIFY" if is_media_mode else "MODE: SHORTCUTS", name)
            leds[2].value = True
            flash_until = now + 0.12
        last_key_states[i] = current

    # --- 2. Rotary Encoder Drehen (SW7) -> Lautstärke ---
    pos = encoder.position
    if pos != last_enc_pos:
        diff = pos - last_enc_pos
        if diff > 0:
            for _ in range(diff):
                cc.send(ConsumerControlCode.VOLUME_INCREMENT)
            show_status("MODE: SPOTIFY" if is_media_mode else "MODE: SHORTCUTS", "Volume +")
        else:
            for _ in range(-diff):
                cc.send(ConsumerControlCode.VOLUME_DECREMENT)
            show_status("MODE: SPOTIFY" if is_media_mode else "MODE: SHORTCUTS", "Volume -")
        leds[2].value = True
        flash_until = now + 0.08
        last_enc_pos = pos

    # --- 3. Rotary Encoder Drücken (SW7 Button) -> Mute ---
    enc_pressed = enc_btn.value
    if not enc_pressed and last_enc_btn:
        cc.send(ConsumerControlCode.MUTE)
        show_status("MODE: SPOTIFY" if is_media_mode else "MODE: SHORTCUTS", "Mute / Unmute")
        leds[2].value = True
        flash_until = now + 0.15
    last_enc_btn = enc_pressed

    time.sleep(0.01)  # Entprellung (10 ms)
