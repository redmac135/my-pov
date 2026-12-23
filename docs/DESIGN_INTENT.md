# Design intent

## What it is

my-pov is an open-source selfie drone for group photos. Put it on the floor,
press a button on a small remote, and it flies up, finds the group and takes
the picture.

## Version 1

1. Open it, switch it on and put it on the floor.
2. Wait for the light on the front to turn green.
3. Press a button on the remote. It takes off, looks for the group and
   flies back until everyone fits in the picture.
4. Press again: the light flashes a countdown, then it takes the photo.
   Repeat as often as you like.
5. Press the land button: it lands where it took off.

The only controller is a RadioMaster Pocket radio: photo, land and kill.
No phone app. The drone itself has only a power switch.

## Goals

- **Safe near people.** Props sit inside ducts. A light on the front shows
  what the drone is about to do. The remote can take over or kill the motors
  at any time.
- **Works indoors.** A sensor looking at the floor holds position without
  GPS. GPS is a bonus outdoors.
- **Easy to store.** Folds like a book to 176 x 124 x 65 mm, flat on top,
  nothing sticking up. Really off when switched off.
- **Buildable by a student.** Off-the-shelf parts from Canadian shops,
  3D-printed frame, open firmware (ArduPilot + Python).
- **Open.** CAD, parts list and code all in this repo.

## How it works

- **Frame:** a spine holds all the electronics; two duct pods hinge off it,
  click open, and stop at flat. Lift pushes them harder against the stops.
- **Flight:** ArduPilot on a MicoAir743 AIO flight controller, with a
  floor sensor (position and height) and a compass.
- **Brain:** a Raspberry Pi Zero 2 W finds people in the camera picture,
  decides where to fly, and tells ArduPilot over MAVLink.
- **Camera:** Raspberry Pi Camera Module 3 Wide, 15 degrees down.
- **Status light:** one bright LED on the front, facing the group.

## Roadmap

1. Print one pod and the spine; test the click, one motor's thrust and the compass.
2. Build it and fly it by hand, then hold position indoors.
3. Version 1 above, first in the simulator, then in a gym.
4. Later: gestures, following one person, palm landing, toss launch.

## Not goals (for now)

Phone app or video streaming, obstacle avoidance, staying under 250 g.

## Rules

Flown under Transport Canada rules: registered drone, Basic pilot
certificate, visual line of sight, away from bystanders until proven.
