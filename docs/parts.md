# Parts

[Back to the README](../README.md)

## The two boards

| Qty | Part | Notes |
|---:|---|---|
| 2 | [Seeed Studio XIAO ESP32-S3 + Wio-SX1262 kit](https://www.seeedstudio.com/Wio-SX1262-with-XIAO-ESP32S3-p-5982.html) | One for SHED, one for HOUSE. Each comes with a LoRa antenna and a Wi-Fi antenna |
| 2 | USB-C cable and 5 V supply | At least one cable must carry data, for loading the firmware |

Before you buy:

- **Get the version for the XIAO ESP32-S3.** Seeed also sells a Wio-SX1262 for the XIAO nRF52840, and it does not fit.
- **Ours came with header pins already soldered on.** The printed cases are made for that.
- Seeed describes the small LoRa antenna in the box as being for testing. It was good enough for us at about 500 ft. For longer distances, plan on a better one.
- Seeed's pages: [kit introduction](https://wiki.seeedstudio.com/wio_sx1262_with_xiao_esp32s3_kit/) and [XIAO ESP32-S3 guide](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/).

## The voltage circuit

| Qty | Part | Notes |
|---:|---|---|
| 1 | 330 kΩ resistor, 1/4 W | 1% is nice, but you can calibrate away the difference |
| 1 | 33 kΩ resistor, 1/4 W | |
| 1 | 100 nF ceramic capacitor | Usually marked **104** |
| 1 | Inline fuse holder and fuse | 1 A is ideal. 3 A is fine with 22 AWG wire or thicker |
| 1 | Perfboard | The shed case is made for the [Adafruit half-size Perma-Proto](https://www.adafruit.com/product/1609) |
| | 22 AWG wire or thicker | From the battery to the board |
| | Ring terminal or clamp | For the battery's positive terminal |
| | Thin hookup wire | From the board to SHED. A small plug in the middle makes life easier |

You will also want a **multimeter**, a soldering iron, and a **9 V battery** for testing.

## Power for SHED

SHED needs 5 V over USB, all the time.

**Watch out for supplies that switch themselves off.** SHED draws almost nothing while it sleeps, and many USB ports take that to mean "nothing plugged in". It happened to us with a power bank and with the USB port on a battery box. A USB adapter in a car lighter socket usually stays on. Test yours for an hour before you rely on it: "Power losses" in Home Assistant should not go up.

## For the cases

| Case | Screws |
|---|---|
| House | 4 x M3 x 35 mm with nuts, or 4 short #8 wood screws |
| Shed | 4 x M3 x 12 mm for the lid, 2 x M3 x 6 mm for the circuit board, 2 x #8 wood screws for the wall |

Also about 1 mm thick double-sided foam tape, to hold each board on its post. We picked [3M VHB 5952](https://www.amazon.com/3M-Heavy-Mounting-width-length/dp/B007Y7H5W8). Use thin strips, because it grips for good.
