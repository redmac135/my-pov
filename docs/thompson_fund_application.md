# Thompson Innovation Fund application: my-pov

**Applicant:** Ethan, 2nd-year Western Engineering student (principal investigator)
**Funding requested:** $1,100 CAD
**Repository:** https://github.com/redmac135/my-pov (MIT license)

## The idea

my-pov is an open-source selfie drone that folds like a book. All four
propellers sit inside ducts, so it is safe to launch from and catch in your
hand. You launch it, it flies a few metres away, counts down with a bright
status light, takes your photo and flies back. Commercial versions exist
but are closed; my-pov will be a fully documented design other students
can print, build and extend.

The design is done: SolidWorks CAD with working hinges (checked for clashes
open and folded), a parts list from Canadian suppliers, and first firmware
for the onboard Raspberry Pi.

## What the funds buy

The prototype parts in `hardware/bookfold/BOM.csv`: flight controller,
motors, ducted props, batteries, Raspberry Pi Zero 2 W, camera, GPS,
receiver, status light, hardware, plus a radio, charger and LiPo safety
gear, and the tools and supplies to build it (soldering iron, hex
drivers, solder, wire). The frame prints on the Western Engineering printers.

| | CAD |
|---|---|
| Parts, ground gear, tools and supplies (BOM) | $960 |
| 15% spare for crash replacements | $140 |
| **Total requested** | **$1,100** |

Prices are from Canadian shops in December 2026, before tax and shipping.
(Without the radio, charger and LiPo gear: about $720 before the spare.)

## How success will be measured

1. The frame folds by hand and stays open under thrust.
2. Stable manual flight for 3+ minutes on one battery.
3. Selfie mission end to end: fly out 4 m, sharp photo, return within 1 m
   and land, 5 times in a row.
4. Status light readable from 5 m in daylight.
5. CAD, parts list, code, build notes and test results published in the repo.

## Timeline

- Weeks 1-2: order parts, print the frame, assemble.
- Weeks 3-4: manual flight and tuning.
- Weeks 5-6: selfie mission in the simulator, then outdoors.
- Week 7: report back with results and photos.

## Safety and rules

About 390 g, so the drone will be registered and flown with a Transport
Canada Basic pilot certificate, in line of sight and away from bystanders
until proven. A pilot can always take over from the radio.
