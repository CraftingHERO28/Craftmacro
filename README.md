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

##Screenshots

<img width="579" height="616" alt="Screenshot 2026-12-19 110022" src="https://github.com/user-attachments/assets/6a7eb3a7-633b-4096-adbd-14fc2afa566b" />
<img width="738" height="789" alt="Screenshot 2026-12-13 182008" src="https://github.com/user-attachments/assets/42de9ad0-22ac-45f5-b95c-8de1e8fc0971" />
<img width="1033" height="1157" alt="Screenshot 2026-12-12 000233" src="https://github.com/user-attachments/assets/dee816cd-d6fa-4d31-9674-8c4ea82aff5d" />
<img width="1033" height="1168" alt="Screenshot 2026-12-11 235631" src="https://github.com/user-attachments/assets/cb143433-ac60-4f5f-afeb-fcc0542e46af" />
<img width="1843" height="255" alt="Screenshot 2026-12-11 233724" src="https://github.com/user-attachments/assets/3b4d2e8b-1cdc-4b60-b564-1a9992f5f8de" />
<img width="744" height="537" alt="Screenshot 2026-12-11 155042" src="https://github.com/user-attachments/assets/256ddb73-7345-4a75-af13-354f84b7f06d" />
<img width="1226" height="1187" alt="Screenshot 2026-12-10 185641" src="https://github.com/user-attachments/assets/b7b2251f-397c-4ccc-b282-679efc8c9046" />
<img width="1392" height="1024" alt="Screenshot 2026-12-19 112327" src="https://github.com/user-attachments/assets/ea43a0b7-aa5a-4a47-bc2c-1056c2dad12b" />
<img width="612" height="593" alt="Screenshot 2026-12-19 115201" src="https://github.com/user-attachments/assets/c4f6ecc5-9e1d-4a40-ace2-e50f2048e121" />

