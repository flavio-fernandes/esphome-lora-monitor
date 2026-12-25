# ESPHome LoRa Monitor

**Keep an eye on a battery that is far beyond your Wi-Fi, right from Home Assistant.**

A small battery-side node wakes up, measures the voltage, sends it by LoRa radio and goes back to sleep. A second board in your house listens and passes it on to Home Assistant. No cloud, no gateway, no subscription. Just ESPHome on two inexpensive boards.

![The two boards, the voltage circuit and a printed case](images/hero.jpg)

## Why you might like it

- **Reaches where Wi-Fi can't.** Ours got every packet through from inside a closed shed roughly 500 ft (150 m) from the house, with the small antennas that come in the box.
- **Sips power.** The node is awake for about half a second every 20 minutes.
- **It's all ESPHome.** Two YAML files, built-in components, no custom protocol to maintain.
- **Private.** Every packet is encrypted, and each node has its own key.
- **Honest.** If readings stop, Home Assistant says so. It never shows you an old voltage as if it were new.
- **Room to grow.** Add more nodes by copying one block of YAML.

## How it works

```mermaid
flowchart LR
    subgraph far["Far away: no Wi-Fi"]
        B["12 V battery"] -->|"divided by 11"| S["<b>SHED</b><br/>XIAO ESP32-S3<br/>+ Wio-SX1262"]
        P["5 V USB power"] --> S
    end
    subgraph home["At home"]
        H["<b>HOUSE</b><br/>XIAO ESP32-S3<br/>+ Wio-SX1262"] -->|"Wi-Fi"| A["Home Assistant"]
    end
    S <-->|"LoRa 915 MHz<br/>encrypted"| H
```

We call the two boards **SHED** (the one by the battery) and **HOUSE** (the one that listens). They are identical; only the firmware differs.

In Home Assistant, HOUSE appears as **LoRa House**, and SHED appears as its own device, **Shed battery**, connected through it.

![SHED and its voltage circuit in the printed case](images/shed-open.jpg)

## What you need

- Two [Seeed Studio XIAO ESP32-S3 + Wio-SX1262 kits](https://www.seeedstudio.com/Wio-SX1262-with-XIAO-ESP32S3-p-5982.html)
- Two resistors, a capacitor, a fuse and a scrap of perfboard
- Two USB-C cables and 5 V supplies
- Optional: a 3D printer for the cases

The full list, with what to check before you buy, is in **[Parts](docs/parts.md)**.

> [!IMPORTANT]
> The radio settings here are for places that allow **902-928 MHz**, such as the US and Canada. Elsewhere, set the right frequency for your country first: see [Radio settings](docs/firmware.md#radio-settings).

## Get going

You can do steps 1 to 5 at your desk, before you solder anything.

### 1. Put the boards together

Press each Wio-SX1262 onto its XIAO, then clip the narrow **860-930M** antenna onto the Wio-SX1262. HOUSE also gets the wide **2.4G** antenna, which clips onto the XIAO *before* the boards go together.

> [!CAUTION]
> **Never power a board without its LoRa antenna.** Transmitting without one can damage the radio.

### 2. Get the files and make your keys

```bash
git clone https://github.com/flavio-fernandes/esphome-lora-monitor.git
```

```bash
cd esphome-lora-monitor
```

```bash
./esphome/generate_secrets.sh
```

It asks for your Wi-Fi, makes every key at random, and saves them all in `esphome/secrets.yaml`. That file stays on your computer: git ignores it.

### 3. Start Home Assistant and ESPHome

Already running both? Copy everything inside `esphome/` into your ESPHome folder and skip to step 4. If you already have a `secrets.yaml` there, add the new lines to it instead of replacing it.

Otherwise, with [Docker](https://docs.docker.com/get-started/get-docker/) installed, this starts a pair to play with:

```bash
docker compose up -d
```

- Home Assistant: <http://localhost:8123> (create an account the first time)
- ESPHome: <http://localhost:6052>

### 4. Load the firmware

For **house.yaml** first, then **shed.yaml**:

1. In ESPHome, choose **Install** for the device, then **Download firmware**, and pick **Factory image**. The first build takes several minutes.
2. Plug the board into your computer and open <https://web.esphome.io> in Chrome or Edge.
3. Click **Connect**, choose the board, then **Install**, and pick the file you downloaded.

Board not listed? Hold its tiny **B** button while you plug it in. More help is in [Troubleshooting](docs/troubleshooting.md).

### 5. Add it to Home Assistant

1. Find HOUSE's address: look for **lora-house** in your router's list of devices.
2. In Home Assistant, go to **Settings > Devices & services > Add integration > ESPHome**, and enter that address.
3. When it asks for the encryption key, paste `api_encryption_key` from `esphome/secrets.yaml`.

Unplug SHED and plug it in again. Within seconds, **Shed battery** should show a reading. Until the circuit is connected the voltage is meaningless, but it proves that the radios, the keys and Home Assistant all work.

### 6. Measure a real battery

Build the little three-part circuit and test it, step by step, with **[Wiring](docs/wiring.md)**. A 9 V battery is all you need to try it safely at your desk.

### 7. Box it up

Print the cases with **[Enclosures](docs/enclosures.md)**, then put SHED in its new home.

## What you get in Home Assistant

![The Shed battery device in Home Assistant, reading 11.98 V](images/ha-shed-battery.png)

| On **Shed battery** | |
|---|---|
| Battery voltage | The reading. Turns "unknown" when it is too old |
| No recent reading | Turns on after three missed readings. Good for an alert |
| Sleep override, its time, and when it ends | Ask SHED to report more or less often for a while |
| LoRa signal and SNR | How well HOUSE hears SHED |
| Power losses, missed readings, minutes since last reading | For finding trouble |
| D0 voltage, wake count, last awake and sleep time | For calibrating and the curious |

**LoRa House** adds Wi-Fi details, uptime and a restart button.

## How far along is it?

| | |
|---|---|
| Two-way encrypted radio, sleep, sleep override, Home Assistant, updates over Wi-Fi | **Working** on real boards |
| Range from a closed shed, about 500 ft | **Passed:** 143 packets in a row, none missed |
| Overnight run measuring a 9 V battery | **Passed:** 26 readings in a row, steady within 0.04 V |
| Both cases | **Printed**, and everything fits |
| Living in the shed, on its own 12 V battery | **Next up** |

## Find your way around

| | |
|---|---|
| [docs/parts.md](docs/parts.md) | What to buy, and what to look out for |
| [docs/wiring.md](docs/wiring.md) | Build and test the voltage circuit |
| [docs/firmware.md](docs/firmware.md) | How it works, sleep times, radio settings, adding nodes, updating, security |
| [docs/enclosures.md](docs/enclosures.md) | Print and assemble the cases |
| [docs/troubleshooting.md](docs/troubleshooting.md) | When something doesn't work |
| [esphome/](esphome/) | The firmware |
| [enclosures/](enclosures/) | STL files to print, STEP files to edit, and the script that makes them |

## Thanks

To the [ESPHome](https://esphome.io) team, whose [SX126x](https://esphome.io/components/sx126x/) and [packet transport](https://esphome.io/components/packet_transport/) components do the heavy lifting. To [Seeed Studio](https://wiki.seeedstudio.com/wio_sx1262_with_xiao_esp32s3_kit/) for the boards. And to [Meshtastic](https://github.com/meshtastic/firmware), whose public board definition gave us the pin numbers. This project is plain LoRa and does not talk to Meshtastic devices.

Built with a lot of help from [Claude Code](https://claude.com/claude-code).

## License

[MIT](LICENSE). Use it, change it, share it. You are working with batteries and wiring, so please read the safety notes in [Wiring](docs/wiring.md): what you build is at your own risk.
