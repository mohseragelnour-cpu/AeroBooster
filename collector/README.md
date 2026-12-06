# Rev B tracked trough collector

Open technical disclosure (defensive publication) of the AeroBooster Revision B concentrating collector.
It is published openly and is **not** the subject of a new patent application. It does not amend the filed
application PCT/IB2026/062276. **Not yet built; every number here is calculated, not measured.**

![Rev B tracked trough — computer-drawn schematic](schematics/AeroBooster_RevB_Trough_Schematic_3D.png)

*Computer-drawn schematic from drawings TR-01, TR-04 and TR-05 (not an AI image, not a photograph; not to exact scale).*

## Design in brief

| Item | Value |
|---|---|
| Mirror | parabolic trough 1.6 × 1.9 m, focal length 400 mm, rim angle 90°, y = x²/1600 |
| Axis | polar (N–S, tilted at the site latitude); short south post, tall north post |
| Receiver | **fixed**: the mirror turns about it. Absorber DN32 (42.4 × 2.6 mm) black chrome in a 70 × 2.5 mm borosilicate glass tube (air-filled), alumina spacer rings, insulated top cap with reflective lining |
| Absorber insert | sealed DN25 displacer (33.7 × 1.6 mm) + 1.6 mm helical swirl wire → 1.75 mm oil annulus (pumped-oil build only) |
| Bearing and drive | Ø400 drum at each mirror end on two KR 72 cam-follower rollers + keeper roller; 08B chain on the south drum; 24 V self-locking worm motor |
| Safety | hardware-only defocus: **no flow, no focus** (capillary thermostat 280 °C + flow switch + E-stop drop the relay and the battery drives the mirror to defocus) |
| Output (calc.) | ≈ 0.9 kW net per trough at DNI 850 W/m², absorber 280 °C |
| Variant | pump-free sealed two-phase loop (no displacer; DN40 vapour line). Physics works; site height is the limit (see `TwoPhase_check` in the source zip) |

![Fixed receiver — cross-section at true radial scale](schematics/AeroBooster_RevB_Receiver_Section.png)

*Computer-drawn schematic from drawing TR-04 (not an AI image). Radial dimensions to scale.*

## Files

| File | What it holds |
|---|---|
| `AeroBooster_RevB_Trough_Drawings.pdf` | engineering drawings TR-00 … TR-09 (A3) |
| `AeroBooster_RevB_Trough_Manufacturing_AR.pdf` | manufacturing specification (Arabic) |
| `AeroBooster_RevB_Trough_source.zip` | TR-03 rib at 1:1 (DXF + CSV), `calc.py`/`calc.json`, `twophase.py`/`twophase.json`, the two-phase check, and the catalogue source |
| `AeroBooster_Trough_Prototype_Purchase_List.xlsx` | one-trough prototype bill of materials: 66 items in stages (stage 1 build + water test, stage 2 hot oil, or pump-free variant V) |
| `AeroBooster_Trough_Prototype_Sourcing_Catalogue.pdf` | sourcing catalogue (English + Arabic), region-neutral; no seller is endorsed |
| `schematics/*.png`, `schematics/*.svg` | the two computer-drawn schematics (SVG is the editable vector form) |
| `schematics/source/trough.py`, `receiver.py` | Python (standard library) scripts that generate the base geometry of the two SVGs; the labels and notes were added afterwards |

Prices in the purchase list are estimates, not quotes. Build **one** trough first and run the tests T-C1 … T-C6
(water before oil) before building a second.

## Images

The authoritative visuals are the drawings TR-00 … TR-09 and the two schematics above. Earlier
**AI-generated illustrations** of the troughs (R01, R02, R04) do **not** match this design (shallow mirrors,
no polar tilt, no drum/chain drive) and should be treated as mood images only. See
[`../CAPTIONS_v3.md`](../CAPTIONS_v3.md).

## Prior art

The fixed receiver with a trough turning on rings or rollers, annular and wire-coil absorber inserts,
thermosyphon/heat-pipe solar cookers and fail-safe defocus are all known. This disclosure documents the
specific integration and dimensions so that anyone can build and test it.

---

## بالعربية

**المجمّع المتتبع (النسخة B)** منشور كشفًا تقنيًا مفتوحًا (نشرًا دفاعيًا)، وليس موضوع طلب براءة جديد، ولا يعدّل
الطلب المودَع. **لم يُبنَ بعد، وكل الأرقام محسوبة لا مقيسة.**

- حوض قطع مكافئ 1.6 × 1.9 م، بعد بؤري 400 مم، زاوية حافة 90°، على محور قطبي.
- مستقبل **ثابت** تدور المرآة حوله: أنبوب ماص DN32 بكروم أسود داخل زجاج 70 مم، مع أنبوب إزاحة DN25 مغلق وسلك حلزوني 1.6 مم.
- أسطوانتان Ø400 على بكرات KR 72، وجنزير ومحرك دودي 24 فولت.
- إزالة التركيز بالعتاد فقط: **لا تدفق، لا تركيز**.
- بديل دون مضخة بحلقة ثنائية الطور.
- الملفات: اللوحات TR-00…TR-09، ومواصفة التصنيع بالعربية، وملف المصدر، وقائمة شراء نموذج حوض واحد (66 بندًا على مراحل)، ودليل التوريد.
- الصور المعتمدة هي اللوحات الهندسية والرسمان التخطيطيان الحاسوبيان أعلاه. صور الذكاء الاصطناعي السابقة R01 وR02 وR04 لا تطابق التصميم الحالي.

Licence: documents, drawings, images and data CC BY 4.0; scripts MIT.
