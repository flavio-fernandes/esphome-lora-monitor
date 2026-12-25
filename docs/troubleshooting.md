# Troubleshooting

[Back to the README](../README.md)

## Loading the firmware

**My computer doesn't see the board.**
Try another USB cable first: many only carry power. Then hold the tiny **B** button on the XIAO while you plug it in, count to two, and let go. It is beside the USB port, on the right when the port points up. The radio board makes it hard to reach, so you can lift that off first. Unplug USB before you put it back.

**SHED was there a moment ago and now it's gone.**
It is asleep. Unplug it, plug it back in, and start within 60 seconds.

## No reading in Home Assistant

**Home Assistant can't add HOUSE.**
Check that HOUSE is on your network. It only uses 2.4 GHz Wi-Fi. Use its IP address, not its name, if Home Assistant runs in Docker.

**HOUSE is there, but Shed battery stays "unknown".**
HOUSE forgets old readings when it restarts, so wait for SHED's next wake, or unplug SHED and plug it in again. Still nothing? Check that:

- both boards were built with the same `secrets.yaml`
- both LoRa antennas are clipped on, to the **top** board
- the radio settings match, if you changed them

**It works on the desk but not from far away.**
Look at **LoRa SNR**. Move the antennas away from metal and lay them flat. Try the [radio test](firmware.md#try-a-location-first) in a few spots.

**It works, then goes silent after a minute or so.**
SHED's power supply probably switches itself off. If **Power losses** goes up each time you restore the power, that's it. See [Power for SHED](parts.md#power-for-shed).

## Strange voltages

**A number that makes no sense, with nothing connected.**
That's normal. D0 picks up noise when nothing is wired to it.

**About half of what it should be, or jumping around.**
Look for a loose ground first. That was it when ours read 4.4 V from a 9 V battery.

**Steady, but a little off.**
[Calibrate it](wiring.md#calibrate).

## Still stuck?

[Open an issue](https://github.com/flavio-fernandes/esphome-lora-monitor/issues) and tell us what you see. Please leave out your `secrets.yaml` and any `.bin` file.
