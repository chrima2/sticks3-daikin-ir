# M5Stack StickS3 – Daikin AC IR Controller

[English](#english) | [Deutsch](#deutsch)

---

## English

MicroPython (UIFlow 2.0) script to control a Daikin air conditioner (remote model `ARC478A110`, Daikin2 IR protocol) using an **M5Stack StickS3** and an **M5Stack IR Unit**.

### Features

- Toggle between **Heat (暖房, 22.5 °C)** and **Stop (停止)** with a single press of `BtnA`
- Standalone battery operation without a USB connection
- Compact hex representation of the 3-frame Daikin2 IR payload (11-pulse wakeup + 160-bit and 152-bit data frames)

### Hardware

- **Controller:** M5Stack StickS3 (ESP32-S3)
- **IR Transmitter:** M5Stack IR Unit connected via the Grove port (`TX: GPIO 9`, `RX: GPIO 10`)
- **Target Device:** Daikin AC (`ARC478A110`)

### Technical Notes (StickS3 & Daikin2)

- **Grove 5V Power:** `M5.Power.setExtOutput(True)` is required on the StickS3 to supply 5V to the external IR Unit, especially on battery power.
- **RMT Channel Stability:** Calling `tx.deinit()` before initializing `esp32.RMT(2, ...)` prevents the RMT hardware channel from locking up across repeated runs in UIFlow 2.0.
- **Timing Precision:** `gc.disable()` is used during transmission to preserve accurate 38 kHz carrier pulses (`3500 µs` / `1728 µs` headers, `460 µs` bit pulses) and microsecond inter-frame pauses (`~25 ms` and `~35 ms`).

### Setup & Usage

1. Open UIFlow 2.0 and connect your M5Stack StickS3.
2. Copy the code from `main.py` into the Python editor.
3. Click **Run Always** to store the script permanently in flash memory.
4. Point the IR Unit at your Daikin AC and press `BtnA` to alternate between **Heat** and **Stop**.

> **Battery tip:** Because the main loop and 5V Grove output remain active while powered on, hold the side power button for ~6 seconds to turn the StickS3 completely off when not in use.

### Acknowledgments & License

- Built with AI assistance.
- Licensed under the [MIT License](LICENSE).

---

## Deutsch

MicroPython-Skript (UIFlow 2.0) zur Steuerung einer Daikin-Klimaanlage (Fernbedienung `ARC478A110`, Daikin2-IR-Protokoll) über einen **M5Stack StickS3** und eine **M5Stack IR Unit**.

### Funktionen

- Wechsel zwischen **Heizen (暖房, 22,5 °C)** und **Stopp (停止)** mit einem Druck auf `BtnA`
- Eigenständiger Akkubetrieb ohne USB-Verbindung
- Kompakte Hex-Darstellung des dreiteiligen Daikin2-IR-Signals (11-Puls-Wakeup + 160-Bit- und 152-Bit-Datenblöcke)

### Hardware

- **Controller:** M5Stack StickS3 (ESP32-S3)
- **IR-Sender:** M5Stack IR Unit am Grove-Port (`TX: GPIO 9`, `RX: GPIO 10`)
- **Zielgerät:** Daikin-Klimaanlage (`ARC478A110`)

### Technische Hinweise (StickS3 & Daikin2)

- **5V-Grove-Stromversorgung:** Auf dem StickS3 ist `M5.Power.setExtOutput(True)` erforderlich, damit die externe IR-Unit – insbesondere im Akkubetrieb – zuverlässig mit 5 V versorgt wird.
- **RMT-Kanal-Stabilität:** Der Aufruf von `tx.deinit()` vor der Initialisierung von `esp32.RMT(2, ...)` verhindert, dass der RMT-Hardwarekanal bei wiederholten Starts in UIFlow 2.0 blockiert.
- **Timing-Präzision:** Während des Sendens wird `gc.disable()` genutzt, um exakte 38-kHz-Trägerpulse (`3500 µs` / `1728 µs` Header, `460 µs` Bit-Pulse) und mikrosekundengenaue Pausen zwischen den Blöcken (`~25 ms` und `~35 ms`) einzuhalten.

### Einrichtung & Nutzung

1. UIFlow 2.0 öffnen und den M5Stack StickS3 verbinden.
2. Den Code aus `main.py` in den Python-Editor kopieren.
3. Auf **Run Always** klicken, um das Skript dauerhaft im Flash-Speicher abzulegen.
4. Die IR-Unit auf die Daikin-Klimaanlage richten und `BtnA` drücken, um abwechselnd **Heizen** und **Stopp** zu senden.

> **Akku-Tipp:** Da die Endlosschleife und der 5V-Grove-Ausgang im Betrieb dauerhaft aktiv bleiben, halte die seitliche Power-Taste ca. 6 Sekunden gedrückt, um den StickS3 bei Nichtgebrauch komplett auszuschalten.

### Hinweise & Lizenz

- Mit KI-Unterstützung erstellt.
- Lizenziert unter der [MIT License](LICENSE).
