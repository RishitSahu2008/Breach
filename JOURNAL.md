---
title: "Breach"
github: "https://github.com/RishitSahu2008/Breach/"
description: "I am making a robotic arm for which I got the idea from the valorant agent Breach(he has a cool mechanical arm). I will first make it a 3 DOF arm and then further build it to 6 DOF industry competable arm in the future as I learn skills needed for this in the future. I will use GEMINI PRO but never for the purpose of designing on making things for me. It is used only for learning, questioning my choices  and suggest me something (but that too with name or somehthing. If I wish to accept that suggestion I will work on it myself). The main motive for making this is I want to step up my knowledge and further enhance my skills."
created_at: "2026-10-05"
total_time: "35h"
---

# October 17, 2026: Figuring the components
<!-- fabricate:entry 592 -->

I was looking for which motor or servo I should use for each of the joint and why to use it. So I decided that I will use the NEMA 17 stepper motor for the base that will rotate the whole arm left or right. Then I will use the mg996r for the wrist rotation and yaw. Then 2 9g servos for the end effector. One for the gripper and one 360 degree one for the rotation. Then for the MCU I will first use the Speed Studio XIAO RP2040. My laptop will handle the kinematics and mathematics part and will send it to the mcu for controlling the motor. Then I will later move on to raspberry pi for both the tasks. I will first work on the first 3 DOF so it is simpler maths. Then as I go along I will add the other 3 DOF as well.
![](https://fabricate.hackclub-assets.com/9560b7033ff4fa578e05898221f50b32ff2f0599ee6fc5af790778b7ad639e74/image-png/image.png)
This is the timelapse - https://lapse.hackclub.com/timelapse/VUPyX_kM3227

**Total time spent: 18m**

# October 17, 2026 (entry 2): Deciding more for servos
<!-- fabricate:entry 593 -->

I was a bit more confused on the servo and torque and which one should i choose. so i worked on that and then looked up those servos and then their current rating and voltage levels that will be needed for designing the pcb as it needs dedicated power rails.
![](https://fabricate.hackclub-assets.com/147347ee05b1e3acf07e9b9b46fe4116b1f861939cd0dc650236fc923863868c/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/im9GBzWdF3gX

**Total time spent: 30m**

# October 17, 2026 (entry 3): Started work on the arm blueprints
<!-- fabricate:entry 594 -->

Structured the length of the arms for the 6DOF version (3 is basically an intermediate product of that one). Also worked on torque and thus changed one servo choice. I also looked into ways to increase the torque of the motors at the shoulder and elbow and thus looked into different gear systems that I can use in my buld. Though the gear system has not been finalised but I was thinking of using planetary gearbox for the shoulder motor and cycloidal drive for the one at the elbow. Will look into this matter more. Also looked into the peak currents that my motor may draw using stall so I can design the power supply according to that.
![](https://fabricate.hackclub-assets.com/e85482966ab4041cb833b0ce61ee9ff6506093cab6327766ce30ab6d650ba56f/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/RlH1a5RIsf-W

**Total time spent: 1h**

# October 17, 2026 (entry 4): Working on PCB and electronics
<!-- fabricate:entry 595 -->

I started working on the electronics side. Thinking what type of power supply and convertors i need to use. How actual power modules work in real applications. Also imported the XIAO RP2040 library into kicad.
![](https://fabricate.hackclub-assets.com/eacf748b55566da5cd512d24fc74375abf2c5d01660c924abceaa14eb4bf1288/image-png/image.png)
Timelapse link - https://lapse.hackclub.com/timelapse/KJBrWx5_OEwI

**Total time spent: 30m**

# October 18, 2026: Working on power and kinematics
<!-- fabricate:entry 597 -->

I did some calculations of the peak current and the current under ideal conditions for the project. Then I was looking for some ways to like power my main project but not much is clear till now and I will look further into ways for powering up the project. Also then I had a flight so I learnt mathematics for robotics(kinematics) in the flight for 2 hours. It is not in the timelapse actually. I learnt about co-ordinate transformations in cases of pure translation,pure rotation and one involving both of them. Then I moved onto multiple movements and then finding the absolute and relative position of the target position. As a proof of my learning I am attaching the image of the calculation I was doing cuz I was not able to make a timelapse of that.
![](https://fabricate.hackclub-assets.com/291c46414eea85906f84f4d6a43adb43f3413adbdc940ef5f00a38251b319ff0/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/nclE6AU3mB8T(it does not have of the kinematics part)

**Total time spent: 2h 30m**

# October 18, 2026 (entry 2): Working on PCB and figuring power setup.
<!-- fabricate:entry 602 -->

I did a bit work on the PCB but then I had a doubt whether I can use motor driver module or I have to use the HTSSOP IC package. So asked that in help section. Also I decided that I will keep the control module seperate from the power module so that -
1) It can be scaled if I need
2) The power PCB can be used in some other project also
3) Any problem or design error in the power PCB will not cause me to order the whole PCB again.
Also I was thinking to design the whole power module by myself (even the AC to DC) but few of my seniors suggested that since this is my first project at a good scale I should use the ones in the market as working with AC can be quite dangerous without much experience and told me to rather try to make the buck convertors on my own. So I think I will go according to that. 
![](https://fabricate.hackclub-assets.com/06a90483f30f77ea5a94c7fb788d4a39b21e85df864209c7639d63393c421fbc/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/hTLbwj6NtXga

**Total time spent: 30m**

# October 19, 2026: Learned about buck conv and made changes to PCB
<!-- fabricate:entry 661 -->

I did mainly two things - 
1) I changed the board  to Raspberry PI Pico because I realised that XIAO RP2040 features less pins and also Pico is probably better at what I am trying to do. I also thought of Esp32 but then Pico is better as it can directly produce jitter free motion only using the hardware present on the board. Also It has less ADC and OS noise interference. 
2) I was learning about Buck convertors. Like what they are, how they work. I further learned about some IC like the XL4106 and LM2596 and the better one for me would be XL4106 as it supports upta 8A of peak current withdrawal. Then I looked at its datasheet and some sample circuits were given and in that the values of inductors, capcitors and reisisotrs to be used was given. So I was working on figuring out why is the value this. Why this is needed and that. I will further need to research some more until I can start working on this. 
I have recorded (2) but forgot to record (1).
![](https://fabricate.hackclub-assets.com/52eab5c3c9628ce864d123af72c03164c7dd9eedd011f40e10bd7de719824076/image-png/image.png)
![](https://fabricate.hackclub-assets.com/48a329ce4085c3d60bae69325c33c20f8e23c1c70f02c128a0a9ffe22ee8c6e7/image-png/image.png)

Timelapse - https://lapse.hackclub.com/timelapse/36GLvjXSSGlV (only has me doing the 2nd and that too quite late like 30 min late ig)

**Total time spent: 2h**

# October 19, 2026 (entry 2): Started learning forward kinematics
<!-- fabricate:entry 684 -->

I started learning forward kinematics. I first watched a youtube video that briefly explained it and its working then I was reading a document I found quite good on the net. 
https://users.cs.duke.edu/~brd/Teaching/Bio/asmb/current/Papers/chap3-forward-kinematics.pdf
![](https://fabricate.hackclub-assets.com/e6b04d0ce2c4d7d40145b421d3a92db1b67841e0dbdca22d9a6c9bb57dc54378/image-png/image.png)

**Total time spent: 30m**

# October 31, 2026: Change of powering plans LOL
<!-- fabricate:entry 1726 -->

I was just starting work on the PCB then realised that maybe powering it with AC is like too much. It would be better and safer to rather use a lipo or li-ion battery pack. Earlier I had chosen that thinking I would learn to make AC to DC convertor but since that is too risky it is of no use now. I will rather work with batteries of high energy density. So this was just an update regarding this change. (Did not journal too for a long time as I had midsems and several assignments)

![](https://fabricate.hackclub-assets.com/f9a4b46badd4f849f06447d66efdfd6c2bfd6df4e9d09f23a37983811d7a9f42/image-png/image.png)

**Total time spent: 6m**

# October 31, 2026 (entry 2): Thinking of future components and buck convertors
<!-- fabricate:entry 1728 -->

I was thinking of adding connection for camera module that I might add in the future. So I looked for camera modules and pinouts but then I thought it will be better to instead route all the leftover connections on the microcontroller to the pcb as pins that will be available for me If at anytime I need to add anything. Then I started work on buck convertors. I was learning about them.
![](https://fabricate.hackclub-assets.com/d09cbd190b15b54879d757ea5bf3694aa13dca68078b1f75f2d3def5d579f583/image-png/image.png)
Timelapse link - https://lapse.hackclub.com/timelapse/G5nmLQy7cRfA

**Total time spent: 36m**

# November 25, 2026: Understanding the physics
<!-- fabricate:entry 3881 -->

I did some problems on forward kinematics and started with inverse kinematics. I am watching youtube videos and reading stuff on the internet to learn this. 

![](https://fabricate.hackclub-assets.com/9441fc88c3367e1db19bd2428978b61f0b9a861ec6f8729e48e3f12dc72cea91/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/L7lBvW3ehuVT

**Total time spent: 1h 12m**

# November 25, 2026 (entry 2): Working on Buck
<!-- fabricate:entry 3900 -->

I was working on the PCB, then I realised that it would be a better option for me to make the buck convertor as a seperate PCB rather than in the PCB where I am having my signals, drivers and stuff. So I started work on it and completed the tracing. However I do think that some changes need to be made in order for it to be more efficient. 

![](https://fabricate.hackclub-assets.com/2af335676ad6e8db4884d33358ecdcc5b992ef111f1ecf9d8b9af162cde3f7da/image-png/image.png)
 The timelapse for this is - https://lapse.hackclub.com/timelapse/fLGpuwhRBKMC

**Total time spent: 2h 30m**

# November 27, 2026: Tweaking around the buck
<!-- fabricate:entry 3986 -->

Well I was working on the buck when I realised that the XL4015 IC's max is 5A. so running it at 4A will not be a good idea and will need proper cooling measures. So I switched to XL4016. But then another problem arised. There were no official footprints of it released by XLSEMI. So I was initially using a footprint that accounted for the heatsink too but was poorly designed. But I did not realise it then and wasted a lot of time in it. Then I finally got a good footprint though it did not account for heatsink, I will measure that seperately. So I then started work with it. I got to learn a lot of things just by making my own buck convertor . Like how much important placement of component is , noise protection for sensitive circuits etc. I made changes to my pcb and asked claude for errors and improvements that I need to do and why each change must be done. I have attached images of some of the iterations and then the final PCB. 
Also I had to change some of the footprints as I changed some of my components from THT to SMD
![](https://fabricate.hackclub-assets.com/48b7ca267bcff0129c2bc77eee187d6b1d272a17244ae2217eeb6d2b92212298/image-png/image.png)
![](https://fabricate.hackclub-assets.com/ed51d754aef6b51e43b2b8d4b3cb2918d91dfff60aeb951867fae679760a1446/image-png/image.png)
![](https://fabricate.hackclub-assets.com/bda0185f20252c49c816adf7e5afc7ed06145c82a176ff025458614d46ef6f81/image-png/image.png)
After hours of tweaking around the final PCB design is this - 
![](https://fabricate.hackclub-assets.com/3d5bc2a37275731b6b7719dac1400c6b26e4ff87ac6b8f8b5a4c9c1280d09c14/image-png/image.png)

**Total time spent: 5h**

# December 1, 2026: Working on dimensioning
<!-- fabricate:entry 4290 -->

I started working on the length of the arm. For that I set the target weight to pick up as 100gm and then depending on the torque the different motors can handle decided the length of the arms and the proportion to each other and also if to use gearbox at any place. Then I started learning about end effector. The different types of grippers that can be used and then chose a parallel jaw gripper that uses a 4 bar linkage. Will work on it to further confirm the design and model it in CAD.
![](https://fabricate.hackclub-assets.com/55820f08b836ab4df7c9ab8c543c1bd565b196dfef5713c5ca16f5494e74a146/image-png/image.png)

The timelapse link - https://lapse.hackclub.com/timelapse/P0O6ZPnTF7Op

**Total time spent: 2h 30m**

# December 3, 2026: Working on the main PCB
<!-- fabricate:entry 4492 -->

I chose the motor driver (TMC2208) and added learnt about them. I choose them as a balance of cost and operation. TMC2209 is expensive whereas DRV8825 just has basic operation features. Then added them to my schematic and made the connections. 
I also learnt about some safety components that are an essential part of a good PCB. I added a fuse to protect from excessive current and a TVS diode to prevent inductive spikes in voltage in the circuit. 
![](https://fabricate.hackclub-assets.com/ef414e135b8b8b4b743b3b0f72bcf6e271b1947222a93daea553877aa4a3ce44/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/xRf_pA2mdFDs

**Total time spent: 2h 30m**

# December 3, 2026 (entry 2): Completed the main PCB schematic
<!-- fabricate:entry 4522 -->

I learnt about capacitors. The proper way to select a capacitor based on the task and need. Understood several things like ESL, ESR, SRF etc and actually understood the usage of different types of capacitors in different situations. Then added LED indicator for all power rails. Also added linear regulator that will power on the raspberry pi pico directly from the 6V power rail when it is not plugged into the computer. Will now decide the components to use finally and then assign footprints and start working on the tracing and organizing part. 
![](https://fabricate.hackclub-assets.com/1abd0d6c6af7630023b007a479bdb333da5ff3f9e270dd312a37f7e0cbc9aaca/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/r2sQzDhsMwNE

**Total time spent: 2h**

# December 4, 2026: Assigned footprints
<!-- fabricate:entry 4570 -->

I looked for components on digikey and robu and then assigned footprints for all the components. I faced a little problem with the TVS diode. The symbol i was using and the footprint I downloaded were from different sources so there was a problem in the labelling part. Afterwards I realised and used the corresponding footprint with it. 
![](https://fabricate.hackclub-assets.com/58720d09c1906d164518170d96ae96a91b6a95204c6fa1c42e4a0cea53842630/image-png/image.png)

**Total time spent: 1h 18m**

# December 7, 2026: Started arranging the components.
<!-- fabricate:entry 5028 -->

Now I made a little changes in the schematic and then imported it to the PCB editor. Then started arranging the components in the editor. Was also thinking of trace width to use. For that I was checking the manufacturing capabilities of my pcb manufacturer and made some changes in the constraints.
![](https://fabricate.hackclub-assets.com/67f0aac5c5cc15bce0af74c53356f9d204e65aa982d07f06a8f7604c4010f307/image-png/image.png)

Timelapse - https://lapse.hackclub.com/timelapse/Kze0YQI1CH2Y

**Total time spent: 1h**

# December 8, 2026: Routed the PCB
<!-- fabricate:entry 5168 -->

I completed routing my pcb. The 2V side is placed on the left hand side of the PCB and the 6v on the right and bottom side. However there are still a few small things I need to change and refine some layout but rest is just complete. Then I will start working on the CAD and the code. 
![](https://fabricate.hackclub-assets.com/acead48f7e0678e8b428ddeb9c489e7a6413382ee3ae854a1a31ef3788d04d79/image-png/image.png)
![](https://fabricate.hackclub-assets.com/ca59aeaaafcb373e149225fc01ca2cb0f05645a5af839dee9313b99f9cab65ed/image-png/image.png)
Timelapse - https://lapse.hackclub.com/timelapse/xkaHuaBTylQ2

**Total time spent: 2h 48m**

# December 11, 2026: Made the CAD model
<!-- fabricate:entry 5900 -->

I made the CAD model. It is a very basic 3 DOF model that is mainly for learning the math, coding and calibration part. As soon as I am confident that I am good in these parts I will keep updating my parts and eventually make an industry applicable 6 DOF version. The CAD model was a real simple one and actually I had made such a model quite back when I was actually learning CAD. (I took some parts from it directly and just changed some dimensions).
Here I am attaching photos of a few parts. All the parts are uploaded to github.
![](https://fabricate.hackclub-assets.com/a827b4404414cd4e238034fb4051d190369e16e9a134260ae2ab63801601348a/image-png/image.png)
![](https://fabricate.hackclub-assets.com/309cd454de6ec6bb8c8b7951ce28a1ef5ba4d865751a5c4aeacf0975891a56e6/image-png/image.png)
Now I will work on the code part. I will try to keep it simple but working for the first run then increase the complexity as I move on.

**Total time spent: 4h 42m**

# December 12, 2026: Written the code
<!-- fabricate:entry 6066 -->

I wrote the code for the 3 dof version. It is a basic code written in circuitpython that just moves the arm from one place to the other.  This code is perfect for the start and I will make advancements as I further continue developing the project once the hardware for this is tested.
Writting this code was not that challenging as I had a fair idea of circuitpython as I have worked with it earlier. There were just some commands that I had to explore as they were new to me. Overall learning some stuff and writing the code did not take much time.
![](https://fabricate.hackclub-assets.com/7d497c9564c65c1eb3ff508980d8c295533d5895f04c929eddd6a72fc1fb5996/image-png/image.png)
The code has been uploaded to my github.

**Total time spent: 1h**
