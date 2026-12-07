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

> WRITE: A short intro: the course built skills one lab at a time, and each one fed into metadata+. 300+ words across this whole section. You can draw on your lab write-ups (week 14 says so).

<!-- Your submissions on Canvas (SI 436 001 FA 2026). Lab 7: Robot was the one you skipped (5 of 7). -->

## Maker Lab certification

> WRITE: The certification modules (policies, basic tools and safety, sewing and embroidery, soldering) plus the 3D printer modules you needed for the case. What it unlocked: 24/7 access, and the X1 Carbon.

## Paper prototyping (Lab 1)

> WRITE: "Just Plant", the plant-care app you prototyped on paper. One or two sentences on a design decision you made, and how low-fidelity prototyping showed up later (sketching the metadata+ screens and case before building).

![The full Just Plant paper prototype: Today, All Plants, Trips, Profile and Plant Info screens](assets/photos/lab1_overview.jpg "The full set of screens laid out.")

::: grid4
![Today screen with paper DONE tabs](assets/photos/lab1_today.jpg "Today: tasks with status colors and paper DONE tabs.")
![All Plants and Plant Info screens](assets/photos/lab1_all_plants.jpg "All Plants and Plant Info.")
![Trips screen with away mode](assets/photos/lab1_trips.jpg "Trips, with away mode.")
![Profile screen](assets/photos/lab1_profile.jpg "Profile.")
:::

## Breaker Space (Lab 2)

> WRITE: What you took apart (an iClicker remote), the components you identified and what each does. How knowing what's on a board helped later (reading the CYD board, its connectors and its sensor port).

::: grid3 crop
![The iClicker's board with the integrated circuit circled](assets/photos/lab2_ic.jpg "Integrated circuit, the microcontroller (U6).")
![Surface-mount resistor circled](assets/photos/lab2_resistor.jpg "Surface-mount resistor (R59).")
![Surface-mount capacitor circled](assets/photos/lab2_capacitor.jpg "Surface-mount capacitor (C11/C16).")
![Transistor circled](assets/photos/lab2_transistor.jpg "Transistor (Q1).")
![LED circled on the button board](assets/photos/lab2_led.jpg "LED (D6).")
![Push-button switch circled](assets/photos/lab2_switch.jpg "Tactile push-button switch (S1).")
:::

## Microcontrollers: light, sound, motion and display (Labs 3–6)

> WRITE: The SparkFun Inventor's Kit circuits, and what each set taught you. Your Lab 3 reflection said the hardest project was also the most rewarding, and your Lab 4 note was about pitch frequency and constants. Connect it to metadata+: the LCD and temperature-sensor circuits (4A, 4B) are the direct ancestors of the touchscreen and the DHT22.

### Light (Lab 3)

::: reel
![Circuit 1A: blinking LED](assets/video/lab3_1a_blink.mp4 "1A: Blink an LED.")
![Circuit 1B: potentiometer controlling the LED](assets/video/lab3_1b_potentiometer.mp4 "1B: Potentiometer.")
![Circuit 1C: photoresistor night-light](assets/video/lab3_1c_photoresistor.mp4 "1C: Photoresistor.")
![Circuit 1D: RGB night-light](assets/video/lab3_1d_rgb_nightlight.mp4 "1D: RGB night-light.")
:::

### Sound (Lab 4)

While I was completing Lab 4, I learned about how pitch frequency is determined by values in the Arduino IDE and how random number selection can be populated to create games such as the Simon Says exercise (2C). The central coding theme of each of these sound exercises is the loop function (if/for loops), and learning how to program a reset functionality allows for repeated use of a program conditional on user input, rather than having it loop forever. Additionally, I learned (and mastered) the importance of constants in mapping the LEDs and buttons to specific areas. Even with increasingly complex code, making sure that your constants are set is critical to an efficient program.

::: reel
![Circuit 2A: buzzer playing notes](assets/video/lab4_2a_buzzer.mp4 "2A: Buzzer.")
![Circuit 2B: digital trumpet](assets/video/lab4_2b_trumpet.mp4 "2B: Digital trumpet.")
![Circuit 2C: Simon Says game](assets/video/lab4_2c_simon_says.mp4 "2C: Simon Says.")
:::

### Motion (Lab 5)

::: reel
![Circuit 3A: servo motor turned by a potentiometer](assets/video/lab5_3a_servo.mp4 "3A: Servo motor.")
![Circuit 3B: ultrasonic distance sensor lighting an LED](assets/video/lab5_3b_distance.mp4 "3B: Distance sensor.")
![Circuit 3C: motion alarm with LED and buzzer](assets/video/lab5_3c_motion_alarm.mp4 "3C: Motion alarm.")
:::

### Display (Lab 6)

::: reel
![Circuit 4A: LCD showing Hello, world!](assets/video/lab6_4a_lcd_hello.mp4 "4A: LCD “Hello, world!”")
![Circuit 4B: LCD showing temperature in Celsius and Fahrenheit](assets/video/lab6_4b_temperature.mp4 "4B: Temperature sensor, the first °F reading of the semester.")
![Circuit 4C: Who Am I? game on the LCD](assets/video/lab6_4c_who_am_i.mp4 "4C: “Who Am I?” game.")
:::

## Skills from the final project

> WRITE: What you learned building metadata+ that the labs didn't cover: CAD as code (OpenSCAD), 3D printing and tolerances (PLA Tough+), Bluetooth, web APIs, debugging memory. And environmental justice research: the ethics of who gets measured, and what a single airport station leaves out.

::: grid3
![3D printer mid-print](assets/photos/skill_3d_printing.jpg "Printing the case on the X1 Carbon.")
![Calipers measuring the board](assets/photos/skill_measuring.jpg "Measuring the board for the CAD model.")
![Parameter code beside the model](assets/renders/06_code_to_model.png "CAD written as code.")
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
