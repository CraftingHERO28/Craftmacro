---
title: "Craftmakro"
github: "https://github.com/CraftingHERO28/Craftmacro"
description: "Craftmakro is a markropad with 6 switches, 1 rotary encoder and 1 slide switch to swich between Spotify and an other app."
created_at: "2026-12-10"
total_time: "8h 12m"
---

# December 10, 2026: I decided what I should build and I added the parts

After deciding what to build next, I concluded that I definitely need a macro pad. I started by looking at similar projects on GitHub to see how they were constructed. I then asked an AI which of these would be the best option for me to implement, and the result is this: a Raspberry Pi Pico, six switches, a rotary encoder, an OLED display, and three status LEDs.

![](https://fabricate.hackclub-assets.com/1d9bf366d6b819402bf9c8ef0fb87dc7a22c9f7f89d01c2b323ab797e7ed2589/image-png/Screenshot%202026-12-10%20185641.png)

**Total time spent: 42m**

# December 10, 2026: I connected all compnents 

After selecting all the components I needed, I connected them together correctly. This means I linked all the parts that require a connection to the Raspberry Pi Pico, as well as establishing the necessary GND and 3.3-volt connections. I marked any unused connections with an 'X' to ensure no errors would occur. I then ran an ERC (Electrical Rules Check), which resulted in zero errors. Finally, I assigned footprints to all the components, a task that took up a significant amount of time. And since the project was still a bit too simple for me, I added a switch that allows you to toggle between, for example, controlling Spotify and using another app.

![](https://fabricate.hackclub-assets.com/45e36f52ef28c79427383e0566f48bb0654ed87d047ca24f62ffc36c2c98f5ee/image-png/Screenshot%202026-12-10%20202531.png)
![](https://fabricate.hackclub-assets.com/765a75bd76ff4b77ea4ca42746e43325080b1bc7bc8f37f60c75fb9b3adf1b95/image-png/Screenshot%202026-12-10%20202545.png)
![](https://fabricate.hackclub-assets.com/b05e127944a4b2a8a1506858c4761620720f6056c93583e84c4c1d8fe4937e7d/image-png/Screenshot%202026-12-10%20202557.png)

**Total time spent: 1h 12m**

# December 11, 2026: I rooted the PCB

First, I added the components to the PCB editor and arranged them. Once I finished routing everything, I realized I'd rather have the USB-C port on the right side since my PC is on the right too, which makes things much cleaner. So I moved it over and rerouted everything again. After that, I asked an AI to check it, and it suggested using wider traces. So I bumped all the traces up to 0.4 mm and made a few more tweaks until there were zero errors left in the end.

![](https://fabricate.hackclub-assets.com/1119db2ec84dd431ece9a032dcd0f950841d7321870bb6394267c2cc7db862ed/image-png/Screenshot%202026-12-10%20204417.png)
![](https://fabricate.hackclub-assets.com/1b319578a8b7aeb6ae22192861eecded6a35cfa34303098258e4c910badb40a5/image-png/Screenshot%202026-12-11%20155024.png)
![](https://fabricate.hackclub-assets.com/8cf244cdbc2aedf9a83b325bb99a5ed518a4bf9b0af2c867834ac056cadd947e/image-png/Screenshot%202026-12-11%20155042.png)
![](https://fabricate.hackclub-assets.com/198774a8b9a1ae0769fbc939979bfdb762695ded4b45a07533969e9cc28b1888/image-png/Screenshot%202026-12-11%20155054.png)
![](https://fabricate.hackclub-assets.com/67eb54471bec718f605b224ecdbba99ca23210d29fd440d9fc01978c7e6f05ed/image-png/Screenshot%202026-12-11%20155410.png)

**Total time spent: 1h 42m**

# December 11, 2026: I created the BOM

I finished putting together the BOM (Bill of Materials) for the macropad! Finding the exact right parts turned out to be trickier than expected—some components were way too expensive at first, so I had to hunt around for cheaper alternatives to keep the whole build within budget. I also accidentally picked the wrong switches/keycaps at first before double-checking my KiCad footprints and swapping them out for proper Cherry MX switches. Everything is sorted out now and ready to order!

![](https://fabricate.hackclub-assets.com/cf3773a10714ad991383b980f6001203ecf37aa04fbd9298249948a6a22c2e7b/image-png/Screenshot%202026-12-11%20225820.png)
![](https://fabricate.hackclub-assets.com/5cfda9672eeb5dc6f6be56b8da547c348fa3ed1b574d15b26435419f4bd91f5c/image-png/Screenshot%202026-12-11%20232213.png)
![](https://fabricate.hackclub-assets.com/d4d53ec9695b8313c4d0b47b522ad4480e136dcd6a5dcd5c727924373b2d3a76/image-png/Screenshot%202026-12-11%20233137.png)
![](https://fabricate.hackclub-assets.com/96e6f30e00b1c23fc1bf6f91f82d2d9db9a3fcb974ed7bd8d0f2ad49d08c3b0c/image-png/Screenshot%202026-12-11%20233149.png)
![](https://fabricate.hackclub-assets.com/3f53b9171b70768da9f52ec27ebbd993dfa26b0ef25dff5c4f87d9322418a54a/image-png/Screenshot%202026-12-11%20233724.png)

**Total time spent: 1h 54m**

# December 11, 2026: INFO FOR THE REVIEWER

I have translated all the text here using Google Translator, which is why some sentences might sound a bit odd.
Furthermore, I will not be using a case for the macropad; I love the look of circuit boards, and since only a low current flows through them, there is no danger.

![](https://fabricate.hackclub-assets.com/fc816d0118eef7eae7dd7a0530e7f5c11a1dbf990c1182eba2a9b066cb417237/image-png/Screenshot%202026-12-11%20161548.png)

**Total time spent: 6m**

# December 15, 2026: I rooted the PCb new

I have sat down and completely redesigned the PCB. I made sure to keep all connections as short as possible. However, I opted against using a ground plane, as it caused issues by effectively turning that area into an antenna for the Raspberry Pi Pico, which led to errors. I have decided to stick with the Raspberry Pi Pico; it is ideal for this project, offers a good number of pins, and is a platform I haven’t worked with before. Furthermore, I cannot make the board any smaller because the display requires a significant amount of space. I also consider it too risky to mount the display directly over the Raspberry Pi Pico, as that could very easily lead to short circuits.

![](https://fabricate.hackclub-assets.com/57d80c82262b458ea879a8187be1433fd9a1225b7058c9e9fd75d93200b8ef0a/image-png/Screenshot%202026-12-15%20215942.png)

**Total time spent: 42m**

# December 19, 2026: I designed a case

Lastly, I started building an enclosure. I think it turned out quite well with rounded corners and all. It actually took a significant amount of time just to figure out how to integrate the PCB into the enclosure. I’ve now managed to complete the design, including all the necessary cutouts, holes, and so on. However, I won’t be 3D printing the enclosure, as it would cost around 10€, an amount that well exceeds the budget I’ve been allocated by Fabricate.

![](https://fabricate.hackclub-assets.com/f59e519f7634e353f1111031c31a895d171eec5fa1d86fa071126279c473e642/image-png/Screenshot%202026-12-19%20112327.png)
![](https://fabricate.hackclub-assets.com/4b9aed2c1ef910df3d6a602da10aa67ba5b9f6045b3a1cd9c157ee7e91b840bd/image-png/Screenshot%202026-12-19%20110022.png)

**Total time spent: 1h 30m**

# December 19, 2026: I added pictures to the PCB

Since I won’t be using the case, I decided to make the circuit board look much better by adding some cool branding to the silkscreen layer—for example, TUF Gaming, RTX, or ASUS ROG.

![](https://fabricate.hackclub-assets.com/8466eb280e8e13af87268961b3a8ba6572588aec1f547c8ea3e29637860c3dec/image-png/Screenshot%202026-12-19%20115201.png)

**Total time spent: 24m**
