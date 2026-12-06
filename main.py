import time, gc, esp32
from machine import Pin
import M5
from M5 import BtnA

try:
    tx.deinit()
except:
    pass

M5.begin()
M5.Speaker.end()
M5.Power.setExtOutput(True)

tx = esp32.RMT(2, pin=Pin(9), clock_div=80, tx_carrier=(38000, 50, 1))

CMD_HEIZEN = (160, "11da270002000000001000000100400000000065", 152, "11da270000492d003f000006600000c30000f0", 24990, 34998)
CMD_STOPP  = (160, "11da2700020000000002008001004000000000d7", 152, "11da270000482d003f000006600000c30000ef", 24983, 35000)

WAKEUP_BLOCK = [430] * 11
DISPLAY_MS = 5000

def unpack_block(n_bits, hex_str):
    f = [3500, 1728]
    bit_idx = 0
    for i in range(0, len(hex_str), 2):
        b = int(hex_str[i:i+2], 16)
        for j in range(8):
            if bit_idx >= n_bits:
                break
            f.append(460)
            f.append(1270 if (b & (1 << j)) else 400)
            bit_idx += 1
    f.append(460)
    return f

def build_frames(cmd):
    n1, h1, n2, h2, p1, p2 = cmd
    return [WAKEUP_BLOCK, unpack_block(n1, h1), unpack_block(n2, h2)], [p1, p2]

frames_heizen, pauses_heizen = build_frames(CMD_HEIZEN)
frames_stopp,  pauses_stopp  = build_frames(CMD_STOPP)

def send_ir(frames, pauses):
    gc.disable()
    for i, f in enumerate(frames):
        tx.write_pulses(f, 1)
        while not tx.wait_done():
            time.sleep_us(100)
        if i < len(pauses):
            time.sleep_us(pauses[i])
    gc.enable()

def draw_centered(text, y, size, fg, bg):
    w = M5.Display.width()
    x = max(4, (w - len(text) * 6 * size) // 2)
    M5.Display.setTextSize(size)
    M5.Display.setTextColor(fg, bg)
    M5.Display.setCursor(x, y)
    M5.Display.print(text)

def update_display(status):
    M5.Display.setBrightness(100)
    if status == "HEIZEN":
        bg = 0xC83200
        M5.Display.fillScreen(bg)
        draw_centered("DAIKIN", 28, 2, 0xFFE0C0, bg)
        draw_centered("HEIZEN", 92, 3, 0xFFFFFF, bg)
        draw_centered("22.5 C", 136, 2, 0xFFFFFF, bg)
        draw_centered("BtnA: AUS", 195, 2, 0xFFE0C0, bg)
    elif status == "STOPP":
        bg = 0x003B8E
        M5.Display.fillScreen(bg)
        draw_centered("DAIKIN", 28, 2, 0xB0D4FF, bg)
        draw_centered("STOPP", 92, 3, 0xFFFFFF, bg)
        draw_centered("AUS", 136, 2, 0xFFFFFF, bg)
        draw_centered("BtnA: AN", 195, 2, 0xB0D4FF, bg)
    else:
        bg = 0x181818
        M5.Display.fillScreen(bg)
        draw_centered("DAIKIN", 28, 2, 0xAAAAAA, bg)
        draw_centered("BEREIT", 96, 3, 0x00E676, bg)
        draw_centered("BtnA: AN", 195, 2, 0xAAAAAA, bg)

def hide_display():
    M5.Display.fillScreen(0x000000)
    M5.Display.setBrightness(0)

heizen_aktiv = False
update_display("BEREIT")
display_on = True
display_timer = time.ticks_ms()
print("Bereit! BtnA drücken -> wechselt zwischen HEIZEN und STOPP.")

while True:
    M5.update()
    if BtnA.wasPressed():
        if not heizen_aktiv:
            print("Sende: HEIZEN (暖房)")
            send_ir(frames_heizen, pauses_heizen)
            heizen_aktiv = True
            update_display("HEIZEN")
        else:
            print("Sende: STOPP (停止)")
            send_ir(frames_stopp, pauses_stopp)
            heizen_aktiv = False
            update_display("STOPP")
        display_on = True
        display_timer = time.ticks_ms()

    if display_on and time.ticks_diff(time.ticks_ms(), display_timer) >= DISPLAY_MS:
        hide_display()
        display_on = False

    time.sleep_ms(20)
