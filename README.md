# RFID alarm reader

A small wall reader for a Home Assistant alarm: hold a tag or a key fob near it and Home Assistant
receives the scan. Two LEDs show whether the alarm is armed or disarmed. It runs
[ESPHome](https://esphome.io/).

![Assembly diagram](docs/wiring.png)

The same diagram as vector file: [`docs/wiring.svg`](docs/wiring.svg). The layout follows the style of the assembly diagrams by
[Survival Hacking](https://github.com/SurvivalHacking).

## Parts

| Qty | Part |
|---|---|
| 1 | NodeMCU V3 LoLin (ESP8266), the wider board |
| 1 | MFRC522 RFID module, 13.56 MHz, with tags |
| 1 | isolated AC-DC module, 85-265 V AC to 5 V 700 mA |
| 1 | green LED and 1 red LED |
| 2 | resistors, 220 to 330 ohm |
| 1 | T500 mA fuse on the live wire (suggested, **not fitted** on the original) |

## Wiring

| NodeMCU | Goes to |
|---|---|
| D0 | RC522 SCK |
| D1 | RC522 MOSI |
| D2 | RC522 MISO |
| D3 | RC522 SDA (CS) |
| 3V3 | RC522 3.3V |
| GND | RC522 GND, LED cathodes, supply GND |
| D4 | resistor, green LED |
| D5 | resistor, red LED |
| VIN | supply +5 V |

RC522 RST and IRQ are not connected.

**D4 is a boot pin (GPIO2).** An LED to ground on it can keep some boards from starting. It works
on the original; if yours does not boot, try with the LED disconnected.

## Mains voltage

The supply module is connected to 230 V. Unplug before touching it, use a closed insulating box,
keep the mains wires away from the low-voltage side, and have it done by someone qualified.

## Firmware

[`esphome/rfid-alarm.yaml`](esphome/rfid-alarm.yaml) is the configuration running on the device,
without passwords, network address and tag UIDs.

1. Copy `secrets.yaml.example` to `secrets.yaml` and fill it in.
2. Install it with ESPHome.
3. Hold a tag near the reader, copy the UID printed in the log into the `uid:` fields, install again.

Home Assistant gets a `tag_scanned` event for every tag. What a tag does (arm, disarm) and when
the LEDs light up is decided by automations in Home Assistant, which are not part of this
repository. The device reads `alarm_control_panel.home_alarm` and shows it on its web page; change
the entity name to yours.

The API is encrypted; the web page, the updates over WiFi and the fallback hotspot ask for a
password, and the web page does not accept firmware uploads. All secrets are in `secrets.yaml`.

A tag UID is not a secure key: cheap tags can be copied.

## License

Diagram and documentation: [CERN-OHL-P-2.0](LICENSE). Firmware: [MIT](esphome/LICENSE).

More devices: [esphome-projects](https://github.com/Boogs77/esphome-projects).
