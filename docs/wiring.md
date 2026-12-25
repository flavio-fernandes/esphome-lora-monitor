# Wiring: measuring the battery

[Back to the README](../README.md)

SHED can only measure small voltages, so this little circuit divides the battery's voltage by 11: 12.7 V becomes about 1.15 V. It is two resistors and a capacitor.

![Battery plus goes through a fuse and the 330k resistor R1 to a middle point. D0 on SHED connects to that point. The 33k resistor R2 and the 100 nF capacitor C1 go from it to GND on SHED.](../images/diagrams/circuit.png)

**Only one wire goes to the battery**, to its positive terminal. The negative side comes through SHED's USB cable, which works when SHED's USB power comes from *that same battery* through an adapter that shares its ground. You will check that in test 3. With a single wire there is no way to swap plus and minus and short the battery through your board.

> [!CAUTION]
> - **Never connect 12 V straight to SHED.** Do every test below first.
> - A lead-acid battery gives off explosive hydrogen while it charges. Keep the electronics and the fuse away from its vents, and take the fuse out before you connect or disconnect anything.
> - Keep the wire between the battery and the fuse short and insulated. Nothing protects that piece.

## Build it

**First, check the resistors with a meter.** They look almost the same. Swapping them would send about 11.5 V to SHED.

- 330k: orange, orange, black, **orange**, brown (or orange, orange, **yellow**, on resistors with four bands)
- 33k: orange, orange, black, **red**, brown (or orange, orange, **orange**)

None of the three parts minds which way round it goes.

### On plain perfboard

![Layout for perfboard](../images/voltage-board-layout.png)

### On the Adafruit Perma-Proto

The board's holes A to E are joined for each number, like a breadboard, so there is less to solder:

| Part | From | To |
|---|---|---|
| Battery wire, after the fuse | the red (+) rail | |
| R1, 330k | the red (+) rail | A12 |
| R2, 33k | B12 | B17 |
| C1, 100 nF | C12 | C17 |
| Red wire to SHED's **D0** | D12 | |
| Black wire to SHED's **GND** | D17 | |

![Ours, from the front](../images/voltage-board-front.jpg)

![And from the back](../images/voltage-board-back.jpg)

Once it has passed the tests below, cover the bare 12 V joints with liquid electrical tape or something similar. Let it dry before you connect power.

## Test 1: with a meter, nothing connected

| Measure between | Expect |
|---|---|
| Red wire and black wire | about 33 kΩ |
| Battery wire and red wire | about 330 kΩ |

Close to zero anywhere means a short. The two numbers swapped means the resistors are swapped.

## Test 2: with a 9 V battery, still without SHED

1. Connect the 9 V battery: **+** to the battery wire, **-** to the black wire.
2. Measure between the red and black wires. Expect the battery's voltage divided by 11, so about **0.8 V**.

Above 1.5 V? Stop, and check the resistors.

## Connect it to SHED

SHED is two boards stacked together. **Work on the lower one, the XIAO: the board with the USB port.** Unplug everything and turn SHED over, so the header pins point up at you. The name of each pin is printed next to it:

<img src="../images/shed-pins.png" alt="The underside of the XIAO. D0 is the first pin beside the USB port on one side. On the other side the first pin is VUSB, which is 5 V, and GND is the second." width="560">

- **Red to D0.** Solder it to the side of the pin.
- **Black to GND**, the same way.

Here is ours, with the red wire on the D0 pin. (Our black wire goes to a hole marked GND on the top board. That works too, because GND is shared.)

![The red wire on the D0 pin of the lower board](../images/shed-d0-wire.jpg)

> [!WARNING]
> **The top board has no D0.** Where the two boards line up, the top one has a hole marked **DIO1**, which belongs to the radio. We soldered to it by mistake, so you don't have to.

Check with the meter on beep: red should beep to D0, and **not** to DIO1, GND or 5V.

Now connect the 9 V battery again and plug SHED into USB. Home Assistant should show about 9 V.

## Test 3: at the real battery

1. Plug in the USB power that SHED will use, but not SHED itself. Measure from the battery's **positive terminal** to the **metal shell of the USB plug**. Expect the battery's full voltage. If you see anything else, the ground is not shared: **stop, because the single wire won't work with that supply.**
2. With the fuse **out**, connect the battery wire to the positive terminal.
3. Hold the black wire on that same USB shell and put the fuse in. Between red and black you should see about **1.15 V** for a 12.7 V battery, and never more than 1.5 V.
4. Take the fuse out, connect SHED, plug in its USB, and put the fuse back.

## Calibrate

Ours read about 1% low before this, which is 0.1 V on a 12 V battery.

1. For a reading every minute, set **Sleep override time** to 1, turn on **Sleep override**, and unplug and replug SHED.
2. Measure the voltage with a **multimeter**, to two decimals. Don't trust the display on a power supply: ours was off by more than the error we were trying to fix.
3. Work out:

   `voltage on the meter ÷ "D0 voltage" in Home Assistant`

4. Put the result in `dev_ratio` in `esphome/house.yaml` and update HOUSE over Wi-Fi. SHED can stay where it is.
5. Turn **Sleep override** off again.

Have an adjustable supply? Do it at three voltages between 11 and 14.5 V and use the average. Ours came out within 0.3% of each other.

## Reading the numbers

For a resting 12 V lead-acid battery, roughly 12.6 V and up is full, and around 12.1 V is half charged. Temperature, charging and load all shift that, so treat it as a guide.
