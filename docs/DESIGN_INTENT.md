# Design intent

## What it is

my-pov is an open-source selfie drone. You launch it, it flies a few metres
away, takes your photo and comes back. Later it should follow you and
react to hand gestures.

## Goals

- **Safe near people.** Props fully enclosed in ducts. A bright status
  light shows what the drone is about to do. A pilot can always take over.
- **Pocketable-ish.** Folds like a book to about 181 x 59 x 145 mm, with flat covers so it shelves like one.
- **Buildable by a student.** Off-the-shelf parts from Canadian shops,
  3D-printed frame, open firmware (ArduPilot + Python).
- **Open.** CAD, parts list and code all in this repo.

## How it works

- **Frame:** a spine holds the electronics; two rounded duct pods hinge off it. Stop arms stop them at flat; thrust holds them there.
  Prop thrust holds the halves open in flight.
- **Flight:** ArduPilot on a MicoAir H743 flight controller does all the
  stabilising and GPS position holding.
- **Brain:** a Raspberry Pi Zero 2 W runs the mission (fly out, count
  down, shoot, return) and talks to ArduPilot over MAVLink.
- **Camera:** Raspberry Pi Camera Module 3 Wide, fixed about 20 degrees down.
- **Status light:** one bright RGBW LED on the rear face, with a colour and pattern
  for each action.

## Roadmap

1. Build v1 and fly it manually.
2. Selfie mission in the simulator, then outdoors.
3. Person tracking with the Pi camera.
4. Gesture commands.
5. Cut weight; v2 frame.

## Not goals (for now)

Video streaming to a phone, obstacle avoidance, staying under 250 g.

## Rules

Flown under Transport Canada rules: registered drone, Basic pilot
certificate, visual line of sight, away from bystanders until proven.
