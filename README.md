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