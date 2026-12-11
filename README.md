# DIY 6-Key USB Macropad

A simple, budget-friendly 6-key USB macropad built around a Raspberry Pi Pico (RP2040). Designed with Through-Hole (THT) components so it's easy to solder by hand, and kept under a \$40 total budget (including PCBs, shipping, and taxes).

## Features

* **6x Mechanical Keys:** Uses Cherry MX Black switches (compatible with standard MX keycaps).
* **Rotary Encoder:** ALPS EC12 vertical encoder with built-in push button for volume control, scrolling, or shortcuts.
* **OLED Display:** 0.96" I2C OLED screen (SSD1306) to show active layers, macros, or status info.
* **Mode Switch & Status LEDs:** 3-pin SPDT slide switch (`SW8`) and three 3mm green LEDs for layer/mode indication.
* **Right-Side USB-C:** Pico positioned so the USB port sits neatly on the right side of the board.

## Hardware & BOM

All parts are standard THT components sourced from Reichelt, with the custom 2-layer PCB manufactured by JLCPCB:

* **Microcontroller:** Raspberry Pi Pico (RP2040)
* **Switches:** 6x Cherry MX Black (`SW1`–`SW6`)
* **Encoder:** 1x ALPS EC12 (`SW7`)
* **Slide Switch:** 1x APEM SPDT 2.54mm (`SW8`)
* **Display:** 1x 0.96" I2C OLED
* **Indicators:** 3x 3mm Green LEDs + 3x 330 $\Omega$ resistors

Check `BOM.csv` for the full parts list, supplier links, and exact cost breakdown (\~36.57 € / \~\$39.52 total).

## Repo Structure

* `BOM.csv` – Complete Bill of Materials with pricing and links
* KiCad project files (`.kicad_sch`, `.kicad_pcb`) – Schematic and 2-layer PCB layout (0.4 mm trace width)

## Assembly Notes

* Solder the resistors, LEDs, and slide switch first since they sit lowest on the board.
* Make sure the Cherry MX switches sit flush against the PCB before soldering the pins.
* Use the 20-pin socket headers for the Pico so you can easily remove or replace it later if needed.

## Screenshots

<img width="1033" height="1168" alt="Screenshot 2026-12-11 235631" src="https://github.com/user-attachments/assets/cbd76c05-d09a-4ea2-9854-65dbb12c9a58" />
<img width="1843" height="255" alt="Screenshot 2026-12-11 233724" src="https://github.com/user-attachments/assets/533c93ad-8e13-4551-8b99-1dc6f98b0e2c" />
<img width="674" height="548" alt="Screenshot 2026-12-11 233149" src="https://github.com/user-attachments/assets/bd90e7e6-34a2-4cfb-ba84-aea3fc3ae3c9" />
<img width="646" height="365" alt="Screenshot 2026-12-11 161548" src="https://github.com/user-attachments/assets/c7f87fd0-76bc-4c8a-bd5b-097efbbb6806" />
<img width="1322" height="1194" alt="Screenshot 2026-12-11 155054" src="https://github.com/user-attachments/assets/da61af25-0dcd-4802-94a1-46b1394a04af" />
<img width="982" height="444" alt="Screenshot 2026-12-10 202557" src="https://github.com/user-attachments/assets/b6e926db-447c-4a89-9504-01c096f20abd" />
<img width="1768" height="1146" alt="Screenshot 2026-12-10 202545" src="https://github.com/user-attachments/assets/1dd08579-5b59-4c10-a96c-66c205397e1d" />
<img width="1033" height="1157" alt="image" src="https://github.com/user-attachments/assets/ba040c19-0770-4f92-8901-4bd49708f5bc" />
