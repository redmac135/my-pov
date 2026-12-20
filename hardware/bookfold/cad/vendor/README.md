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
