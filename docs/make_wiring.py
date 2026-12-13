"""Draws the assembly diagram: writes wiring.svg next to this file."""

from pathlib import Path

W, H = 1123, 794  # A4 landscape at 96 dpi
BLUE = "#1414d8"
out = []


def rect(x, y, w, h, fill="none", stroke="none", sw=1, rx=0, extra=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
               f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def circle(x, y, r, fill, stroke="none", sw=1):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, color, sw=1, extra=""):
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" {extra}/>')


def text(x, y, s, size=12, color="#000", anchor="start", bold=True, extra=""):
    weight = "bold" if bold else "normal"
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
               f'font-weight="{weight}" {extra}>{s}</text>')


def label(x, y, s, size=12, anchor="start"):
    text(x, y, s, size, "#000", anchor)


def wire(points, color, sw=4):
    d = " ".join(f"{x},{y}" for x, y in points)
    out.append(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')
    for x, y in (points[0], points[-1]):
        circle(x, y, 5, color)


def frame():
    rect(0, 0, W, H, "#fff")
    rect(14, 14, W - 28, H - 28, stroke="#8b1a1a")
    rect(28, 28, W - 56, H - 56, stroke="#8b1a1a")
    step = (W - 56) / 5
    for i in range(5):
        for y in (25, H - 17):
            text(28 + step * i + step / 2, y, i + 1, 9, "#8b1a1a", "middle", False)
        for y1, y2 in ((14, 28), (H - 28, H - 14)):
            line(28 + step * (i + 1), y1, 28 + step * (i + 1), y2, "#8b1a1a")
    step = (H - 56) / 4
    for i, letter in enumerate("ABCD"):
        for x in (21, W - 21):
            text(x, 28 + step * i + step / 2, letter, 9, "#8b1a1a", "middle", False)
        if i < 3:
            for x1, x2 in ((14, 28), (W - 28, W - 14)):
                line(x1, 28 + step * (i + 1), x2, 28 + step * (i + 1), "#8b1a1a")


def title():
    text(W / 2, 112, "ALARM RFID READER", 52, anchor="middle")


ROW = [255 + i * 23 for i in range(15)]
LEFT = ["A0", "G", "VU", "S3", "S2", "S1", "SC", "S0", "SK", "GND", "3V3", "EN", "RST", "GND", "VIN"]
RIGHT = ["D0", "D1", "D2", "D3", "D4", "3V3", "GND", "D5", "D6", "D7", "D8", "RX", "TX", "GND", "3V3"]


def nodemcu():
    rect(440, 195, 220, 448, "#1c1c22", "#000", 2, 6)
    # ESP-12E module with its antenna
    rect(500, 202, 100, 130, "#14213d", "#444")
    out.append('<path d="M510 226 V210 H524 V226 H538 V210 H552 V226 H566 V210 H580 V226 H590" '
               'fill="none" stroke="#c9a227" stroke-width="3"/>')
    rect(512, 236, 76, 88, "#c3c7cc", "#777", 1, 3)
    text(550, 278, "ESP-12E", 12, anchor="middle")
    text(550, 294, "ESP8266", 10, anchor="middle", bold=False)
    # USB connector and buttons
    rect(525, 612, 50, 34, "#c9ccd1", "#666", 1, 3)
    for x, name in ((458, "RST"), (618, "FLASH")):
        rect(x, 596, 24, 24, "#ddd", "#555", 1, 2)
        circle(x + 12, 608, 7, "#222")
        text(x + 12, 632, name, 7, "#fff", "middle")
    for y, left, right in zip(ROW, LEFT, RIGHT):
        circle(455, y, 6, "#d4af37")
        circle(645, y, 6, "#d4af37")
        text(466, y + 4, left, 10, "#fff")
        text(634, y + 4, right, 10, "#fff", "end")
    text(550, 180, "NodeMCU V3 LoLin (ESP8266)", 13, anchor="middle")


RC = {"SDA": 250, "SCK": 276, "MOSI": 302, "MISO": 328, "IRQ": 354, "GND": 380, "RST": 406, "3.3V": 432}


def reader():
    rect(828, 225, 172, 232, "#1747a6", "#0b2c6b", 2, 6)
    for x, y in ((890, 236), (988, 236), (890, 446), (988, 446)):
        circle(x, y, 6, "#fff", "#c9a227", 3)
    for i in range(4):
        rect(918 + i * 7, 250 + i * 7, 70 - i * 14, 182 - i * 14, stroke="#cfd8ff", sw=2, rx=10)
    rect(884, 320, 26, 26, "#111")
    rect(882, 372, 30, 14, "#c9ccd1", "#666", 1, 7)
    for name, y in RC.items():
        circle(842, y, 6, "#d4af37")
        text(853, y + 4, name, 10, "#fff")
    text(914, 214, "MFRC522 RFID 13.56 MHz", 13, anchor="middle")
    text(914, 476, "3.3 V only", 12, "#d00000", "middle")
    for name in ("IRQ", "RST"):
        y = RC[name]
        line(842, y, 806, y, "#888", 2, 'stroke-dasharray="4 3"')
        text(802, y + 4, "NC", 10, "#666", "end")
    # card and key fob
    rect(1018, 262, 62, 92, "#f4f4f4", "#555", 2, 7)
    for r in (8, 15, 22):
        out.append(f'<path d="M{1040} {308 - r} A{r} {r} 0 0 1 {1040} {308 + r}" fill="none" stroke="#555" stroke-width="2"/>')
    text(1045, 370, "TAG CARD", 9, anchor="middle")
    circle(1049, 408, 24, "#1d4ed8", "#0b2c6b", 2)
    circle(1049, 408, 9, "#fff", "#0b2c6b", 2)
    circle(1049, 438, 10, "none", "#999", 3)
    text(1036, 464, "KEY FOB", 9, anchor="middle")


def led(x, color, dark):
    """LED with legs ending at y=574: cathode left, anode right."""
    line(x - 12, 536, x - 12, 574, "#999", 3)
    line(x + 12, 536, x + 12, 574, "#999", 3)
    out.append(f'<path d="M{x - 19} 536 V510 A19 19 0 0 1 {x + 19} 510 V536 Z" fill="{color}" stroke="{dark}" stroke-width="2"/>')
    rect(x - 22, 534, 44, 7, color, dark, 2)
    out.append(f'<path d="M{x - 10} 512 A10 10 0 0 1 {x - 2} 502" fill="none" stroke="#fff" stroke-width="3"/>')
    text(x - 22, 566, "K", 11, anchor="middle")
    text(x + 22, 566, "A", 11, anchor="middle")


def resistor(x, y, name):
    line(x, y, x + 64, y, "#999", 3)
    rect(x + 10, y - 9, 44, 18, "#e3c99a", "#8a6d3b", 1, 7)
    for dx, c in ((17, "#d35400"), (25, "#d35400"), (33, "#6b3a10"), (44, "#c9a227")):
        rect(x + dx, y - 9, 4, 18, c)
    text(x + 32, y - 13, f"{name} 220-330 &#8486;", 10, anchor="middle")


def power():
    # AC-DC module
    rect(215, 505, 135, 110, "#1f7a3d", "#0e4a22", 2, 4)
    rect(262, 522, 52, 58, "#e0b21f", "#8a6d0b", 2, 3)
    rect(236, 588, 46, 18, "#2456c8", "#12306e", 1, 2)
    circle(327, 596, 13, "#222", "#999", 2)
    circle(326, 522, 10, "#222", "#999", 2)
    for y, name in ((530, "AC"), (590, "AC")):
        circle(227, y, 6, "#d4af37")
        text(237, y + 4, name, 10, "#fff")
    for y, name in ((542, "GND"), (568, "+5V")):
        circle(338, y, 6, "#d4af37")
        text(330, y + 4, name, 10, "#fff", "end")
    label(282, 490, "ISOLATED 5 V 0.7 A SUPPLY", 11, "middle")
    # mains terminal
    rect(62, 510, 44, 100, "#2f9e44", "#14532d", 2, 3)
    for y, name in ((530, "L"), (590, "N")):
        circle(84, y, 10, "#c9ccd1", "#555", 2)
        line(78, y - 5, 90, y + 5, "#555", 2)
        text(52, y + 5, name, 16, anchor="middle")
    label(108, 490, "MAINS 230 V AC", 12, "middle")
    wire([(84, 590), (227, 590)], "#1f4fd1", 5)
    wire([(84, 530), (227, 530)], "#7a4419", 5)
    # suggested fuse, not fitted on the original
    rect(128, 518, 62, 24, "#fff", "#d00000", 2, 4, 'stroke-dasharray="5 3"')
    line(135, 530, 183, 530, "#7a4419", 2)
    label(159, 628, "Suggested fuse T500mA", 10, "middle")
    text(159, 642, "not fitted on the original", 9, "#d00000", "middle")
    # warning
    rect(52, 678, 250, 62, "#fff4cc", "#d00000", 2, 6)
    out.append('<path d="M82 688 L104 728 H60 Z" fill="#ffd400" stroke="#000" stroke-width="2"/>')
    text(82, 723, "!", 24, anchor="middle")
    text(114, 708, "DANGER: 230 V", 13, "#d00000")
    text(114, 726, "Unplug before touching", 10)


def table():
    label(62, 214, "CONNECTIONS", 13)
    rows = [("NodeMCU", "Goes to"), ("D0", "RC522 SCK"), ("D1", "RC522 MOSI"), ("D2", "RC522 MISO"),
            ("D3", "RC522 SDA (CS)"), ("3V3", "RC522 3.3V"), ("GND", "RC522 GND"), ("D4", "Green LED"),
            ("D5", "Red LED"), ("VIN", "+5V")]
    for i, (a, b) in enumerate(rows):
        y = 224 + i * 21
        rect(62, y, 70, 21, "#eee" if i == 0 else "#fff", "#555")
        rect(132, y, 150, 21, "#eee" if i == 0 else "#fff", "#555")
        text(97, y + 15, a, 11, anchor="middle")
        text(140, y + 15, b, 11, bold=i == 0)


def wiring():
    # reader
    wire([(645, ROW[0]), (720, ROW[0]), (720, RC["SCK"]), (842, RC["SCK"])], "#d9b800")
    wire([(645, ROW[1]), (705, ROW[1]), (705, RC["MOSI"]), (842, RC["MOSI"])], "#00b31a")
    wire([(645, ROW[2]), (690, ROW[2]), (690, RC["MISO"]), (842, RC["MISO"])], "#1565ff")
    wire([(645, ROW[3]), (748, ROW[3]), (748, RC["SDA"]), (842, RC["SDA"])], "#ff8c00")
    wire([(645, ROW[5]), (765, ROW[5]), (765, RC["3.3V"]), (842, RC["3.3V"])], "#ff4fd8")
    wire([(645, ROW[6]), (782, ROW[6]), (782, RC["GND"]), (842, RC["GND"])], "#000")
    # LEDs: green on D4, red on D5, common ground
    wire([(645, ROW[4]), (684, ROW[4]), (684, 610), (700, 610)], "#7ccf00")
    resistor(700, 610, "R1")
    wire([(764, 610), (862, 610), (862, 574)], "#7ccf00")
    wire([(645, ROW[7]), (672, ROW[7]), (672, 650), (700, 650)], "#e00000")
    resistor(700, 650, "R2")
    wire([(764, 650), (992, 650), (992, 574)], "#e00000")
    wire([(645, ROW[13]), (660, ROW[13]), (660, 690), (968, 690), (968, 574)], "#000")
    wire([(838, 574), (838, 690)], "#000")
    # supply
    wire([(338, 568), (380, 568), (380, ROW[14]), (455, ROW[14])], "#e00000")
    wire([(338, 542), (400, 542), (400, ROW[13]), (455, ROW[13])], "#000")
    text(410, ROW[14] + 18, "+5V", 12)
    text(410, ROW[13] - 8, "GND", 12)


def led_labels():
    label(898, 520, "GREEN", 11)
    label(898, 538, "Disarmed", 10)
    label(1028, 520, "RED", 11)
    label(1028, 538, "Armed", 10)


def title_block():
    x, y = 780, 708
    rect(x, y, 315, 58, stroke="#8b1a1a")
    line(x, y + 24, x + 315, y + 24, "#8b1a1a")
    line(x, y + 41, x + 315, y + 41, "#8b1a1a")
    line(x + 250, y, x + 250, y + 58, "#8b1a1a")
    text(x + 8, y + 16, "TITLE:", 9, "#8b1a1a", bold=False)
    text(x + 145, y + 17, "RFID ALARM READER", 13, anchor="middle")
    text(x + 258, y + 16, "REV: 1.0", 10, BLUE, bold=False)
    text(x + 8, y + 36, "Project: github.com/Boogs77", 10, bold=False)
    text(x + 258, y + 36, "Sheet: 1/1", 10, bold=False)
    text(x + 8, y + 53, "Date: 2026-12-13", 10, bold=False)
    text(x + 120, y + 53, "Drawn by: Boogs77", 10, bold=False)


frame()
title()
table()
nodemcu()
reader()
led(850, "#35c94a", "#0f7a22")
led(980, "#ff4136", "#a3140c")
power()
wiring()
led_labels()
title_block()

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="Verdana, DejaVu Sans, sans-serif">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_name("wiring.svg").write_text(svg, encoding="utf-8")
