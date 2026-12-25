# Firmware

[Back to the README](../README.md)

| File in `esphome/` | What it is |
|---|---|
| `shed.yaml` | SHED, the battery node |
| `house.yaml` | HOUSE, the receiver |
| `common/xiao-sx1262.yaml` | Pins and radio settings, shared by both |
| `common/house-battery-device.yaml` | Everything HOUSE needs for one battery node |
| `common/shed_rtc.h` | The few values SHED remembers while it sleeps |
| `tests/` | A simple radio test, for your desk or for trying out a location |

## What happens at every wake

```mermaid
sequenceDiagram
    participant S as SHED
    participant H as HOUSE
    participant A as Home Assistant
    Note over S: wakes up, measures
    S->>H: reading + a fresh random number
    H->>A: battery voltage, signal...
    H->>S: the same random number + how long to sleep
    Note over S: sleeps
```

No answer within 0.4 seconds? SHED sends again, three times at most.

## How long SHED sleeps

| When | Sleep |
|---|---|
| Right after a power-up or reset | 3, then 5, then 10 seconds, so you see it working at once |
| When HOUSE asks for something else | that, between 10 seconds and 12 hours |
| Otherwise, or if HOUSE doesn't answer | **20 minutes** |

After a power-up or reset, SHED also stays awake for its first **60 seconds**. That is your chance to load new firmware.

### For a while: the sleep override

On the **Shed battery** device in Home Assistant:

<img src="../images/ha-sleep-override.png" alt="The sleep override settings" width="380">

| Setting | What it does | At first |
|---|---|---|
| **Sleep override** | The on/off switch | Off |
| **Sleep override time** | 1 to 720 minutes | 20 |
| **Sleep override ends after** | Hours until it switches itself off. 0 means never | 24 |

SHED hears about a change **at its next wake**, so undoing a 6-hour sleep can take 6 hours. HOUSE remembers these settings when it restarts, and the countdown starts over. SHED never remembers them: if it can't reach HOUSE, it sleeps its usual 20 minutes.

### For good

Change `sleep_time_s` in `shed.yaml` and `dev_sleep_s` in `house.yaml` to the same number, then update both boards.

## Radio settings

They are in `common/xiao-sx1262.yaml`, and **both boards must match**: 915.0 MHz, 500 kHz bandwidth, spreading factor 9, 14 dBm.

> [!IMPORTANT]
> **You are responsible for following your country's rules.** These settings are meant for the 902-928 MHz band in the US, where a transmitter that stays on one frequency needs a wide signal, which is why the bandwidth is 500 kHz. In Europe, for example, the usual band is around 868 MHz, with other limits on bandwidth, power and air time. The board covers 862 to 930 MHz.

For more range, raise the spreading factor or the power a little, if your rules allow it. More speed costs range, and the other way round.

### Try a location first

`tests/shed-radio.yaml` sends a counter every 10 seconds, and `tests/house-radio.yaml` prints what it hears, with a PASS or FAIL every 10 minutes. They need no Wi-Fi and no secrets.

```bash
docker compose run --rm esphome compile tests/shed-radio.yaml
```

```bash
docker compose run --rm esphome compile tests/house-radio.yaml
```

Load each file named `firmware.factory.bin` from under `esphome/tests/.esphome/build/` with <https://web.esphome.io>, which can also show you HOUSE's log. Watch the **snr** number: at these settings we expect trouble below about -12 dB.

## Add another battery node

Your existing nodes keep working and need no changes.

1. **Make a key** and add it to `esphome/secrets.yaml` as, say, `boat_lora_key`. Never reuse another node's key.

   ```bash
   openssl rand -base64 32
   ```

2. **Tell HOUSE.** In `house.yaml`, copy the `shed:` block under `packages:` and change every value:

   ```yaml
     boat: !include
       file: common/house-battery-device.yaml
       vars:
         dev: boat
         dev_name: Boat battery
         dev_node: lora-boat
         dev_key: !secret boat_lora_key
         dev_ratio: "11.0"
         dev_sleep_s: "1200"
   ```

3. **Make the node.** Copy `shed.yaml` to `boat.yaml`. Set `node_name: lora-boat`, use `boat_lora_key` in both places, and change the two `remote_id` lines from `shed_reply_...` to `boat_reply_...`.
4. Update HOUSE over Wi-Fi, then load `boat.yaml` onto the new board.

We have compiled a two-node HOUSE but have not run one with a second board yet. If you do, please tell us how it went!

## Update the boards

**HOUSE: over Wi-Fi.** In ESPHome, choose **Install**, then **On the network**. If ESPHome can't find HOUSE, which is common when it runs in Docker, open **Advanced options** there and type HOUSE's IP address.

Prefer the command line? Put HOUSE's IP address in place of `HOUSE_ADDRESS`:

```bash
docker compose run --rm esphome run house.yaml --no-logs --device HOUSE_ADDRESS
```

**SHED: over USB.** It has no Wi-Fi. Unplug it, plug it into your computer, and start loading within 60 seconds. While it sleeps, your computer can't see it.

## Security

| Link | Protection |
|---|---|
| LoRa, both ways | Encrypted, with a different key for each node. Old recorded packets are refused |
| Home Assistant, and updates over Wi-Fi | Encrypted with `api_encryption_key` |
| HOUSE's own fallback network | A password. It only appears when HOUSE can't join your Wi-Fi |

Good to know:

- All your keys live in `esphome/secrets.yaml`, which git ignores. **Back it up**, and never share it.
- **Never share a compiled `.bin` file.** Your keys are inside, and HOUSE's also holds your Wi-Fi password.
- Someone who takes a board could read the keys in it. That is why each node has its own.
- HOUSE forgets its packet counter when it restarts, so a recorded packet could be accepted once, until the next real one. The worst it could do is show a wrong voltage for a while.
- Anyone nearby can see that a node is sending, and its name. They can't read the values.

If a key leaks, make a new one and update both HOUSE and that node.
