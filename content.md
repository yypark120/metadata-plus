---
title: metadata+
author: John Park
context: SI 436, University of Michigan, Fall 2026
description: A camera-mounted field tool that records local heat and humidity with every photo, for environmental justice documentation.
tagline: metadata+ turns every photo into real-time environmental justice data, telling your world’s story, not just the average.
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

Environmental conditions and access to resources like shade, cooling, and trees are not distributed equally. Lower-income communities and communities of color often experience greater environmental inequality, and they may not have the proper representation to speak out for change in their areas. Exposure to harmful conditions, and the ability to reduce it, are shaped by planning, investment, data, and access to resources, not just individual choices.

Earlier this semester I looked at two cases with the same pattern. In Leamington, Ontario, commercial greenhouse lighting brightened the night for nearby residents and produced skyglow visible as far away as Detroit, whose residents fall outside the jurisdictions that regulate it. In Northeast Queens, the FAA moved LaGuardia flights away from the U.S. Open and over Bayside, Flushing, and Whitestone, then kept the route year-round; residents absorbed the noise while the FAA kept control of the decision. In both cases, the people who carry the burden are not the people who decide. Leamington also showed me that "environment" includes things like darkness and the night sky, not only land, air, and water.

Heat follows a similar pattern to the cases above. Ann Arbor’s official temperature comes from one NWS station at the municipal airport (KARB), south of downtown and surrounded by open land. That average will typically be reported in forecasts and weather apps, but doesn’t actively represent the bus stops, sidewalks, and buildings that people work and walk by every day. The people who feel that difference most, like people who walk or take the bus, outdoor workers, and renters who can't add shade or cooling, usually aren't the ones deciding where stations go or which streets get trees. If the official data doesn't show the gap, it's easy to act as if the gap isn't there, which is why real-time data matters.

metadata+ combines my interest in photography with environmental justice. I believe every photo tells a story, and this project takes on the challenge of connecting what people can see and photograph with measured information about these inequalities.

The question that metadata+ asks is: how different is the temperature in real-time measurements compared to the official average, and is that measurable without having to stop and set up a separate device?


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

I started with a paper sketch in Week 10, then measured the board with digital calipers: hole spacing, component heights, and screen dimensions. Those numbers went straight into the OpenSCAD model, paired with proper knowledge of port layout and connectivity. Before printing a whole case, I printed small test pieces: a ring to check the board's outline and three camera feet at 18.0, 18.2 and 18.4 mm to find the one that fit the a6400's hot shoe. The 18.2 mm foot fit, and every version after used it.

Next, I got the electronics working outside any case, one piece at a time: the screen, then the DHT22 sensor, then the WiFi connection to the weather service, then saving readings to memory. Once the basic device worked, I added the two features that make it a field tool instead of a thermometer: surface tags, so each reading records what I'm standing on, and a Bluetooth link to the camera, so pressing the shutter saves a reading automatically. The case went through three versions before the final print in PLA Tough+.

![Week 10 concept sketch](assets/photos/week10_sketch.jpg "First sketch of the idea (Week 10).")

![Parameter code beside the model it generates](assets/renders/06_code_to_model.png "Every dimension in the model is a named variable.")

## From idea to plan

My first concept (Working Session #1, Oct 28) was a portable environmental-learning "creature" for elementary-age kids, with three illuminated eyes for UV, particulate pollution, and temperature/humidity. Each eye would change color to show a measurement band, a small display would show specific readings, and flexible tripod legs would let it clip to a backpack, stand on a surface, or fold into a handheld grip. The goal was a hands-on way for children to investigate their surroundings together and ask who makes environmental decisions. I planned to fully prototype one channel first.

By Working Session #2 (Nov 11), I had narrowed it to the temperature/humidity channel and moved it onto my interest of photography and cameras: a camera-mounted environmental-justice companion with its own GPS, a temperature/humidity sensor, and a small display showing live readings next to researched context for four to six local locations. The final build kept that idea but changed most of the parts:

::: plan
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
:::

Most of the changes came from simplifying. The CYD board has the screen, touch input, WiFi and Bluetooth built in, so one part replaced the Feather, the OLED, the button and most of the cables, and I didn't need to solder anything. I dropped GPS and the preloaded location cards because photo metadata would already display that, so it would be a redundant measurement. Comparing the airport in real time turned out to be the stronger idea: instead of showing what I had already read about a place, the device shows the gap as it happens, wherever the user is. The camera link wasn't in the original plan at all, but it meant every photo got a reading without an extra step.

## The enclosure

![Exploded view: shell, board, bezel, sensor and grille cap](assets/renders/03_exploded.png "Exploded view of the v3 case: shell with built-in camera foot, board, bezel, sensor and snap-on grille cap.")

I modeled the case in OpenSCAD using code-based design. Every measurement, like the board size, wall thickness, clearance between parts and foot width, is a named variable at the top of the file. When a test print came out too tight or too loose, I changed one number and every part that depended on it updated, so the shell, bezel and cap always stayed proportionate.

## Iterations

The test feet came first: three widths printed side by side, and 18.2 mm was the one that slid into the hot shoe snugly without forcing it. The early draft case held the board, but its sensor pod was too short, so the DHT22 sat crooked instead of lying flat. In v2, the sensor stood on its edge in a narrow pod, and the cap that covers it was loose. The cause turned out to be the sensor itself: it is 15.5 mm wide, the bay was 15 mm, and it pushed the pod walls outward. v3 made the pod taller and wider so the sensor lies flat, held 1.5 mm off the case wall so the board's warmth doesn't reach it. For the cap, instead of guessing, I printed six versions at once with crush ribs from 0.25 to 0.70 mm. Cap 1, with the smallest ribs, pressed in by hand and stayed put.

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

The first problem was a blank screen. The board powered on and the code uploaded, but nothing appeared. These boards come with different display chips, and the setup I started from was for the wrong one. Downloading and switching the display driver to ILI9341 fixed it.

The second was WiFi. The board kept failing to join my phone's hotspot even though the password was right. A small test sketch that only scanned and connected showed the problem was the hotspot's name: it had non-English characters, which the board couldn't handle. Renaming it to plain letters and turning on Maximize Compatibility, which keeps the hotspot on 2.4 GHz, fixed it.

The hardest came when I added Bluetooth. The weather lookup worked alone and the camera link worked alone, but together the board crashed every time it tried to get the official reading. Working through the memory readouts, I found that Bluetooth left only about 44 KB of free memory, not enough for the secure connection to the weather service. Switching to a lighter Bluetooth library, NimBLE, and freeing memory held by an unused Bluetooth mode raised free memory to about 106 KB, and both features ran together.

![Wiring and board](assets/photos/board_wiring.jpg "The board and sensor wiring, no soldering.")

# Field test

I tested on Monday, December 7, between 9:28 and 9:33 p.m., on a cold night on the University of Michigan’s North Campus. The airport station reported 26.6 °F the whole time. I let the sensor settle for several minutes after stepping outside, until the graph flattened around 36.5 °F, then took photos on three surfaces: pavement next to a building, open grass, and a shaded walkway.

Every reading was 8.6 to 9.9 °F warmer than the airport. The pavement by the building was warmest at 36.5 °F, the grass averaged 35.6 °F over four marks, and the shaded spot read 35.2 °F. Humidity stayed between 66 and 69 percent.

The differences between surfaces were small, about 1.3 °F, which is close to the sensor's accuracy of about ±0.9 °F, so one night can't tell me much about surfaces. That makes sense: with no sun, pavement and grass weren't absorbing heat at different rates. The bigger result is the gap from the airport. Some of it likely comes from standing near a heated building and from the device's own electronics, but a difference of almost 10 degrees shows how much one official number can miss. A daytime test on a warmer day would be the next step towards clearer measurements.

::: grid
![Field photo 1: pavement outside a building](assets/photos/field_photo_1.jpg "Mark #041 (21:28 EST, PAVED): 36.5 °F, 66% RH (+9.9 °F vs. KARB 26.6 °F).")
![The device's screen at the moment of that photo](assets/photos/field_mark_1.jpg "Device screen during Mark #041 showing 36.5 °F, AIRPORT 27 °F, +9.9 HERE, and the matching camera frame.")
![Field photo 2: grass lawn](assets/photos/field_photo_2_grass.jpg "Mark #044 (21:31 EST, GRASS): 35.6 °F, 68% RH (+9.0 °F vs. KARB 26.6 °F).")
![Field photo 3: shaded walkway](assets/photos/field_photo_3_shade.jpg "Mark #047 (21:33 EST, SHADE): 35.2 °F, 68% RH (+8.6 °F vs. KARB 26.6 °F).")
:::

![Chart of field readings by surface](assets/photos/field_chart.png "Field readings by surface compared with the airport station.")

# Making skills

Before this course, I hadn’t used CAD software or a 3D printer. The labs built skills one at a time: sketching on paper before building, taking a device apart to see what's inside, wiring circuits on a breadboard, then programming them to react to light, sound, motion and temperature. metadata+ uses something from almost every lab; each section below shows what I learned and where it came back in the final project.

<!-- Your submissions on Canvas (SI 436 001 FA 2026). Lab 7: Robot was the one you skipped (5 of 7). -->

## Paper prototyping (Lab 1)

I designed “Just Plant” to be a simplified plant-tracking app for a user who owns approximately fifteen houseplants and has trouble keeping track of all related care tasks. I chose the name “Just Plant” because I wanted the app to feel straightforward. The user should be able to open it, see what needs to be done, and take care of it without having to overthink the process.

Before sketching any screens, I surveyed the user so the app would be based on their actual needs rather than my assumptions. The user explained that every plant has different light, water, and location needs, but these details usually stay the same after a plant is added. The user also preferred a to-do-list style system where tasks can be marked off. That feedback ruled out a gallery or shelf-style layout as the main screen, since those layouts would focus more on browsing plants than completing tasks. For the overall interface, I prioritized readability and simplicity: since the user uses reading glasses, I used large headings, clear task rows, basic icons, and limited information on each screen.

The same approach carried into metadata+: I sketched the screens and the case on paper in Week 10 before writing any code or printing anything, so I could catch problems while they were still cheap to fix. Then, I brainstormed on how I could make this a concrete prototype and studied the lab’s resources to see what was available for use.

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

Knowing what these parts look like helped when I got the CYD board. I could pick out the microcontroller, the connectors and the CN1 port, which is how I connected the DHT22 without soldering.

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

Lab 5 was about sensors that cause motion and alerts. In 3A, a potentiometer turned a servo motor to match the knob's position. 3B used an ultrasonic sensor to measure distance and change an LED's color as something got closer, and 3C turned that into a motion alarm with a buzzer. All three follow the same pattern: read a value, compare it to a threshold, then act.  Similarly, metadata+ runs the same loop: read the temperature, compare it to the airport, and show the difference.

::: reel
![Circuit 3A: servo motor turned by a potentiometer](assets/video/lab5_3a_servo.mp4 "3A: Servo motor.")
![Circuit 3B: ultrasonic distance sensor lighting an LED](assets/video/lab5_3b_distance.mp4 "3B: Distance sensor.")
![Circuit 3C: motion alarm with LED and buzzer](assets/video/lab5_3c_motion_alarm.mp4 "3C: Motion alarm.")
:::

### Display (Lab 6)

Lab 6 is where the final project started to take shape. In 4A, I got an LCD to print "Hello, world!", and in 4B I added a temperature sensor and showed the reading on the LCD in Celsius and Fahrenheit. That was the first time I put a sensor reading on a screen I wired myself, and metadata+ is a more advanced version of the same circuit: the CYD's touchscreen replaced the LCD, and the DHT22 replaced the kit's temperature sensor and added humidity. 4C, the "Who Am I?" game, used a button and a timer to move between screens, the same idea behind tapping between the readings, context, log and camera screens on the device.

::: reel
![Circuit 4A: LCD showing Hello, world!](assets/video/lab6_4a_lcd_hello.mp4 "4A: LCD “Hello, world!”")
![Circuit 4B: LCD showing temperature in Celsius and Fahrenheit](assets/video/lab6_4b_temperature.mp4 "4B: Temperature sensor, the first °F reading of the semester.")
![Circuit 4C: Who Am I? game on the LCD](assets/video/lab6_4c_who_am_i.mp4 "4C: “Who Am I?” game.")
:::

## Skills from the final project

Building metadata+ took me past what the labs covered. I learned to design in OpenSCAD, where the model is written as code, and to design for 3D printing, where a tenth of a millimeter decides whether a part snaps in or falls out (0.2 mm of clearance was loose; 0.15 mm fit). I printed the final case in PLA Tough+ on a Bambu Lab X1 Carbon. On the electronics side, I used Bluetooth Low Energy to talk to a real consumer camera, pulled live data from the National Weather Service API, and learned how little memory a microcontroller has to share between features.

The research side mattered just as much. Deciding what to measure is a choice about whose conditions count. An airport is a reasonable place for an official sensor, but it means the official record describes open land, not the blocks where people walk, wait and work. I also had to be careful about what the device can claim: it gives evidence for questions, not proof.

::: strip
![3D printer mid-print](assets/photos/skill_3d_printing.jpg "Printing the case on the X1 Carbon.")
![Calipers measuring the board](assets/photos/skill_measuring.jpg "Measuring the board for the CAD model.")
![Parameter code beside the model](assets/renders/06_code_to_model.png "CAD written as code.")
:::

## Computational thinking

::: cols

### Decomposition

I split the device into parts (screen, sensor, WiFi, weather lookup, camera link, storage, case) and got each one working alone before combining them. That's how I knew the crash came from Bluetooth and WiFi running together, not from either one.

### Pattern recognition

In the field, I compared every reading against the airport to see where the gap grew. While debugging, I noticed that every plain weather address was redirected to HTTPS, which meant I needed a secure connection rather than a different source.

### Abstraction

"How hot is it where I am?" is a complicated question, so I reduced it to four values per photo: temperature, humidity, surface type and time.

### Algorithmic design

The device follows one rule: shutter, save a mark, offer a surface tag, store it, export as CSV. Building the case followed a loop too: measure, print, test, adjust.

:::

# Limitations

metadata+ supports observation and inquiry. It can't say whether a place is safe or prove that injustice has occurred.

There's a lot this prototype can't do yet. It measures one spot at a time, so a reading describes where I'm standing, not the whole block. The DHT22 is a low-cost sensor that isn't calibrated, and it's only accurate to about ±0.9 °F, which is close to the differences I saw between surfaces. In direct sun the case itself can warm up and read high, even with the shaded pod and slanted vents, and the board and power bank give off a little heat of their own. It also only encompasses one sensor, whereas my original blueprint had multiple sensors and inputs displayed beyond temperature and humidity. Every comparison is against one official station, so the gap is always measured from the airport. And my field test was one cold night, about five minutes long with no sun, so it doesn’t yet show how surfaces behave on a hot summer afternoon, which is when heat matters most.

# Reflection

At the start of the semester, wiring my first circuits in Lab 3 felt complicated: one wire in the wrong place and nothing worked. By the end, I had designed, coded and printed a device that talks to my camera and pulls live data from the National Weather Service. The biggest change wasn't any single skill, but rather my mentality: learning to expect things to break and to work through them one piece at a time instead of getting stuck or hung up on certain steps.

::: cols

## A setback

My biggest setback was the sensor cap, the small vented piece that snaps over the DHT22. It looked like the simplest part of the case, but it took the longest to get right. On the early versions the cap was loose, which meant the sensor could shift and the case wasn't ready for the field. My first instinct was to adjust the cap size and reprint, but that didn't fix it.

What worked was stepping back and analyzing why it was loose instead of guessing at sizes. The DHT22 is 15.5 mm wide, but the bay I had designed for it was only 15 mm. The sensor was pushing the pod walls outward, so the opening was bigger than the model said, and no cap sized to the model could grip it. I redesigned the pod in v3 so the sensor lies flat with room around it. Then, instead of printing one cap at a time and waiting about an hour between tries, I printed six caps in one batch, each with slightly different crush ribs, and marked them with dots so I could tell them apart. Cap 1, with the smallest ribs, pressed in by hand and held the sensor firmly in place, which finally made the case ready for the field.

This taught me two things I'll bring to any job: when a fix doesn't work, find the cause before trying another fix, and when testing takes time, test several options at once so one round of waiting gives a real answer.

## A triumph

My triumph was seeing the first time the whole system worked together. I pressed the shutter on my a6400, and a second later the device showed a new mark with the temperature, humidity and the airport's reading, then asked me which surface I was standing on. Until then, every part had only worked on its own: the screen, the sensor, the weather lookup, the camera link. Seeing them run as one device, triggered by the camera's own shutter button, was the moment metadata+ stopped being a set of experiments and became a tool someone could actually use. It felt like a triumph because of how far it was from where I started. In Lab 3, I was proud of an RGB nightlight on a breadboard. Weeks later, I had built something that combines photography, which I care about, with a real question about whose conditions get counted.

:::

# Sources & AI use

## Sources

### Course work

- My discussion post, “Environmental Justice: Light” (SI 436, Oct 7, 2026), on greenhouse light pollution in Leamington, Ontario. Sources: CBC News Windsor, [light pollution heading to court](https://www.cbc.ca/news/canada/windsor/light-pollution-heading-to-court-1.6295365) and [Leamington and Kingsville greenhouse lighting bylaws](https://www.cbc.ca/news/canada/windsor/leamington-greenhouse-lights-kingsville-bylaws-grow-space-9.7212976).
- My discussion post, “Environmental Justice: Sound” (SI 436, Oct 14, 2026), on the LaGuardia “Tennis Climb” flight route over Northeast Queens. Source: [City & State New York, September 2020](https://www.cityandstateny.com/policy/2020/09/the-us-opens-legacy-in-northeast-queens-airplane-noise/175631/).
- My Final Project Working Session posts #1 (first concept, Oct 28), #2 (issue, solution, sketch and materials, Nov 11) and #3 (timeline, Nov 11), SI 436, 2026.
- SparkFun Inventor's Kit circuits 1A–4C, Labs 3–6, SI 436.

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
- **Writing drafts.** At my request, Claude adapted passages from my own Canvas discussion posts (Environmental Justice: Light and Sound; Final Project Working Sessions #1–#3) and wrote first drafts of the remaining writing sections from my notes, build records and field data. I revised every draft, filled in my own details and decisions, and chose what to keep.
- **This website.** Claude built the site's layout and code, processed my photos and lab videos (cropping, compressing, removing location data), and wrote this Sources and AI use section, which is reference material rather than reflection.

What was mine:

- The idea: a photographer's tool that puts local heat data next to every photo, and the environmental justice question behind it.
- The design decisions, measurements, printing, assembly and field testing.
- All the photos and lab videos.
- The final wording of every section outside Sources and AI use: I revised each AI draft and wrote the reflections from my own experience. My lab reflections (Labs 1–4) are my original Canvas submissions.
