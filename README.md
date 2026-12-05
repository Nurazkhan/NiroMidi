# NiroMIDI board
The board that makes music come true. Learn, make and muse!
[![View PCB on KiCanvas](https://hack.club/pcb-badge)](https://kicanvas.org/?repo=https://github.com/Nurazkhan/NiroMidi/tree/main/pcb/NiroMidi) 
![NiroMidi](assets/3D.png)


## Features
* 28 Cherry MX style switches
* 2 encoders
* 32 SK6812MINI-E RGB LEDs that can make learning glowing!
* ST7735R TFT display for whatever info you want to see
* MicroSD card store any info you want, maybe songs?
* PCM5100 and a 3.5mm jack for audio output
* RPI Pico devboard is the big brain of the project
* Custom PCB and of course Custom 3D

## PCB
![NiroMidi](<assets/PCB_schema.png>)
Schematic was made in KiCad.
![NiroMidi](<assets/PCB_route.png>)
PCB routing was also made in KiCad Software. Footprints for keys were imported from recommended resources; you can also find [it]([url](https://github.com/sszczep/kicad-libraries)).
![NiroMidi](<assets/3D_openEnclosure.png.png>)

## CAD Model
3D model consists from 4 type of things: bottom part enclosure, top part enclosure, piano keys and knobs.
![NiroMidi](<assets/3D.png>)

## Firmware Overview
Firmware written using CircuitPython
> first install your board .uf2 file and uplaod it to the board. https://circuitpython.org/downloads

Current firmware functions
* Control sound Octave using first encoder and velocity using second encoder.
* Display the octave and velocity values.
* USB_MIDI implemented.
* *Glow after press of piano key implemented*



## BOM
 * 28 Cherry MX style switches
 * 30 1N4148 diodes
 * 1 Custom PCB
 * ST7735R TFT display
 * Raspberry pico devboard
 * 3d printer enclosure (top and bottom) and knob for encoder and piano keys.
 * 2 EC11 Encoder
 * PCM5100 DAC
 * 3.5 mm audio jack
 * 2 2.2 µF capacitors
 * 3 0.1 µF capacitors
 * 6 M3*16mm screws
 * 6 M3*5m*4mm heatset inserts
 

Thank you!
#hackClub

