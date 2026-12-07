---
title: metadata+
author: John Park
context: SI 436, University of Michigan, Fall 2026
description: A camera-mounted field tool that records local heat and humidity with every photo, for environmental justice documentation.
tagline: WRITE: One sentence: what metadata+ is and who it's for. This shows big at the top of the page.
hero: assets/renders/01_hero_screen_side.png
hero_alt: CAD render of metadata+: a white case with a touchscreen and a vented sensor pod, on a camera hot-shoe foot
---

<!--
HOW TO EDIT
- Write in the "> WRITE:" lines' place: delete the WRITE line, type your paragraphs (blank line between them).
- Add photos by saving them into assets/photos/ with the exact file name shown in the dashed box.
- Then run:  python3 build.py   (it prints word counts per section and what's still missing)
- Rubric: Problem-Based Project, Making Skills and Reflection each need 300+ words.
-->

# The problem

> WRITE: The environmental justice issue: why the official temperature (one station at the airport) can understate heat where people actually live and work: pavement, few trees, bus stops. Draw on your discussion posts and readings (cite them in Sources). Who is affected, and why it matters.

> WRITE: The question you set out to answer, and why a photographer's tool: photos are how these stories get told, but they rarely carry the data.

![Week 10 concept sketch](assets/photos/week10_sketch.jpg "First sketch of the idea (Week 10).")

# The device

> WRITE: What it is and how someone uses it in the field: mount it, shoot, tag the surface, compare to the airport. Who it's for.

::: grid
![metadata+ mounted on a Sony a6400](assets/photos/on_camera_front.jpg "On the a6400's hot shoe.")
![The readings screen showing temperature, humidity and the difference from the airport](assets/photos/screen_readings.jpg "Readings screen: local temperature and humidity next to the airport's.")
:::

## How it works

<table>
<tr><th>Board</th><td>ESP32 with a 2.8" touchscreen (ESP32-2432S028R)</td></tr>
<tr><th>Sensor</th><td>DHT22 temperature and humidity</td></tr>
<tr><th>Camera link</th><td>Bluetooth Low Energy, Sony's remote-control protocol: every photo saves a mark</td></tr>
<tr><th>Comparison</th><td>National Weather Service API, Ann Arbor airport (KARB), over HTTPS</td></tr>
<tr><th>Data</th><td>Up to 100 marks in flash (temperature °F, humidity, surface tag, time), exported as CSV</td></tr>
<tr><th>Enclosure</th><td>Parametric OpenSCAD model, printed in PLA Tough+, screwless snap fit</td></tr>
</table>

::: grid3
![Readings screen](assets/photos/screen_readings.jpg "Readings")
![Context screen with the environmental justice question](assets/photos/screen_context.jpg "Context and question")
![Saved marks log screen](assets/photos/screen_log.jpg "Saved marks")
![Camera link screen](assets/photos/screen_camera.jpg "Camera link")
![Surface tag picker after a photo](assets/photos/screen_tags.jpg "Surface tags")
:::

# Building it

> WRITE: The design process from sketch to final: measuring the board, test prints, the fit ring, the case, the firmware, then the added features (surface tags, camera link). This is the Problem-Based Project section: cover problem, design, iterations and troubleshooting. 300+ words across this section and "The problem".

## The enclosure

![Exploded view: shell, board, bezel, sensor and grille cap](assets/renders/03_exploded.png "Exploded view of the v3 case: shell with built-in camera foot, board, bezel, sensor and snap-on grille cap.")

> WRITE: Why you modeled it in code (OpenSCAD): every measurement is a named variable, so one change regenerates every part.

![Parameter code beside the model it generates](assets/renders/06_code_to_model.png "Every dimension in the model is a named variable.")

## Iterations

> WRITE: Walk through the iterations below: what each one tested and what you changed after it.

::: grid
![Three test feet for the camera's hot shoe](assets/renders/foot_test_render.png "Test feet at 18.0, 18.2 and 18.4 mm to find the hot-shoe fit.")
![Printed test feet](assets/photos/test_feet.jpg "The printed test feet.")
![Fit ring checking the board's mounting holes](assets/photos/fit_ring.jpg "A 12-minute fit ring to check the board's hole spacing before the full print.")
![Draft case with blocked vents](assets/photos/draft_case.jpg "Draft case: the vent slots printed shut.")
![Earlier case render with the sensor on its edge](assets/renders/v2_case_render.png "v2: the sensor stood on its edge in a narrow pod.")
![Cross-section of the v3 sensor pod](assets/renders/04_section_sensor_pod.png "v3: the pod widened so the sensor lies flat, held off the warm case wall.")
![Six grille caps with different crush-rib sizes](assets/renders/05_cap_fit_variants.png "Six cap variants printed at once to tune the press fit.")
![The final printed case](assets/photos/final_print.jpg "Final print in PLA Tough+.")
:::

## Troubleshooting

> WRITE: Two or three problems and how you found the cause. From your notes: blank screen (wrong display driver), the WiFi failing on the hotspot name, the board crashing from low memory once Bluetooth was added, missed camera shots, the loose sensor cap.

![Wiring and board](assets/photos/board_wiring.jpg "The board and sensor wiring, no soldering.")

# Field test

> WRITE: Where and when you tested, and what you found. Compare surfaces (PAVED / GRASS / SHADE / OTHER) and the gap from the airport. Note the weather.

::: grid
![A field photo](assets/photos/field_photo_1.jpg "A photo from the field test.")
![The device's screen at the moment of that photo](assets/photos/field_mark_1.jpg "The mark the device saved for that photo.")
:::

![Chart of field readings by surface](assets/photos/field_chart.png "Field readings by surface compared with the airport station.")

# Making skills

> WRITE: The skills you built in the course, one short paragraph each, with a photo or homework reflection for each. Week 14 list: paper prototyping, thermoplastics, microcontrollers + sensors, soldering, 3D printing (certification), EJ research. Name which 5 lab assignments you did (Breaker Space, Light, Sound, Motion, Display, Robot). 300+ words.

::: grid3
![Paper prototype](assets/photos/skill_paper_prototype.jpg "Paper prototyping")
![Thermoplastics](assets/photos/skill_thermoplastics.jpg "Thermoplastics")
![Microcontrollers and sensors](assets/photos/skill_microcontrollers.jpg "Microcontrollers and sensors")
![Soldering](assets/photos/skill_soldering.jpg "Soldering")
![3D printing](assets/photos/skill_3d_printing.jpg "3D printing")
![Display lab](assets/photos/skill_display.jpg "Display")
:::

## Computational thinking

> WRITE: Where you used each one in this project. Decomposition (the device split into parts built one at a time). Pattern recognition (comparing surfaces against the airport; every weather address redirecting to HTTPS). Abstraction (heat exposure reduced to temperature, humidity, surface, time). Algorithmic design (shutter → mark → tag → CSV, and the measure → print → test → adjust loop).

# Limitations

> WRITE: What this prototype can't do: sun on the case reads warm, one sensor is one spot, the DHT22 is a low-cost sensor and not calibrated, the airport is a single official station, the gloomy-weather test.

# Reflection

## A setback

> WRITE: One setback and how you overcame it. 300+ words across this section.

## A triumph

> WRITE: One triumph and why it felt like one.

# Sources & AI use

> WRITE: Your citations (readings, discussion posts, the NWS API, the Sony protocol sources: github.com/gkoh/furble and github.com/coral/freemote).

> WRITE: AI disclosure: what AI helped with (firmware code, CAD, the website layout) and what was yours (the idea, design decisions, testing, all of the writing).
