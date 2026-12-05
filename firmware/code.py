import board
import busio
import keypad

import rotaryio

import neopixel

import displayio
import terminalio

import audiobusio
import usb_midi
import adafruit_midi

from fourwire import FourWire
from adafruit_st7735r import ST7735R
from adafruit_display_text import label

from adafruit_midi.note_on import NoteOn
from adafruit_midi.note_off import NoteOff

row_pins = [board.GP0, board.GP1, board.GP2, board.GP3, board.GP4]
col_pins = [board.GP5, board.GP6, board.GP7, board.GP8, board.GP9, board.GP10]
matrix = keypad.KeyMatrix(row_pins, col_pins, columns_to_anodes=True)

encoder1 = rotaryio.IncrementalEncoder(board.GP17, board.GP20)



encoder2 = rotaryio.IncrementalEncoder(board.GP21, board.GP22)



last_pos1 = encoder1.position

last_pos2 = encoder2.position

pixels = neopixel.NeoPixel(board.GP11, 28, brightness=0.4, auto_write=False)

dac = audiobusio.I2SOut(bit_clock=board.GP27, word_select=board.GP28, data=board.GP26)

midi = adafruit_midi.MIDI(midi_out=usb_midi.ports[1], out_channel=0)

displayio.release_displays()
spi = busio.SPI(clock=board.GP18, MOSI=board.GP19)
bus = FourWire(spi, command=board.GP13, chip_select=board.GP15, reset=board.GP12)
display = ST7735R(bus, width=128, height=160, rotation=90)

screen = displayio.Group()
display.root_group = screen

title = label.Label(terminalio.FONT, text="NiroMidi", color=0x00FF00, scale=2, x=8, y=16)

octave_text = label.Label(terminalio.FONT, text="", color=0xFFFFFF, x=8, y=60)

velocity_text = label.Label(terminalio.FONT, text="", color=0xFFFFFF, x=8, y=80)
screen.append(title)
screen.append(octave_text)
screen.append(velocity_text)

octave = 4
velocity = 100
glow = [0] * 28
playing = [0] * 28

octave_text.text = f"octave: {octave}"
velocity_text.text = f"velocity: {velocity}"

while True:
    event = matrix.events.get()
    if event:
        key = event.key_number
        if event.pressed:
            playing[key] = octave * 12 + key
            midi.send(NoteOn(playing[key], velocity))
            glow[key] = 255
        else:
            midi.send(NoteOff(playing[key], 0))

    pos1 = encoder1.position
    if pos1 > last_pos1 and octave < 7:
        octave += 1
    if pos1 < last_pos1 and octave > 1:
        octave -= 1
    if pos1 != last_pos1:
        octave_text.text = f"Octave: {octave}"
        last_pos1 = pos1

    pos2 = encoder2.position
    if pos2 > last_pos2 and velocity < 127:
        velocity += 5
    if pos2 < last_pos2 and velocity > 5:
        velocity -= 5
    if pos2 != last_pos2:
        velocity_text.text = f"Velocity: {velocity}"
        last_pos2 = pos2

    for i in range(28):
        if glow[i] > 0:
            glow[i] -= 3
        pixels[i] = (glow[i], 0, glow[i])
    pixels.show()