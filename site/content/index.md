---
title: Listening beneath Munkholmen
description: An echosounder in the floor of the SINTEF OceanLab buoy off Trondheim, April 2026, and what it heard by day and by night.
layout: munkholmen
---

<section class="hero" aria-labelledby="title">
<img src="assets/photos/IMG_8360.jpg" alt="The yellow SINTEF OceanLab Munkholmen buoy against the hills of Trondheim Fjord." fetchpriority="high" width="2000" height="1500">
<div class="hero-shade"></div>
<div class="hero-copy"><p class="eyebrow">Trondheim Fjord, Norway · 10–14 April 2026</p><h1 id="title">Listening beneath<br><em>Munkholmen</em></h1><p class="hero-deck">An echosounder in the floor of a buoy,<br>74 metres of fjord and 287,748 pings.</p><a class="primary" href="#intro">Follow the deployment <span aria-hidden="true">↓</span></a></div>
<div class="hero-bottom"><span>63° 27.45′ N &nbsp; 10° 22.33′ E</span><span>OceanStream / SINTEF OceanLab</span></div>
</section>

<section class="intro section-pad" id="intro">
<p class="eyebrow">The deployment</p>
<div class="intro-grid"><h2>An echosounder<br>in a yellow buoy</h2><div><p class="lead">On 10 April 2026 an echosounder started pinging through a hole in the floor of a yellow buoy off Trondheim. The last ping is from the early hours of the 14th. By then it had recorded 124 GB.</p><p>Nobody can do much with raw echosounder files until they have been converted, corrected for the water they were recorded in, and cleared of noise and seabed. OceanStream is our open-source software for that work. At Munkholmen we ran it aboard the buoy, on a computer with 16 GB of memory. In October we ran it again in the cloud, and published the results.</p><p>The buoy belongs to SINTEF OceanLab, and we did this together with SINTEF Ocean. <a href="article.html">Read the full field note <span aria-hidden="true">↗</span></a></p></div></div>
<figure class="mission-quote"><blockquote><p>From the deep sea to polar waters, gaps in observation mean gaps in the predictions people rely on to stay safe.</p></blockquote><figcaption>Intergovernmental Oceanographic Commission of UNESCO · <a href="https://www.linkedin.com/feed/update/urn:li:activity:7518623930031550466/">Post shared by GOOS ↗</a></figcaption></figure>
<dl class="numbers"><div><dt>3.5 days</dt><dd>from first ping to last, with gaps</dd></div><div><dt>287,748</dt><dd>pings</dd></div><div><dt>38 / 200 <small>kHz</small></dt><dd>two frequencies</dd></div><div><dt>16 <small>GB</small></dt><dd>memory in the buoy's computer</dd></div></dl>
</section>

<section class="instrument-guide section-pad" id="instruments" aria-labelledby="instruments-title">
<p class="eyebrow">Three instruments</p>
<h2 id="instruments-title">What the instruments measure</h2>
<div class="instrument-grid">
<div><h3>EK80 · Echoes beneath the buoy</h3><p>The echosounder sends a short pulse of sound straight down and listens. An echo that comes back after a tenth of a second has been to the seabed, 74 metres down, and back.</p><p>Fish, plankton, bubbles and the seabed all return some of the sound. The strength of an echo says how much came back. It doesn't say from what.</p></div>
<div><h3>ADCP · Water in motion</h3><p>An acoustic Doppler current profiler listens for echoes too, from particles drifting in the water. When they move, the pitch of the echo shifts. Four slanted beams turn that shift into the speed and direction of the current at each depth.</p><p>This one, a Nortek Signature100, also has a vertical beam, which works as a second echosounder.</p></div>
<div><h3>CTD · Water properties</h3><p>Conductivity, temperature and depth. Conductivity gives the salinity and pressure gives the depth. Salinity and temperature set the speed of sound, which turns the time an echo takes into metres.</p><p>Our CTD record is short: four and a half hours on one morning, about a metre below the surface.</p></div>
</div>
<p class="instrument-context">The echosounder and the ADCP, the computer aboard, and the way to the cloud. The arrows show which way the current ran, and how fast. <a href="article.html#what-the-instruments-measure">More on the instruments, with sources ↗</a></p>
<figure class="instrument-diagram"><div class="inline-architecture" tabindex="0" role="region" aria-label="Buoy-to-cloud diagram; scroll horizontally to explore"><!-- architecture-svg --></div></figure>
</section>

<section id="place" class="postdoc-map-section" aria-label="The location and field installation">

:::: storymap
```yaml
layout: floating
center: [10.39, 63.5]
zoom: 8.6
controls: {zoom: true, scale: metric, expand: true}
map: {minZoom: 5, maxZoom: 15, dragRotate: false, pitchWithRotate: false, attributionControl: {compact: false}}
sources:
  munkholmen:
    type: geojson
    data:
      type: Feature
      properties: {name: Munkholmen buoy}
      geometry: {type: Point, coordinates: [10.3722, 63.4575]}
layers:
  - id: munkholmen-buoy
    type: circle
    source: munkholmen
    paint: {circle-radius: 7, circle-color: '#dfae43', circle-stroke-color: '#ffffff', circle-stroke-width: 2}
```

## A fixed point in the fjord {center="10.39,63.5" zoom=8.6}

<p class="eyebrow">01 / The place</p>

The buoy is moored less than a kilometre from Munkholmen, the islet that gave it its name. Over the centuries Munkholmen has been a monastery, a fortress and a prison.

The yellow marker is the buoy. Everything the echosounder recorded comes from the 74 metres of water under that one point. The depth contours are from OceanStream’s basemap, in metres; Map layers has the whole basemap, and Esri’s satellite imagery.

<p class="caption">Drag to explore. Hold Ctrl or ⌘ while scrolling to zoom.</p>

## Bringing the transducer aboard {center="10.3722,63.4575" zoom=12.7}

<p class="eyebrow">02 / Into the buoy</p>

The transducer is the part that goes in the water. It came out by boat on the end of a metal pole, with its cable coiled around it, and went in through the buoy's door. NTNU lent us the echosounder it belongs to, a Simrad EK80 WBT Mini.

<button class="photo-button" data-photo="IMG_8365" aria-label="Enlarge the transducer being moved inside the buoy"><img src="assets/photos/IMG_8365.jpg" alt="The team moving the transducer assembly inside the Munkholmen buoy." loading="lazy" width="1500" height="2000"><span>Moving the transducer inside ↗</span></button>

## Installing through the moonpool {center="10.3722,63.4575" zoom=13.5}

<p class="eyebrow">03 / The installation</p>

A moonpool is a hole through the floor to the sea. Ralph from SINTEF lowered the transducer through this one until it looked straight down at the seabed.

At one point we had all taken a turn at a fuel cell bottle that wouldn't unscrew. Ralph tied a few knots in a short piece of rope and had it open in seconds.

<button class="photo-button" data-photo="IMG_8370" aria-label="Enlarge Ralph installing the transducer"><img src="assets/photos/IMG_8370.jpg" alt="Ralph from SINTEF installing the transducer in the Munkholmen buoy's moonpool." loading="lazy" width="1500" height="2000"><span>Ralph from SINTEF at the moonpool ↗</span></button>

<p class="caption">Project photographs supplied by OceanStream.</p>

::::

</section>

<section class="observatory-section section-pad" id="observatory" aria-labelledby="observatory-title">
<div class="section-heading"><div><p class="eyebrow">OceanLab / Shared field facilities</p><h2 id="observatory-title">A laboratory<br>on the water</h2></div><div><p class="lead">The buoy weighs ten tonnes and has a cabin you can stand up in. There are four moonpools, and a winch that lowers sensors through the water on its own.</p><p>Visiting instruments run on its power and its connection to shore. The trip from Trondheim takes about 20 minutes by small boat in good weather. Mobilis built the buoy, a DB24000, and Hydrosphere supplied it. It has been out here since October 2021.</p></div></div>
<dl class="numbers"><div><dt>5.2 <small>m</small></dt><dd>across</dd></div><div><dt>~5 <small>m</small></dt><dd>above the water</dd></div><div><dt>4</dt><dd>moonpools</dd></div><div><dt>3</dt><dd>anchors</dd></div></dl>
<div class="observatory-context">
<h3>SINTEF, NTNU and FjordLab</h3><p>SINTEF and NTNU set up OceanLab together. SINTEF Ocean coordinates it, with NTNU and SINTEF Digital as partners. The observatory is one of four facilities; the others are for subsea research, autonomous vessels and aquaculture.</p><p>FjordLab now builds on them, as part of the Norwegian Ocean Technology Centre, with laboratories in Trondheimsfjorden, around Hitra and Frøya, and in Ålesund.</p>
</div>
<p class="observatory-note">NTNU uses Munkholmen to test instruments and to follow what the river Nidelva does to the fjord. The observatory's second buoy, at Ingdalen, floats over 530 metres of water and watches what comes in from the Atlantic.</p>
<p class="sensor-source"><a href="https://oceanlabobservatory.no/">OceanLab Observatory</a> · <a href="https://www.ntnu.edu/oceanlab/node4">NTNU buoy specifications</a> · <a href="article.html#the-buoy">The buoy, with sources ↗</a></p>
</section>

<section class="echo-section section-pad" id="echoes">
<div class="section-heading"><div><p class="eyebrow">04 / The acoustic record</p><h2>Quiet by day,<br>speckled by night</h2></div><div><p class="lead">In daylight the middle of the fjord was close to empty at 38 kHz. Within an hour of sunset, small echoes appeared, from 15 metres down to the seabed. By sunrise they were gone. It happened on every night of the recording.</p><p>Between 15 and 65 metres, 1.76% of the averaged cells were louder than −75 dB at night and 0.06% by day, about thirty times fewer. <a href="article.html#quiet-by-day-speckled-by-night">How we counted ↗</a></p></div></div>
<div class="echo-controls"><fieldset><legend>Frequency</legend><div class="segmented"><button data-frequency="38" aria-pressed="true">38 kHz</button><button data-frequency="200" aria-pressed="false">200 kHz</button></div></fieldset><fieldset><legend>Day (UTC)</legend><div class="segmented"><button data-day="2026-04-13" aria-pressed="true">13 April</button><button data-day="2026-04-10" aria-pressed="false">10 April</button></div></fieldset><p id="echo-state" aria-live="polite">38 kHz · 13 April 2026</p></div>
<div class="echograms"><figure><div class="figure-heading"><span class="figure-number">A</span><h3>Before denoising</h3><span>Sv · full ping rate</span></div><a id="raw-link" href="assets/echograms/2026-04-13-38-raw.png" target="_blank" rel="noopener"><img id="raw-echo" src="assets/echograms/2026-04-13-38-raw.png" alt="38 kHz Sv before denoising on 13 April 2026, plotted by time and depth." loading="lazy"></a><figcaption>As recorded, on the factory calibration.</figcaption></figure><figure><div class="figure-heading"><span class="figure-number">B</span><h3>After processing</h3><span>MVBS · 10 s × 0.5 m</span></div><a id="mvbs-link" href="assets/echograms/2026-04-13-38-mvbs.png" target="_blank" rel="noopener"><img id="mvbs-echo" src="assets/echograms/2026-04-13-38-mvbs.png" alt="38 kHz MVBS after denoising, seabed masking and averaging on 13 April 2026." loading="lazy"></a><figcaption>Noise and seabed removed, then averaged. Select an image to see it full size.</figcaption></figure></div>
<div class="echo-note"><span aria-hidden="true">↳</span><p id="echo-note">Figure B at 38 kHz: specks until about 03:30, next to nothing through the day, specks again from 19:00. Times are UTC, two hours behind Trondheim. The band in the top 12 metres is there day and night, and we don't know what it is.</p></div>
<p class="fineprint">Published echograms, CC0 1.0. Colour is backscattering strength in dB. Gaps longer than two minutes are cut out and marked with a red dashed line.</p>
<details class="limits"><summary>What these echoes can't tell us</summary><div><p>Which animals made them, if animals did. That takes a net, a camera or more frequencies. Nor how many there were: the echosounder wasn't calibrated against a reference sphere, so its absolute levels are uncertain.</p><p>The 200 kHz channel is mostly noise. 99% of its averaged cells hold data in the top 10 metres, 34% between 10 and 30 metres, and 7% below that. The seabed mask also takes away anything within half a metre of the bottom.</p><p>We had one short salinity record, from the surface, and used it for every day and every depth. <a href="https://github.com/OceanStreamIO/oceanstream-munkholmen/blob/main/metadata/dataset_README.md">Read the dataset description ↗</a></p></div></details>
</section>

<section class="sensor-section section-pad" id="water" aria-labelledby="water-title">
<div class="section-heading"><div><p class="eyebrow">05 / Water around the instrument</p><h2 id="water-title">Currents and<br>changing water</h2></div><div><p class="lead">The buoy stays put and the water moves past it. Whatever made an echo can leave the beam by swimming down or by being carried off sideways, and on the echogram the two look the same.</p><p>The buoy moves up and down, though. By the echosounder's measure the seabed was between 72.7 and 74.6 metres away, depending on the tide.</p></div></div>
<article class="sensor-panel" aria-labelledby="currents-title">
<div class="sensor-copy"><div><p class="eyebrow">ADCP · 834 five-minute profiles</p><h3 id="currents-title">Three times faster at 24 metres than at 44</h3></div><div><p>At 24 metres the water typically ran at 0.059 m/s, some 200 metres in an hour. At 44 metres it was 0.019 m/s. Both are medians, of 833 and 831 five-minute profiles.</p><p>In five minutes, the upper current would carry something 18 metres. Lining the currents up with the echoes, depth by depth, is work we haven't done yet.</p></div></div>
<figure><a href="assets/sensors/adcp-currents.png" target="_blank" rel="noopener" aria-label="Open the full-size ADCP current figure"><img src="assets/sensors/adcp-currents.png" width="2280" height="919" loading="lazy" alt="Eastward ADCP velocity from 10 to 13 April and a median horizontal-speed profile. Grey gaps preserve missing samples and hatched bottom cells are excluded."></a><figcaption>Currents in five-minute averages. Negative means flowing west. Grey is missing data. The hatched cells near the bottom are spoiled by echoes off the seabed. <a href="assets/sensors/adcp-currents.png" target="_blank" rel="noopener">Open full-size figure ↗</a></figcaption></figure>
<p class="fineprint">The cells at 39.2 and 59.2 m have no valid speeds, and those at 69.2 and 74.2 m are flagged for seabed side lobes. Three missing files leave gaps of two hours. We kept the instrument's own quality flags and added none, which is too little for a study of the circulation.</p>
</article>
<article class="sensor-panel" aria-labelledby="ctd-title">
<div class="sensor-copy"><div><p class="eyebrow">CTD · 13 April, 06:22–10:49 UTC</p><h3 id="ctd-title">Fresher by lunchtime</h3></div><div><p>Between 08:22 and 12:49 in Trondheim, the surface water lost about half a gram of salt per kilogram: 29.02 to 28.54 PSU. The temperature stayed within a tenth of a degree of 7 °C. Fresher water was reaching the buoy. The record doesn't show where it came from.</p><p>The sensor sat a metre down the whole time. A profile from top to bottom would show whether a layer of lighter water ends at 12 metres, where the unexplained band does.</p></div></div>
<figure><a href="assets/sensors/ctd-water-properties.png" target="_blank" rel="noopener" aria-label="Open the full-size CTD water-property figure"><img src="assets/sensors/ctd-water-properties.png" width="2160" height="900" loading="lazy" alt="One-minute CTD salinity falls during the morning of 13 April, while temperature changes over a small range around 7 degrees Celsius."></a><figcaption>One-minute averages from about a metre down, times in UTC. The two panels have their own scales. <a href="assets/sensors/ctd-water-properties.png" target="_blank" rel="noopener">Open full-size figure ↗</a></figcaption></figure>
<p class="fineprint">The CTD logged chlorophyll, turbidity, light (PAR), CDOM, pH and oxygen as well, as raw voltages and phase delays. They need each sensor's calibration to become physical units.</p>
</article>
<p class="sensor-source">SINTEF OceanLab data · CC0 1.0 · <a href="assets/data/sensor-summary.json">Calculated summaries</a> · <a href="article.html#water-moving-past-the-buoy">More on the water, with sources ↗</a></p>
</section>

<section class="processing-section section-pad" id="processing"><div class="section-heading"><div><p class="eyebrow">06 / From edge to cloud</p><h2>124 GB through<br>16 GB of memory</h2></div><div><p class="lead">The computer aboard the buoy got through the whole recording in about six hours.</p><p>To fit it in memory we cut every file at 100 metres, since the seabed is at 74, averaged the samples into bins of 0.106 metres, and worked on 250 pings at a time. In October the same code ran on a cloud worker of our Denoise Lab, on the EDITO DataLab, in 6.3 hours.</p><p class="fineprint">The two runs had different settings and hardware, so the times don't compare the machines. Neither was processing live.</p></div></div><ol class="pipeline"><li><span>01</span><h3>Record</h3><p>EK80 raw files<br>Internal storage</p></li><li><span>02</span><h3>Compute</h3><p>echopype + OceanStream<br>Backscatter from raw samples</p></li><li><span>03</span><h3>Clean</h3><p>Noise filters + seabed mask<br>10 s × 0.5 m averages</p></li><li><span>04</span><h3>Publish</h3><p>Object storage + STAC<br>Open data products</p></li></ol><p class="field-note">The WBT Mini was losing power and was power-cycled as a workaround, which left gaps in the recording. SINTEF's team went out by boat several times because of it. We still don't know why it lost power.</p><div class="next-step" id="edge-hardware"><p class="eyebrow">Syslogic RPC RS A4NX (I/O)</p><h3>Computing aboard the buoy</h3><p>The computer has an NVIDIA Jetson Orin NX 16 GB module, a 2 TB SSD and no fan. It takes anything from 9 to 45 V DC, which suits a buoy that runs on batteries and a fuel cell. Syslogic rates the family for −25 to +70 °C and IP67/IP69, and builds it for shock and vibration. <a href="https://www.syslogic.com/de/jetson-orin-nx/rugged-computer-rpc-rs-a4nx-super-io">Manufacturer specifications ↗</a></p></div><div class="next-step"><p class="eyebrow">Access from shore</p><h3>A notebook on the buoy</h3><p>The buoy is online but has no public address, so its computer dialled out: it opened an SSH connection to a server of ours, and we reached it back through that. From a desk on land we could open a Jupyter notebook on the buoy and look at the data where it was.</p></div></section>

<section class="photo-strip" aria-label="More photographs from the project"><button data-photo="IMG_8352" aria-label="Enlarge photograph from the boat"><img src="assets/photos/IMG_8352.jpg" alt="A person aboard a small boat near the Trondheim waterfront." loading="lazy" width="2000" height="1500"></button><button data-photo="IMG_8377" aria-label="Enlarge photograph of instrument checks"><img src="assets/photos/IMG_8377.jpg" alt="A crew member checking equipment inside the buoy." loading="lazy" width="1500" height="2000"></button><div><p class="eyebrow">April 2026</p><p>Leaving Trondheim, and wiring the cabinet.</p><span>Photographs supplied by OceanStream.</span></div></section>

<section class="network-section section-pad" id="network" aria-labelledby="network-title">
<div class="section-heading"><div><p class="eyebrow">The next buoy</p><h2 id="network-title">From one buoy<br>to a network</h2></div><div><p class="lead">One echosounder on one buoy for three and a half days gave us 1,196 files, a power fault, a noisy channel, and a seabed that our software first drew several metres too deep. A network of buoys can expect some of that at every site.</p><p>The fixes carry over. OceanStream now has settings for a shallow, fixed site, and draws the seabed where its echo starts. The configuration for Munkholmen is in the repository, and a run at the next site can start from it.</p><p>Next time we want a power supply that holds, one recording range and one ping rate from start to finish, the measured water properties set in the echosounder, and a reference sphere to calibrate it with.</p></div></div>
<div class="network-next"><h3>What we'd measure next time</h3><p>The cost of an hour of good data, counting the boat trips and the hours someone spends checking it. The time from the last ping to a product that others can open. How often a person had to step in. We don't have those figures for Munkholmen, and anyone deciding whether to pay for more buoys will ask for them.</p><div class="network-links"><a href="article.html#from-one-buoy-to-a-network">More on this in the field note ↗</a><a href="https://oceanstream.io/about/">About OceanStream ↗</a></div></div>
</section>

<section class="access section-pad" id="data"><p class="eyebrow">Data and code</p><h2>The data is open.</h2><p class="lead">The echograms, the currents, the CTD record and the code that made them.</p><div class="access-links"><a href="https://oceanstream-bucket.s3.waw3-1.cloudferro.com/munkholmen/products/collection.json"><span>Every day's products</span><strong>STAC catalogue ↗</strong></a><a href="assets/listening-beneath-munkholmen.pdf"><span>The field note, illustrated</span><strong>Download PDF ↓</strong></a><a href="https://github.com/OceanStreamIO/oceanstream-munkholmen"><span>Code, settings &amp; known limits</span><strong>Project repository ↗</strong></a></div><p class="fineprint">Data products: CC0 1.0. Code: MIT. We don't distribute the 124 GB of raw files. A Zenodo deposit is planned.</p></section>
