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

Environmental conditions, and access to resources like trees, shade, and cooling, are not distributed equally. Lower-income communities and communities of color often experience greater urban heat exposure, and renters may have little control over improvements to their housing or surroundings. That makes heat an environmental-justice issue: exposure, and the ability to reduce it, are shaped by planning, investment, and access to resources, not just individual choices.

Earlier this semester I looked at two cases with the same pattern. In Leamington, Ontario, commercial greenhouse lighting brightened the night for nearby residents and produced skyglow visible as far away as Detroit, whose residents fall outside the jurisdictions that regulate it. In Northeast Queens, the FAA moved LaGuardia flights away from the U.S. Open and over Bayside, Flushing, and Whitestone, then kept the route year-round; residents absorbed the noise while the FAA kept control of the decision. In both cases, the people who carry the burden are not the people who decide. Leamington also showed me that "environment" includes things like darkness and the night sky, not only land, air, and water.

> WRITE: The bridge to heat: why one official station at the airport (KARB) can understate heat where people actually live and work (pavement, bus stops, few trees), and who carries that burden vs. who decides. Cite any urban-heat readings in Sources.

metadata+ combines my interest in photography with environmental justice. I believe every photo tells a story, and this project takes on the challenge of connecting what people can see and photograph with measured information about these inequalities.

> WRITE: The specific question metadata+ asks (one or two sentences).

![Week 10 concept sketch](assets/photos/week10_sketch.jpg "First sketch of the idea (Week 10).")

# The device

metadata+ is for photographers, students, and community members investigating local environmental conditions. It attaches to the accessory shoe of my Sony a6400 and runs from a separate USB power bank.

1. Slide the case onto the camera's hot shoe and power it on.
2. Take a photo. Over Bluetooth, the camera tells the device a picture was taken, and it saves a mark: local temperature, humidity, time, and the airport's official reading.
3. Tap a surface tag: PAVED, GRASS, SHADE or OTHER.
4. Read the difference from the airport (`+x.x HERE`) on the screen, and export every mark as CSV afterward.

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

> WRITE: The design process from sketch to final: measuring the board, test prints, the case, the firmware, then the added features (surface tags, camera link). This is the Problem-Based Project section: cover problem, design, iterations and troubleshooting. 300+ words across this section and "The problem".

## From idea to plan

My first concept (Working Session #1, Oct 28) was a portable environmental-learning "creature" for elementary-age kids, with three illuminated eyes for UV, particulate pollution, and temperature/humidity. Each eye would change color to show a measurement band, a small display would show specific readings, and flexible tripod legs would let it clip to a backpack, stand on a surface, or fold into a handheld grip. The goal was a hands-on way for children to investigate their surroundings together and ask who makes environmental decisions. I planned to fully prototype one channel first.

By Working Session #2 (Nov 11), I had narrowed it to the temperature/humidity channel and moved it onto my camera: a camera-mounted environmental-justice companion with its own GPS, a temperature/humidity sensor, and a small display showing live readings next to researched context for four to six local locations. The final build kept that idea but changed most of the parts:

<table>
<tr><th></th><th>Planned (Nov 11)</th><th>Built (Dec)</th></tr>
<tr><th>Board</th><td>Adafruit ESP32 Feather V2</td><td>ESP32-2432S028R (CYD) with built-in 2.8" touchscreen</td></tr>
<tr><th>Screen and input</th><td>1.3" OLED and a push button</td><td>Touchscreen: tap to switch screens, hold to mark</td></tr>
<tr><th>Sensor</th><td>SHT40</td><td>DHT22</td></tr>
<tr><th>Location</th><td>GPS module, 4–6 researched locations</td><td>No GPS; surface tags and a live comparison with the KARB airport station</td></tr>
<tr><th>Camera</th><td>No electronic connection</td><td>Bluetooth link: every photo saves a mark</td></tr>
<tr><th>Wiring</th><td>STEMMA QT cables, perfboard, soldering</td><td>Sensor plugged into the board's CN1 port, no soldering</td></tr>
<tr><th>Mount</th><td>Locking camera-shoe adapter, screws</td><td>Printed 18.2 mm foot, screwless snap-fit case</td></tr>
</table>

> WRITE: Why you made these changes (e.g., why GPS was dropped for the airport comparison, why the CYD over the Feather + OLED).

## The enclosure

![Exploded view: shell, board, bezel, sensor and grille cap](assets/renders/03_exploded.png "Exploded view of the v3 case: shell with built-in camera foot, board, bezel, sensor and snap-on grille cap.")

> WRITE: Why you modeled it in code (OpenSCAD): every measurement is a named variable, so one change regenerates every part.

![Parameter code beside the model it generates](assets/renders/06_code_to_model.png "Every dimension in the model is a named variable.")

## Iterations

> WRITE: Walk through the iterations below: what each one tested and what you changed after it.

::: grid
![Three test feet for the camera's hot shoe](assets/renders/foot_test_render.png "Test feet at 18.0, 18.2 and 18.4 mm to find the hot-shoe fit.")
![Printed test feet](assets/photos/test_feet.jpg "The printed test feet.")
![Earlier draft case with shorter sensor pod](assets/photos/draft_case.jpg "Earlier draft: the sensor pod was too short for the DHT22 to lie flat.")
![Earlier case render with the sensor on its edge](assets/renders/v2_case_render.png "v2: the sensor stood on its edge in a narrow pod.")
![Cross-section of the v3 sensor pod](assets/renders/04_section_sensor_pod.png "v3: the pod widened so the sensor lies flat, held off the warm case wall.")
![Six grille caps with different crush-rib sizes](assets/renders/05_cap_fit_variants.png "Six cap variants printed at once to tune the press fit. Cap 1 (0.25 mm ribs) fit.")
![The final printed case](assets/photos/final_print.jpg "Final print in PLA Tough+.")
:::

## Troubleshooting

> WRITE: Two or three problems and how you found the cause. From your notes: blank screen (wrong display driver), the WiFi failing on the hotspot name, the board crashing from low memory once Bluetooth was added, missed camera shots, the loose sensor cap.

![Wiring and board](assets/photos/board_wiring.jpg "The board and sensor wiring, no soldering.")

# Field test

> WRITE: Where and when you tested, and what you found. Compare surfaces (PAVED / GRASS / SHADE / OTHER) and the gap from the airport. Note the weather.

::: grid
![Field photo 1: pavement outside a building](assets/photos/field_photo_1.jpg "Mark #041 (21:28 EST, PAVED): 36.5 °F, 66% RH (+9.9 °F vs. KARB 26.6 °F).")
![The device's screen at the moment of that photo](assets/photos/field_mark_1.jpg "Device screen during Mark #041 showing 36.5 °F, AIRPORT 27 °F, +9.9 HERE, and the matching camera frame.")
![Field photo 2: grass lawn](assets/photos/field_photo_2_grass.jpg "Mark #044 (21:31 EST, GRASS): 35.6 °F, 68% RH (+9.0 °F vs. KARB 26.6 °F).")
![Field photo 3: shaded walkway](assets/photos/field_photo_3_shade.jpg "Mark #047 (21:33 EST, SHADE): 35.2 °F, 68% RH (+8.6 °F vs. KARB 26.6 °F).")
:::

![Chart of field readings by surface](assets/photos/field_chart.png "Field readings by surface compared with the airport station.")

# Making skills

> WRITE: A short intro: the course built skills one lab at a time, and each one fed into metadata+. 300+ words across this whole section. You can draw on your lab write-ups (week 14 says so).

<!-- Your submissions on Canvas (SI 436 001 FA 2026). Lab 7: Robot was the one you skipped (5 of 7). -->

## Paper prototyping (Lab 1)

I designed “Just Plant” to be a simplified plant-tracking app for a user who owns approximately fifteen houseplants and has trouble keeping track of all related care tasks. I chose the name “Just Plant” because I wanted the app to feel straightforward. The user should be able to open it, see what needs to be done, and take care of it without having to overthink the process.

Before sketching any screens, I surveyed the user so the app would be based on their actual needs rather than my assumptions. The user explained that every plant has different light, water, and location needs, but these details usually stay the same after a plant is added. The user also preferred a to-do-list style system where tasks can be marked off. That feedback ruled out a gallery or shelf-style layout as the main screen, since those layouts would focus more on browsing plants than completing tasks. For the overall interface, I prioritized readability and simplicity: since the user uses reading glasses, I used large headings, clear task rows, basic icons, and limited information on each screen.

> WRITE: Add 1–2 sentences on how low-fidelity prototyping showed up later (sketching the metadata+ screens and case before building).

![The full Just Plant paper prototype: Today, All Plants, Trips, Profile and Plant Info screens](assets/photos/lab1_overview.jpg "The full set of screens laid out.")

::: grid4
![Today screen with paper DONE tabs](assets/photos/lab1_today.jpg "Today: tasks with status colors and paper DONE tabs.")
![All Plants and Plant Info screens](assets/photos/lab1_all_plants.jpg "All Plants and Plant Info.")
![Trips screen with away mode](assets/photos/lab1_trips.jpg "Trips, with away mode.")
![Profile screen](assets/photos/lab1_profile.jpg "Profile.")
:::

## Breaker Space (Lab 2)

From my iClicker remote teardown:

- **Integrated circuit (U6):** An integrated circuit, or IC, is a whole circuit shrunk onto a tiny piece of semiconductor and sealed in a plastic case. ICs are usually the “brain” of a device. This one is likely the microcontroller, which reads the button presses and controls the rest of the remote.
- **Surface-mount resistor (R59):** A resistor limits the flow of current in a circuit by turning some of the electrical energy into heat. This one is a tiny surface-mount type with a printed number code for its resistance value.
- **Surface-mount capacitor (C11/C16):** A capacitor temporarily stores electric charge and releases it when another part of the circuit needs power. This helps keep the electricity steady for the chips.
- **Transistor (Q1):** A transistor works as a tiny electronic switch or amplifier. A small current at one pin controls a larger current through the other two pins. In this remote it may switch other parts on and off.
- **Light-Emitting Diode (LED, D6):** A diode lets current flow in only one direction. An LED is a diode that gives off light when current passes through it. The LEDs near the buttons probably show the status of the remote or which answer was chosen.
- **Tactile push-button switch (S1):** A switch opens or closes a circuit to control whether current flows. Each of these sits under a rubber button. When you press the button, the circuit closes and tells the chip which answer you picked.

> WRITE: Add 1–2 sentences on how knowing what’s on a board helped later (reading the CYD board, its connectors and its sensor port).

::: tiles
![Integrated circuit circled on the iClicker board](assets/photos/lab2_ic_zoom.jpg "Integrated circuit (U6)")
![Surface-mount resistor circled](assets/photos/lab2_resistor_zoom.jpg "Resistor (R59)")
![Surface-mount capacitor circled](assets/photos/lab2_capacitor_zoom.jpg "Capacitor (C11/C16)")
![Transistor circled](assets/photos/lab2_transistor_zoom.jpg "Transistor (Q1)")
![LED circled](assets/photos/lab2_led_zoom.jpg "LED (D6)")
![Push-button switch circled](assets/photos/lab2_switch_zoom.jpg "Push-button switch (S1)")
:::

## Microcontrollers: light, sound, motion and display (Labs 3–6)

### Light (Lab 3)

The most difficult part of this assignment was making sure that each wire was connected to the proper end between component, breadboard, and redboard. One wire or component out of place means that the circuit does not close properly, and your project will not work. This difficulty became increasingly apparent as I moved from 1A to 1D, with 1D having the most components and specificity in connections. It is also important to note polarity for each component (as well as which components are not polarized) so that you are connecting power and ground properly. This assignment shows how innovation and wiring scales exponentially with increased complexity on a project; even at the still-simple scale the class is currently at, there are already multiple interactions between different components that need to be properly wired and accounted for.

While the most difficult part for my work on this assignment came in the increasing complexity of wiring, I found that the most rewarding part came with project 1D; the most complex in terms of components interacting with one another (potentiometer, photoresistor, LED). Each project offered an opportunity to test how different components work individually, and putting them together to build an RGB nightlight that allows different colors to be selected using the potentiometer, and for light detection using the photoresistor, felt rewarding given that this was my first experience with actual circuitry. Watching everything work together to create a simultaneous machine is rewarding in itself, and I am looking forward to building further and eventually having a creation of my own at the end of the course.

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

> WRITE: Circuits 3A–3C: a servo, the ultrasonic distance sensor and the motion alarm. What reading a sensor and reacting to it taught you.

::: reel
![Circuit 3A: servo motor turned by a potentiometer](assets/video/lab5_3a_servo.mp4 "3A: Servo motor.")
![Circuit 3B: ultrasonic distance sensor lighting an LED](assets/video/lab5_3b_distance.mp4 "3B: Distance sensor.")
![Circuit 3C: motion alarm with LED and buzzer](assets/video/lab5_3c_motion_alarm.mp4 "3C: Motion alarm.")
:::

### Display (Lab 6)

> WRITE: Circuits 4A–4C: the LCD, the temperature sensor and the Who Am I? game. Connect it to metadata+: 4A and 4B are the direct ancestors of the touchscreen and the DHT22.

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

metadata+ supports observation and inquiry. It can't say whether a place is safe or prove that injustice has occurred.

> WRITE: What this prototype can't do: sun on the case reads warm, one sensor is one spot, the DHT22 is a low-cost sensor and not calibrated, the airport is a single official station, and the field test was one cold night (about 5 minutes, no sun).

# Reflection

> WRITE: Opening: how you grew over the semester, from your first circuit to building your own device. The rubric asks you to persuade a future employer that you persist and learn from experience.

## A setback

> WRITE: One setback and how you overcame it. 300+ words across this section.

## A triumph

> WRITE: One triumph and why it felt like one.

# Sources & AI use

## Sources

### Course work

- My discussion post, “Environmental Justice: Light” (SI 436, Oct 7, 2026), on greenhouse light pollution in Leamington, Ontario. Sources: CBC News Windsor, [light pollution heading to court](https://www.cbc.ca/news/canada/windsor/light-pollution-heading-to-court-1.6295365) and [Leamington and Kingsville greenhouse lighting bylaws](https://www.cbc.ca/news/canada/windsor/leamington-greenhouse-lights-kingsville-bylaws-grow-space-9.7212976).
- My discussion post, “Environmental Justice: Sound” (SI 436, Oct 14, 2026), on the LaGuardia “Tennis Climb” flight route over Northeast Queens. Source: [City & State New York, September 2020](https://www.cityandstateny.com/policy/2020/09/the-us-opens-legacy-in-northeast-queens-airplane-noise/175631/).
- My Final Project Working Session posts #1 (first concept, Oct 28), #2 (issue, solution, sketch and materials, Nov 11) and #3 (timeline, Nov 11), SI 436, 2026.
- SparkFun Inventor's Kit circuits 1A–4C, Labs 3–6, SI 436.

> WRITE: Add any readings you cite in “The problem” (urban heat, tree cover, who is exposed).

### Data

- National Weather Service API, [api.weather.gov](https://www.weather.gov/documentation/services-web-api): latest observations from Ann Arbor Municipal Airport (station KARB), the official reading the device compares against.
- My own field readings, saved by the device as CSV.

### Technical references

- [gkoh/furble](https://github.com/gkoh/furble) and [coral/freemote](https://github.com/coral/freemote): open-source documentation of Sony's Bluetooth remote protocol, used for the camera link.
- Arduino libraries: [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI) (display), [XPT2046_Touchscreen](https://github.com/PaulStoffregen/XPT2046_Touchscreen) (touch), [NimBLE-Arduino](https://github.com/h2zero/NimBLE-Arduino) (Bluetooth), [DHT sensor library](https://github.com/adafruit/DHT-sensor-library) (sensor), and the [ESP32 Arduino core](https://github.com/espressif/arduino-esp32) (WiFi, HTTPS, flash storage).
- Tools: [OpenSCAD](https://openscad.org) (CAD), Bambu Studio and a Bambu Lab X1 Carbon (printing), arduino-cli (uploading firmware).
- Fonts: GNU FreeFont's FreeMono (etched on the case), [Courier Prime](https://quoteunquoteapps.com/courierprime/) and [Inter](https://rsms.me/inter/) (this site).

## AI use

I used Claude (Anthropic), through Claude Code, as a coding and building assistant throughout this project. Per the course policy, here is what it did and what I did.

What AI helped with:

- **Firmware.** Claude wrote most of the C++ for the device: the touch screens, sensor readings, the weather lookup, saving marks to flash, and the Bluetooth camera link. I flashed every version to the board, tested it, and reported what broke.
- **Debugging.** Claude helped trace problems from my test results and error output, such as the blank screen (wrong display driver) and the crash after Bluetooth was added (low memory, fixed by switching to NimBLE).
- **CAD and printing.** Claude wrote the parametric OpenSCAD model from my caliper measurements and set up the print files. I printed every part, checked the fit and decided what to change for the next version.
- **Adapting my discussion posts.** At my request, Claude pulled passages from my own Canvas discussion posts (Environmental Justice: Light and Sound; Final Project Working Sessions #1–#3) into the problem, device, building and limitations sections and lightly reworded them to fit (tense, transitions, condensing). The ideas and analysis come from those posts.
- **This website.** Claude built the site's layout and code, processed my photos and lab videos (cropping, compressing, removing location data), and wrote this Sources and AI use section, which is reference material rather than reflection.

What was mine:

- The idea: a photographer's tool that puts local heat data next to every photo, and the environmental justice question behind it.
- The design decisions, measurements, printing, assembly and field testing.
- All the photos and lab videos.
- All of the writing in the problem, building, field test, making skills, limitations and reflection sections. Apart from the adapted discussion-post passages above, AI did not draft any of it.
