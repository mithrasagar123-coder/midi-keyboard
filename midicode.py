# MIDI controller in plain CircuitPython without using KMK
import random
import time

import adafruit_midi
import analogio
import keypad
import neopixel
import rotaryio
import touchio
import usb_hid
import usb_midi
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode
from adafruit_midi.control_change import ControlChange
from adafruit_midi.note_off import NoteOff
from adafruit_midi.note_on import NoteOn
from microcontroller import pin
from rainbowio import colorwheel

# MIDI channels count from 0 here, so 0 is "channel 1"
NOTE_CHANNEL = 0
DRUM_CHANNEL = 9  # channel 10, the General MIDI percussion channel

midi = adafruit_midi.MIDI(midi_out=usb_midi.ports[1], out_channel=NOTE_CHANNEL)
consumer = ConsumerControl(usb_hid.devices)

# Touch pads: C major scale. Don't touch them during boot (calibration).
TOUCH_PINS = (pin.GPIO13, pin.GPIO12, pin.GPIO11, pin.GPIO10,
              pin.GPIO9, pin.GPIO8, pin.GPIO7)
TOUCH_NOTES = (60, 62, 64, 65, 67, 69, 71)
pads = [touchio.TouchIn(p) for p in TOUCH_PINS]
pad_state = [False] * len(pads)

# Switches: kick, snare, hi-hat. keypad handles debouncing.
DRUM_NOTES = (36, 38, 42)
switches = keypad.Keys((pin.GPIO4, pin.GPIO5, pin.GPIO6),
                       value_when_pressed=False, pull=True)

# Encoder: computer volume. Swap the two pins if it turns the wrong way.
encoder = rotaryio.IncrementalEncoder(pin.GPIO43, pin.GPIO44, divisor=4)
last_position = encoder.position

# Sliders: [analog input, CC number, last value sent]
sliders = [
    [analogio.AnalogIn(pin.GPIO2), 1, None],  # mod wheel
    [analogio.AnalogIn(pin.GPIO1), 7, None],  # channel volume
]

# RGB LEDs
pixels = neopixel.NeoPixel(pin.GPIO3, 3, brightness=80 / 255, auto_write=False)
COLOR_INTERVAL_NS = 500_000_000  # new colors every 0.5 s
last_frame = 0  # 0 makes the first colors appear right away


def send_note(note, pressed, channel):
    message = NoteOn(note, 127) if pressed else NoteOff(note, 127)
    midi.send(message, channel=channel)


def read_slider(analog):
    # Average 10 readings and scale 0-65535 down to 0-127
    return sum(analog.value >> 9 for _ in range(10)) // 10


while True:
    # Touch pads
    for i, pad in enumerate(pads):
        touched = pad.value
        if touched != pad_state[i]:
            pad_state[i] = touched
            send_note(TOUCH_NOTES[i], touched, NOTE_CHANNEL)

    # Switches
    event = switches.events.get()
    if event:
        send_note(DRUM_NOTES[event.key_number], event.pressed, DRUM_CHANNEL)

    # Encoder: one volume step per detent
    position = encoder.position
    change = position - last_position
    if change:
        if change > 0:
            code = ConsumerControlCode.VOLUME_INCREMENT
        else:
            code = ConsumerControlCode.VOLUME_DECREMENT
        for _ in range(abs(change)):
            consumer.send(code)
        last_position = position

    # Sliders: ignore small jitter, but always allow reaching 0 and 127
    for slider in sliders:
        analog, cc_number, last = slider
        value = read_slider(analog)
        if (last is None or abs(value - last) > 2
                or (value in (0, 127) and value != last)):
            midi.send(ControlChange(cc_number, value))
            slider[2] = value

    # Random colors, changed without blocking the inputs
    now = time.monotonic_ns()
    if now - last_frame >= COLOR_INTERVAL_NS:
        last_frame = now
        for i in range(len(pixels)):
            # A random hue from the color wheel gives bright, saturated colors
            pixels[i] = colorwheel(random.randint(0, 255))
        pixels.show()
