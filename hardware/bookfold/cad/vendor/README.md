# Vendor CAD models

Put manufacturer STEP files here; they replace the simple boxes in
`cad/reference/`. (The CAD PC has no internet access from the tools, so
these have to be downloaded by hand.)

| Part | Source | Status |
|---|---|---|
| Raspberry Pi Camera Module 3 (all variants, incl. Wide) | Official STEP zip (9.5 MB): https://pip-assets.raspberrypi.com/categories/1207-design-files/documents/RP-008154-DS-1-camera-module-3-step.zip | Official. Save as `camera-module-3.step` |
| Raspberry Pi Zero 2 W | No official STEP (only a PDF drawing: https://pip.raspberrypi.com/categories/584-raspberry-pi-zero-2-w). Community STEP on Flux: https://www.flux.ai/teaching-tomorrow/raspberry-pi-zero-2-w-pad-springs-7cff~gd/files ("Raspberry Pi Zero 2 W.STEP") | Community, check against the PDF drawing |
| 1404 motor (generic, fits Xing2 1404) | GrabCAD "1404 motor" by craftedkwads: https://grabcad.com/craftedkwads-1/models (free account needed) | Community, generic |
| MicoAir743 flight controller | micoair.com user manual has a "3D Model (step)" link: https://micoair.com/docs/micoair743-user-manual/ (that is the 30.5 mm non-AIO board; ask MicoAir for the AIO STEP) | Official for the non-AIO board |
| GEPRC M10Q GPS, RadioMaster RP1, HQ DT76 props, GNB battery | No STEP found; the reference boxes use datasheet sizes | Keep reference parts |

After downloading: open the STEP in SolidWorks, save as `.SLDPRT` in this
folder, then in `bookfold_assembly.SLDASM` use *Replace Components* on the
matching `ref_*` part.

## Detailed reference models (built from published specs, Dec 2026)
No manufacturer CAD exists for these, so the `reference/` parts were rebuilt in place from datasheet dimensions (same origins, so all mates hold):
- `ref_motor_1404_d76_prop` – iFlight Xing2 1404: Ø19.9 x 13.5 mm, 9x9 M2 base, bell windows; HQProp DT76MMX3 3-blade hub and blades.
- `ref_battery_gnb_650_4s` – GNB 650 4S 120C HV: 63x30x21 mm rounded pack, 18AWG leads + XT30, balance lead + JST-XH 5P.
- `ref_gps_matek_m10q_5883` (now GEPRC M10Q geometry) – 22x22x8.2 mm, 18x18 ceramic patch, shield can, SH1.0 6P.
- `ref_pi_zero_2w` – 65x30 R3 board, M2.5 holes 58x23, mini-HDMI, 2x micro-USB, microSD, CSI, RP3A0, 40 GPIO holes.
- `ref_fc_micoair743_aio` – 36x36 board, 25.5 M3 holes, H743, USB-C, microSD, JST-SH, ESC MOSFETs underneath.
- `ref_led_neopixel_rgbw_mini` – Ø9.1 PCB with 5050 RGBW LED.
A fully detailed 1404 motor exists on GrabCAD (needs a free login) if you want to swap it in.

`camera_module_3_wide.SLDPRT` is the official STEP above saved as one multi-body part, so the main assembly has no sub-assembly files to lose (an earlier `.SLDASM` import needed Pins/Shapes/Symbols sub-assemblies that were never saved).
