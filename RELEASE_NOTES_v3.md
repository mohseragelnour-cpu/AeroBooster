# AeroBooster — Release v3.0.0 (6 December 2026)

Open defensive publication. Documents under CC BY 4.0, code under MIT. All performance figures are
simulation outputs, not measurements, pending the P1 bench tests (T1–T6).

## What's new since v2
- **Rev B tracked trough collector (defensive publication, no new patent)** — 1.6 × 1.9 m trough, f 400 mm,
  90° rim, polar axis; fixed receiver (DN32 black-chrome absorber in 70 mm glass, sealed DN25 displacer,
  1.6 mm helical wire); mirror on Ø400 drums on KR 72 rollers, chain and 24 V worm motor; hardware-only
  defocus ("no flow, no focus"); pump-free two-phase variant. Drawings TR-00…TR-09, Arabic manufacturing
  specification and source zip in `collector/`.
- **One-trough prototype BOM** — 66 items in stages, purchase list (xlsx) and EN/AR sourcing catalogue (PDF).
- **Two computer-drawn schematics** — 3D trough and receiver cross-section at true scale (PNG + SVG, with
  scripts). These are not AI images.
- **Image captions** — `CAPTIONS_v3.md` labels every AI-generated illustration and notes that the earlier
  trough images (R01, R02, R04) do not match the current design.
- **Corrected P1-B build pack** — manufacturing specification and a 9-sheet drawing set for one shared
  bench platform built in two interchangeable fills: **P1-S** (nitrate solar salt) and **P1-X** (scrap cast
  iron + ordinary sand). Four design corrections from the first P1 pack are locked in.
- **P1-X simplified build + first-heat moisture vent** — a no-machining version using available scrap and
  ordinary sand (iron where heat must travel, sand everywhere else), and a top-centre vent that releases
  steam on the first heat-up.
- **Open component sourcing catalogue** — 16 components with specifications and live international/regional
  supplier links, for anyone who wants to build and measure the prototype.
- **Performance improvements over prior art (cited)** — insulation, dry-store high-temperature operation,
  contact-conductance, and an optional second charging input. Quantified with a transient model.
- **Simulation code** — PV-direct matching, storage-media comparison, and a storage-time / peak-temperature
  experiment.

## Acknowledgement of prior art
AeroBooster does **not** originate electric/PV-charged thermal-storage cooking; that field is established.
This work builds on and cites it — among others: NTNU (O. J. Nydal) and Morpho Solar (Norway) with
A. H. Tesfay (Ethiopia); PV + sand thermal storage from Ghana; high-density rock storage from Uganda; and
Ethiopian electric *mitad* research. See `AeroBooster_Improvements_over_PriorArt.pdf` for the full citation
list. AeroBooster's contribution is the specific engineering integration and the improvements documented
here.

## Contents
See the Contents table in `README.md`, `collector/README.md` and `prototype/README.md`.

## DOI
Version 3 DOI: to be added after the Zenodo record is published. <!-- TODO: v3 DOI -->
Version 2: 10.5281/zenodo.24250456.
