# Listening beneath Munkholmen

In April 2026 we put an echosounder in the floor of a buoy off Trondheim for three and a half days. This is how it got there, what it heard, and what we would do differently.

OceanStream | Field notes | 9 October 2026 | Updated 12 December 2026

![The yellow SINTEF OceanLab buoy on the water in Trondheim Fjord.](../../site/assets/photos/IMG_8360.jpg)

*The SINTEF OceanLab buoy at Munkholmen. Project photo supplied by OceanStream.*

> From the deep sea to polar waters, gaps in observation mean gaps in the predictions people rely on to stay safe.

*Intergovernmental Oceanographic Commission of UNESCO, in a post shared by GOOS. [16]*

Munkholmen is an islet just off the centre of Trondheim. It has been a monastery, a fortress and a prison. [22] Less than a kilometre away floats a yellow buoy with SINTEF's and NTNU's names on its side, and from 10 to 14 April 2026 there was an echosounder in its floor, pointing down.

It was a Simrad EK80 WBT Mini, lent by NTNU, and it listened at 38 and 200 kHz. The first ping was at 11:29 UTC on the 10th and the last at 00:25 on the 14th. In between it recorded 287,748 pings in 1,196 files, 124 GB in all, with gaps. The buoy's own instruments measured the currents and the surface water over the same days. [1, 2]

Files like these need a lot of work before anyone can use them. They have to be converted, corrected for the water they were recorded in, and cleared of noise and seabed. [OceanStream](https://oceanstream.io/about/) is our open-source software for that, and Munkholmen was a test of it: could it process a recording like this one on a small computer aboard the buoy, and then do the same in the cloud? [17]

It could, and the results are public. Along the way the echosounder kept losing power, one of its two frequencies turned out to be mostly noise, and our software put the seabed in the wrong place.

<!-- pagebreak -->

## What the instruments measure

An echosounder sends a short pulse of sound into the water and listens. An echo that comes back after a tenth of a second has been to the seabed, 74 metres down, and back. Fish, plankton, bubbles and the seabed all return some of the sound. The strength of the echo says how much came back, and leaves open what it came from. [1, 2]

An acoustic Doppler current profiler, or ADCP, listens for echoes too, from particles drifting in the water. When they move, the pitch of the echo shifts, and several slanted beams turn that shift into the speed and direction of the current at each depth. The one on the buoy is a Nortek Signature100. It also has a vertical beam that works as a second echosounder. [5, 7]

CTD stands for conductivity, temperature and depth. Conductivity gives the salinity, and pressure gives the depth. Salinity and temperature set the speed of sound, which turns the time an echo takes into metres. The buoy's CTD is a Sea-Bird SBE19plus. Our record from it is short: four and a half hours on one morning, about a metre below the surface. [2, 6, 19]

![The Munkholmen buoy's EK80 and ADCP connected to an edge computer and cloud processing, with current arrows, fish and plankton.](../../site/assets/illustrations/munkholmen-edge-to-cloud.png)

*From the buoy to the cloud. The current arrows show the median east–west flow at two depths.*

<!-- pagebreak -->

## The buoy

The buoy weighs ten tonnes, is 5.2 metres across and rises about five metres above the water. Three anchors hold it, at a site listed as 80 metres deep; the echosounder measured about 74 from its transducer to the seabed. Mobilis built it, a DB24000, Hydrosphere supplied it, and it has been in the fjord since October 2021. [8, 9, 10]

Inside is a cabin you can stand up in, with four moonpools, which are holes through the hull to the sea. A winch lowers sensors through the water on its own. Visiting instruments can use the buoy's power and its connection to shore, and the trip from Trondheim takes about 20 minutes by small boat in good weather. [8, 10, 11, 20]

NTNU uses the site to test instruments and to follow what the river Nidelva does to the fjord. The observatory's other buoy, at Ingdalen near Røberget, floats over about 530 metres of water, where it follows what comes in from the Atlantic. The observatory has public dashboards, and gives access to its API on request. [8, 10]

## From OceanLab to FjordLab

The buoy is part of OceanLab, which SINTEF and NTNU set up together. SINTEF Ocean coordinates it, with NTNU and SINTEF Digital as partners. It has four facilities: the observatory, and others for subsea research, autonomous vessels and aquaculture. OceanLab Day, on 1 December 2023, marked their move into operation. [12, 13, 14]

FjordLab now builds on them, as part of the Norwegian Ocean Technology Centre. It brings together laboratories in Trondheimsfjorden, around Hitra and Frøya, and in Ålesund, among them the observatory, NTNU's AUR-Lab, SINTEF ACE and the national test site for autonomous vessels. [15]

<!-- pagebreak -->

## Getting it aboard

The transducer is the part of an echosounder that goes in the water. Ours came out by boat on the end of a metal pole, with its cable coiled around it, and went in through the buoy's door. Ralph from SINTEF lowered it through a moonpool until it looked straight down. He also set up the EK80's software, and he and his colleagues made several more trips to the buoy when the power gave trouble. [4]

At one point we had all taken a turn at a fuel cell bottle that wouldn't unscrew. Ralph tied a few knots in a short piece of rope and had it open in seconds. [4]

![Ralph from SINTEF lowering the transducer through the Munkholmen buoy's moonpool.](../../site/assets/photos/IMG_8370.jpg)

*Ralph from SINTEF at the moonpool. Project photo supplied by OceanStream.*

<!-- pagebreak -->

## Quiet by day, speckled by night

An echogram shows echoes by time and depth, with colour for their strength. Here is 13 April at 38 kHz, after we removed the noise and the seabed and averaged what was left into cells of 10 seconds by half a metre.

![Published 38 kHz MVBS echogram for 13 April 2026, with time and depth axes and a backscatter colour scale.](../../site/assets/echograms/2026-04-13-38-mvbs.png)

*38 kHz, 13 April, midnight to midnight UTC. Trondheim is two hours ahead. CC0 1.0.*

The day starts with specks at every depth. They thin out after three in the morning, UTC, and from sunrise, at 03:57, the middle of the water is close to empty. A few dense patches sit on the bottom. Sunset is at 18:40, and by 19:20 the specks are back.

The other nights look the same. Within an hour of sunset small echoes appear between 15 metres and the seabed, and by sunrise they are gone. From 11 April to the end of the record, 1.76% of the cells between 15 and 65 metres were louder than −75 dB at night, and 0.06% by day. The exact figures depend on where we set the threshold. The contrast doesn't: from −65 to −80 dB, the nights have between 16 and 29 times as many. [23]

Many animals move up at dusk and down at dawn, and others spread out at night and gather by day. Either would leave a pattern like this one. We can't say which it was, or which animals, from two frequencies and four nights. That takes a net, a camera or a broader band of sound.

Two bands in the echograms need care. The one in the top 12 metres is there day and night, at both frequencies, with a sharp lower edge, and we don't know what it is. The other is at 15 to 35 metres on 10 April, in the three and a half hours when the echosounder pinged every 0.17 seconds instead of every second. It fits the seabed's echo of an earlier ping, arriving late, and should be ignored. [1, 2]

## The other frequency

![Published 200 kHz MVBS echogram for 13 April 2026, with sparse retained returns at depth.](../../site/assets/echograms/2026-04-13-200-mvbs.png)

*200 kHz, the same day. CC0 1.0.*

This is the same water on the same day at 200 kHz. The slanted streaks and the stripes from top to bottom are interference, and we haven't found the source. The background noise also jumps by about 10 dB within minutes. With the noise removed, 99% of the cells still hold data in the top 10 metres, 34% between 10 and 30 metres, and 7% below that. At 38 kHz, 88% of all the cells above the seabed do. [1, 2]

The absolute levels are uncertain at both frequencies. An echosounder is normally calibrated with a metal sphere of known echo hung in the beam. This one ran on its factory settings. Levels within this record can be compared with each other, but not with those of another survey.

## Water moving past the buoy

The buoy stays put and the water moves past it. Whatever made an echo can leave the beam by swimming down or by being carried off sideways, and on the echogram the two look the same. To tell them apart you need the current.

The buoy does move up and down. The distance to the seabed varied between 72.7 and 74.6 metres over the deployment, with the tide. [1]

The ADCP's record has 834 profiles of five minutes each, and ends at 14:58 UTC on 13 April. At 24 metres the water typically ran at 0.059 m/s, some 200 metres in an hour. At 44 metres it ran at 0.019 m/s, a third of that. These are medians, of 833 and 831 profiles. In the five minutes of one profile, the upper current would carry something about 18 metres. [5, 7]

![ADCP eastward velocity through time and depth, with a median horizontal-speed profile. Missing values are grey and seabed-contaminated cells are hatched.](../../site/assets/sensors/adcp-currents.png)

*Currents in five-minute averages, 10–13 April. Negative means flowing west. Grey is missing data, and the hatched cells are spoiled by echoes off the seabed. Source: SINTEF OceanLab data, CC0 1.0.*

The profile has holes. The cells at 39.2 and 59.2 metres have no valid speeds, and those at 69.2 and 74.2 metres are flagged for seabed side lobes. We kept the instrument's own quality flags and added none. A study of the circulation would need to look harder at the signal. [5, 7]

<!-- pagebreak -->

## Fresher by lunchtime

On the morning of 13 April, between 08:22 and 12:49 in Trondheim (06:22 to 10:49 UTC), the surface water lost about half a gram of salt per kilogram. Salinity went from 29.02 to 28.54 PSU, with some ups and downs on the way. The temperature stayed within a tenth of a degree of 7 °C. [6]

![CTD salinity and temperature on 13 April, showing near-surface freshening and a small temperature range around 7 degrees Celsius.](../../site/assets/sensors/ctd-water-properties.png)

*One-minute averages from about a metre below the surface, 13 April, times in UTC. The two panels have their own scales. Source: SINTEF OceanLab data, CC0 1.0.*

Fresher water was reaching the buoy. The record doesn't show where it came from, or how deep it went. A profile from top to bottom would, and it would also show whether a layer of lighter water ends at 12 metres, where the unexplained band in the echogram does.

The water matters to the echosounder as well. Its software was set to 10 °C and 35 PSU, the defaults. The measured values were 6.9 to 7.1 °C and 28.8 PSU, which puts the speed of sound near 1472 m/s, and we redid the calculation with those. One salinity from one morning had to serve for every day and every depth. [1, 2]

The CTD also logged chlorophyll, turbidity, light (PAR), CDOM, pH and oxygen, as raw voltages and phase delays. They need each sensor's calibration to become physical units. [2, 6, 21]

Two comparisons are still to be done. One is to line up the currents with the echoes, depth by depth, and see which echoes drifted through. The other is to look at the ADCP's own echosounder, which recorded at 70, 90 and 120 kHz, for the band and the interference.

<!-- pagebreak -->

## 124 GB through 16 GB of memory

Two computers worked aboard the buoy, in the cabinet with the echosounder. The EK80's software only runs on Windows, so a small Windows PC ran that. Beside it was the computer that did the processing, a Syslogic RPC RS A4NX (I/O) with an NVIDIA Jetson Orin NX 16 GB module, running Ubuntu and Azure IoT Edge, with a 2 TB SSD. Both were on the buoy's network, with the Raspberry Pi that logs the observatory's sensors. [4, 18]

The Syslogic has no fan. It takes anything from 9 to 45 V DC, which suits a buoy that runs on batteries and a fuel cell, and its connectors lock. Syslogic rates the family for −25 to +70 °C and IP67/IP69, and builds it for shock and vibration. [4, 18]

It got through the whole recording in about six hours. To fit the work in 16 GB we cut every file at 100 metres, as some ran to 500 over a seabed at 74. We averaged the samples into bins of 0.106 metres, stored them as 32-bit numbers, and worked on 250 pings at a time. [1]

In October we ran the same code on a cloud worker of our Denoise Lab, on the EDITO DataLab, with up to eight CPUs. It took 6.3 hours. The two runs had different settings and hardware, so the times don't compare the machines, and neither was processing live. [1]

The shallow water caught us out. Our software took the deepest strong echo for the seabed, which here lies four to six metres below where the seabed starts. We changed it to look for the start of the echo, and to mask from half a metre above that, and made all the products again on 5 October. [1]

We store each cleaning step as a mask over the same data. Anyone can see what a filter removed, or try other settings without converting the raw files again.

## Power, and a way in

The WBT Mini was losing power and was power-cycled as a workaround, which left gaps in the recording. We still don't know why it lost power. Every ping has its own timestamp, so the gaps are easy to find, and anyone comparing the instruments has to allow for them. [3, 20]

The buoy is online but has no public address. Its computer dialled out instead: it opened an SSH connection to a server of ours, and we reached it back through that. From a desk on land we could open a Jupyter notebook on the buoy and look at the data where it was. [4]

<!-- pagebreak -->

## From one buoy to a network

One echosounder on one buoy for three and a half days gave us 1,196 files, a power fault, a noisy channel and a misplaced seabed. A network of buoys can expect some of that at every site, and someone has to sort it out each time.

The fixes carry over. OceanStream now has settings for a shallow, fixed site, and draws the seabed where its echo starts. The configuration for Munkholmen is in the repository, and a run at the next site can start from it. A computer on the buoy could also send only the finished products ashore, and keep the big files for the next boat. We haven't tried that over a long deployment, or measured what it would save.

Next time we want a power supply that holds, and a log of its voltage. We want one recording range and one ping rate from start to finish, the measured water properties set in the echosounder, and a reference sphere to calibrate it with.

We also want to measure what it costs. That means the price of an hour of good data, counting the boat trips and the hours someone spends checking it, the time from the last ping to a product that others can open, and how often a person had to step in. We don't have those figures for Munkholmen, and anyone deciding whether to pay for more buoys will ask for them.

## The data

The [story map](../../site/index.html) has the place, the photographs and the echograms side by side. The buoy's marker is its nominal position.

The [STAC catalogue](https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/products/collection.json) lists every day's products, as NetCDF, CSV, images and Zarr. The data products are CC0 1.0 and the code is MIT. We don't distribute the 124 GB of raw files. A Zenodo deposit is planned.

<!-- pagebreak -->

## Sources and credits

[1] [Munkholmen technical report](https://github.com/OceanStreamIO/oceanstream-munkholmen/blob/main/docs/report.md), status 6 October 2026. Deployment, processing times and findings.

[2] [Dataset description](https://github.com/OceanStreamIO/oceanstream-munkholmen/blob/main/metadata/dataset_README.md). Instrument coverage, processing, interpretation and calibration limits.

[3] [Recording gap table](https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/dataset/ek80/ek80_recording_gaps.csv). Ping counts checked against the five daily STAC Items.

[4] OceanStream's notes on the edge deployment, May 2026, unpublished. Hardware, installation and remote access.

[5] [ADCP five-minute current product](https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/dataset/adcp/munkholmen_adcp_currents_5min.nc). Speeds calculated from it, without the cells flagged for side lobes.

[6] [CTD one-minute product](https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/dataset/ctd/munkholmen_ctd_1min.csv). Salinity and temperature read from it.

[7] Nortek: [Understanding ADCPs](https://www.nortekgroup.com/knowledge-center/wiki/guide-to-understanding-adcps), [Signature100](https://www.nortekgroup.com/products/signature100) and [Performance limitations](https://support.nortekgroup.com/hc/en-us/articles/22160578387484-Performance-limitations). Doppler current measurements, beam geometry and boundary interference.

[8] NTNU: [OceanLab Node 4: Marine Observatory](https://www.ntnu.edu/oceanlab/node4). Buoy dimensions, moorings, site purposes and access for visiting instruments.

[9] SINTEF: [OceanLab Observatory: Trondheimsfjordens flytende laboratorium](https://www.sintef.no/fagomrader/ocean-space-centre/oceanlab-observatory-trondheimsfjordens-flytende-laboratorium/). Buoy mass and the shared observatory facilities.

[10] [OceanLab Observatory](https://oceanlabobservatory.no/), page updated 21 December 2022. Buoy model, four moonpools, profiling winch, deployment dates, data portal and API access.

[11] NTNU: [Communication and e-Infrastructure](https://www.ntnu.edu/oceanlab/communication-and-e-infrastructure). Shared communications, data collection, storage and analysis facilities.

[12] NTNU: [OceanLab overview](https://www.ntnu.edu/oceanlab). SINTEF–NTNU collaboration, four facilities and the link to FjordLab.

[13] Research Council of Norway: [2025 infrastructure roadmap](https://www.forskningsradet.no/siteassets/publikasjoner/2025/norsk-veikart-for-forskningsinfrastuktur-fra-2025.pdf), p. 78; [2020 roadmap](https://www.forskningsradet.no/siteassets/publikasjoner/2020/veikart-for-forskningsinfrastruktur.pdf), OceanLab entry. Coordinator and institutional partners.

[14] SINTEF: [Ocean Lab Day 2023](https://blog.sintef.com/ocean/ocean-lab-day-2023/), published 12 January 2024. The event on 1 December 2023 and transition into operation.

[15] NTNU: [FjordLab](https://www.ntnu.edu/norwegian-ocean-technology-centre/fjordlab). Locations, constituent laboratories and continuation of OceanLab within the Norwegian Ocean Technology Centre. Checked 3 November 2026.

[16] Intergovernmental Oceanographic Commission of UNESCO: [ocean-observation priorities, reposted by GOOS](https://www.linkedin.com/feed/update/urn:li:activity:7518623930031550466/). Checked 3 November 2026.

[17] [OceanStream's mission and approach](https://oceanstream.io/about/) and [platform overview](https://oceanstream.io/), checked 3 November 2026. What OceanStream is for.

[18] Syslogic: [RPC RS A4NX (I/O)](https://www.syslogic.com/de/jetson-orin-nx/rugged-computer-rpc-rs-a4nx-super-io), checked 3 November 2026. The manufacturer's specifications. The 2 TB SSD is from the deployment notes [4].

[19] Sea-Bird Scientific: [SBE 19plus V2 SeaCAT CTD](https://www.seabird.com/products/sbe-19plus-v2-seacat-ctd?id=60761421596), checked 3 November 2026. What the CTD measures.

[20] OceanStream's field team, 4 November 2026, on the power loss and the boat trip.

[21] Sea-Bird Scientific: [PAR sensor manual](https://www.seabird.com/hubfs/Product%20Assets/PAR%20Sensor/Manuals/SatPARrevB.pdf?hsLang=en), version B, 8 September 2025. How a PAR sensor's voltage is converted. The model fitted to the buoy remains to be confirmed.

[22] Wikipedia: [Munkholmen](https://en.wikipedia.org/wiki/Munkholmen), checked 12 December 2026. The island's history and position.

[23] [Day and night counts](https://library.oceanstream.io/oceanlab-storymap/assets/data/day-night.json), calculated from the published [38 kHz MVBS](https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/dataset/ek80/campaign/campaign_mvbs_short_pulse.nc) by [analyze_day_night.py](https://github.com/OceanStreamIO/oceanstream-munkholmen/blob/main/processing/story/analyze_day_night.py). Hour by hour, with sunrise and sunset at the buoy. 10 April is left out of the averages because of its false bottom.

Pine View Software AS led this work with SINTEF Ocean AS as R&D supplier and co-funding from Akershus fylkeskommune. EK80 loan: NTNU. Observatory, ADCP and CTD data: SINTEF OceanLab. Processing: OceanStream and echopype. Cloud platform: EDITO DataLab. Project photographs supplied by OceanStream.
