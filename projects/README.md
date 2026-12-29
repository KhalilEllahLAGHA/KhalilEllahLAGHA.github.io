# Project case studies

Ten standalone project pages extend the existing portfolio. Each page contains
French and English content, a visual introduction, four reading chapters,
documented results, source links, and navigation to the next project.

## Pages

- [Industrial network and data-centre UPS](industrial-network-ups.html)
- [Lift drive, thermal design and conducted interference](lift-dc-dc-converter.html)
- [Siemens STEP 7 and operator interface](step7-automation.html)
- [PEMFC internship at GIPSA-lab](pemfc-internship.html)
- [Power-grid analysis](power-grid-analysis.html)
- [Field-oriented control](foc-induction-motor.html)
- [Winding and flux analysis](winding-flux-analysis.html)
- [DC-motor cascade control](dc-motor-cascade-control.html)
- [MLP and backpropagation](mlp-backpropagation.html)
- [Power-electronics laboratories](power-electronics-labs.html)

## Editing and rebuilding

`build_project_pages.py` holds the bilingual case studies and report links.
`interactive_projects.py` supplies the network, lift drive and PLC studies, including the diagrams.
`../js/diagrams.js` handles the network path, brake selection and PLC start/stop controls.
`project_views.py` defines the technical figures, view selectors and captions
used in both the homepage gallery and the project introductions. To rebuild, run:

```sh
python projects/build_project_pages.py
```

Run the command from the portfolio root. The builder uses Python's standard
library and writes the ten HTML files into this directory. It also refreshes
the marked figure blocks in the homepage. Shared viewer styles and behaviour
are in `../css/project-views.css` and `../js/project-views.js`.

To preview the portfolio locally from its root:

```sh
python -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/index.html#projets`.

## Content and visuals

Personal facts follow `Profile/CSEE/CV.md` in the parent workspace. Detailed
technical evidence comes from the project folders and their reports; the
companion editable guide is `Projects/PROJECTS_DETAILED.md`.

The compact FOC and DC diagrams trace the controllers in the two motor projects.
The FOC speed and d/q traces use the same 24,000 samples from the original Python
scenario A with its averaged inverter. The network drawing uses the bus types and
all 20 branches in `Projects/power-grid-analysis/system14bus.m`. The MLP diagram
follows the 2–2–1 architecture in `datass.m`.

The winding cover uses the linear field solver with the five-phase, 45-slot,
8-pole, span-5 report case at 90 electrical degrees. The Animation view plays the
existing scientific export of that case. The six-diode diagram pairs with the
original full-bridge scope capture `manip3_p06_0.jpg` in the three-phase
rectifier report. The PEMFC workflow uses the internship report’s cell selection
and chronological fit/test split. Full-size figures open from the case pages.

The third power-electronics experiment documents theory and bench measurements;
the MATLAB/Simulink work belongs to the first two experiments. The winding tool
and laboratory work are presented as collaborative projects.

The PEMFC internship page uses the internship report and experiment checks. It
distinguishes empirical fitting and a same-experiment chronological test from
independent dynamic validation. The PI current controller for the boost converter was implemented
in simulation. Closed-loop testing on the bench was unfinished. Its report downloads as
`Khalil_Lagha_PEMFC_Internship_Report.pdf`.

## Checks completed on 30 September 2026

- Six pages checked at 360, 768, and 1440 pixels without horizontal overflow.
- French/English and light/dark selections persist between the main portfolio
  and the project pages.
- Local page links, image paths, document targets, and Markdown links resolve.
- Project images load, SVG files parse, and the JavaScript syntax checks pass.
- Reduced-motion preferences disable the decorative animation and smooth scroll.

The pages are static, require no runtime framework, and show French content by
default. They were built and previewed locally on that date; publication was not
requested during that check. The subsequent mobile refinements and GitHub
publication scope are recorded in [the 1 October update](../docs/mobile-update-2026-10-01.md).
External repository addresses are retained from the project documentation; live
GitHub availability was not confirmed by the web tool during the final check.
