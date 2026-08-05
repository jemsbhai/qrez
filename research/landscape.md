# Screen-to-Camera Data Transfer via Streaming Visual Codes: Landscape, Comparison, and Publication Assessment

Status: literature landscape and venue assessment. Input to EXP-001 planning (optical-learned-demux, rate branch).
Compiled: 2026-08-04. Method: targeted web search across tool repositories, deployed standards, and the academic SCC literature. All numbers are as reported by the cited authors; none have been independently reproduced. Items marked [unverified] are self-reported demo figures without peer review. This document makes no empirical claims of its own.

---

## 1. Field taxonomy

The formal field is screen-to-camera communication (SCC), a branch of optical camera communication (OCC) within optical wireless communication (OWC). The 2024 IEEE Access survey (Sewpersadh et al., DOI 10.1109/ACCESS.2024.3461970) frames the screen-camera pair as a massive MIMO system: millions of emitting pixels paired with millions of photosites. Four regimes partition the literature:

1. Visible hand-designed codes, temporally streamed (txqr, qrfontain, Decimen, libcimbar, BC-UR, BBQr). Objective: maximum reliable rate or maximum reliability; visual appearance unconstrained.
2. Visible hand-designed codes, academic systems (PixNet, COBRA, LightSync, Rain Bar, SBVLC, MAMBA). Same objective, with channel engineering (OFDM, sync-free layouts, adaptive block sizing).
3. Hidden (imperceptible) codes embedded in ordinary content (InFrame, InFrame++, HiLight, TextureCode, ChromaCode, DeepLight, Revelio). Objective: rate subject to a hard human-imperceptibility constraint. Rates are orders of magnitude lower.
4. Learned encoder/decoder systems (HiDDeN, LFM, StegaStamp, Deep D2C-Net, DeepLight decoder, Revelio decoder, SteganoGAN in the digital-only case). All published instances to date operate in the imperceptible / low-payload regime.

The one-way channel (no feedback path) is the defining transport constraint. The community's converged answer is rateless erasure codes: LT / Luby transform codes (txqr, BC-UR, Decimen), wirehair (libcimbar), with RaptorQ as the obvious untried-in-public upgrade.

---

## 2. Master comparison table

Columns: reported rate figures are quoted verbatim in the units the source used. "n/c" = not captured in this search pass (the number may exist in the primary source; do not treat as "not reported by the authors" without checking).

| System | Year / Venue | Regime | Symbology / modulation | Transport / ECC | Reported performance | Hardware / conditions | Notes |
|---|---|---|---|---|---|---|---|
| PixNet | 2010, MobiCom | Visible, academic | 2D OFDM over LCD pixels, cyclic prefix, perspective/blur equalization | OFDM-native | Up to 12 Mb/s at 10 m; view angles to 120 degrees | Off-the-shelf LCD + camera (2010 era) | The rate ceiling reference for the whole field |
| COBRA | 2012, MobiSys | Visible, academic | Custom 2D color barcode | Adaptive block size/layout vs blur | n/c | Phone screen to phone camera | Real-time decode on 2012 phones; directionality argued as a security property |
| LightSync | 2013, MobiCom | Visible, academic | Color barcode | Sync-free decoding across mismatched frame rates | n/c | Phone-to-phone | Solves transitional (mixed) frame problem |
| SBVLC | 2014, INFOCOM | Visible, academic | 2D barcode streams | Security-oriented protocol | n/c | Phone-to-phone | Security/privacy angle for NFC-like exchange |
| Rain Bar | 2015 | Visible, academic | Color barcode, high-capacity layout | Flexible frame sync + code extraction designed jointly | n/c | Phone-to-phone | Argues blur, sync, ECC must be co-designed, not patched separately |
| MAMBA | ~2016 | Visible, academic | Color barcode | Adaptive, bidirectional feedback; rate/length adaptation | n/c | Phone-to-phone | Decoding cost scales with block count, not pixel count |
| InFrame | 2014, HotNets | Hidden | Complementary high-frame-rate frames (flicker fusion) | n/c | ~12.8 kbps at 120 FPS (preliminary), imperceptible | 120 Hz display | First flicker-fusion multiplexing of humans + devices |
| InFrame++ | 2015, MobiSys | Hidden | Improved complementary-frame embedding | n/c | n/c | 120 Hz display | Simultaneous viewing + hidden channel |
| HiLight | 2015, MobiSys | Hidden | Pixel translucency (alpha channel) changes atop any content | n/c | n/c | Off-the-shelf smart devices | No visible coded imagery at all |
| TextureCode | 2016, INFOCOM | Hidden | Texture-adaptive embedding regions | n/c | Higher invisibility, lower throughput than InFrame line | - | Identified residual flicker in smooth regions of prior work |
| ChromaCode | 2018, MobiCom | Hidden | Perceptually uniform lightness modulation in CIELAB, adaptive to lightness + texture | Concatenated coding | >700 kbps raw; 120 kbps goodput at BER 0.05; imperceptibility confirmed by user study | Screen to smartphone | The hidden-regime rate reference |
| DeepLight | 2021, IPSN | Hidden, learned decoder | Blue-channel-only intensity modulation | DNN decoder decodes all bits of a frame jointly; DNN screen extraction (IoU >= 83%) | Frame error rate < 0.2; goodput >= 0.95 kbps; ~2 m, handheld | Real-world displays, smartphone | Decoder tolerates screen-extraction error; rate is three orders below visible systems |
| Deep D2C-Net | 2021, Optics Express | Hidden, learned end-to-end | CNN encoder embeds bits in displayed image; CNN decoder | Noise layers during training | Beats prior art on PSNR and BER (figures in paper) | Display to smartphone | Hybrid conv layer design |
| LFM (Light Field Messaging) | 2019, CVPR | Hidden, learned end-to-end | Learned embedding + recovery through a learned camera-display transfer function (CDTF) | CDTF trained on 1.9 TB across 25 camera-display pairs | n/c (low-payload regime); no multi-frame synchronization needed | Consumer displays + smartphones | Key negative finding: naive learned embedding without light-transport modeling fails entirely; per-pair channel variation is large |
| StegaStamp | 2020, CVPR | Hidden (print + display), learned end-to-end | Learned perturbation of natural images | Differentiable distortion pipeline (perspective, blur, color, noise, JPEG); error-corrected payload | 56-bit error-corrected payloads, real-time in-the-wild decode | Printed photos and displays, phone camera | The canonical learned physical code; payload is tiny by design |
| SteganoGAN | 2019 | Digital-only steganography | Learned dense encoder | Adversarial training | 4.4 bits per pixel (no physical channel) | Digital images only | Upper-bound intuition for learned embedding density absent a physical channel |
| UnseenCode | ~2019 | Hidden | - | - | Up to 2.5 kbit per code, <5% error | Various screen/camera settings | - |
| Revelio | 2025, ICASSP | Hidden, learned decoder | Flicker fusion in OKLAB; information in pixel-region shapes; spatially adaptive flicker | Two-stage neural decoder, weighted differential accumulator | n/c | Standard smartphone cameras; interactive TV use case | Active 2025 line |
| Event-camera OCC | 2025, RA-L | Visible/LED OCC | Event-camera reception | Motion-aware decoding | n/c | Event cameras | Sensor-side frontier; sidesteps rolling shutter and frame quantization |
| Ring-structure concatenated coding | 2025, ICAIIC | Visible, academic | - | Concatenated channel coding for screen-camera links | n/c | - | Coding-theory refinement line is active |
| txqr | 2018, tool (Go) | Visible, tool | Standard QR, animated | LT fountain codes (upgraded from naive repetition) | 13 KB in 501 ms; author states "almost 25kbps". Note: 13 KB / 0.501 s is ~26 KB/s, i.e. ~207 kbit/s; the source's unit usage is internally inconsistent. Treat the ratio (fountain vs repetition, large latency win) as the reliable finding, not the absolute unit | Phone reading a screen | First widely known fountain-coded animated QR tool |
| qrfontain | tool (Python) | Visible, tool | Standard QR, animated | Fountain code; any-order, any-entry-point decode | n/c | Desktop/phone | Python reference implementation |
| Decimen Optical Transfer | 2026, tool (browser) | Visible, tool | Dense QR, stacked codes, 120 fps sender | LT fountain codes; 20-byte self-describing per-frame headers (session, sequence, block count/size, length, hash); zxing-cpp WASM decode | 128 KB/s handheld, 186 KB/s propped [unverified, self-reported demo] | 120 fps ProMotion phone sender, phone camera receiver, browser only | Current practical high-water mark for pure QR phone-to-phone; engineering findings: iOS misreports camera fps unless exact mode is demanded; float divergence in Math.log across JS engines desynchronized fountain distributions |
| libcimbar | ongoing, tool (C++) | Visible, tool, custom symbology | Cimbar: 1024x1024 grid of 8x8 tiles; 16 symbols (4 bits) + 4-8 colors (2-3 bits) per tile via image-hash matching | Reed-Solomon 30/155 per block; wirehair fountain transport; zstd compression | 9300 B raw per frame, 7500 B after ECC; ~850 kbit/s (~106 KB/s) monitor to smartphone; files to 33 MB | Monitor sender, smartphone receiver (dedicated app) | The strongest public evidence that leaving QR symbology behind pays; RS acknowledged as mismatched to 1-3 bit tile errors |
| BC-UR / Animated QR (Blockchain Commons) | 2020-, standard | Visible, deployed standard | Standard QR, alphanumeric mode | CBOR payload fragmentation; LT fountain codes; CRC32 whole-message check; start at any frame | Reliability-first; rate not the objective | Hardware wallets (Jade, Keystone, etc.), Sparrow coordinator | Production-hardened; ERC-4527 standardizes it for Ethereum; the existence proof that fountain-coded animated QR is trusted for key material |
| BBQr | standard (Coldcard) | Visible, deployed standard | Standard QR, animated | Differs from UR mainly in error correction approach | Reliability-first | Coldcard signing devices | Coordinator software auto-selects UR vs BBQr per device |
| Streaming QR survey (Sewpersadh et al.) | 2024, IEEE Access | Survey | - | - | Reports up to 24x data storage improvement from symbology enhancement; 900 kbps achievable throughput for streaming QR; 7.6673 Mbps achievable if distortion were eliminated | - | Full text read 2026-08-04 (A1 complete). Extracted systems in Section 2b. Key findings: RGB-layered colour QR streaming is established prior art; rateless/fountain transport is entirely absent from the surveyed academic line |

---

## 2b. Systems extracted from the survey full text (A1, 2026-08-04)

Numbers below are quoted from Sewpersadh et al. 2024 (prose and Table 6). Reference numbers in brackets are the survey's own.

| System | Year / Venue | Setup | Reported rate | Notes |
|---|---|---|---|---|
| Langlotz and Bimber [22] | 2007, ISVC | 4D barcodes (width, height, colour, time); Data Matrix in RGB layers; animated GIF loop; phone receiver | 1400 characters transferred (no rate stated) | Earliest colour x time multiplexed streaming. RGB layering used partly for redundancy; intensity decoding failed on 2007-era phone cameras |
| VCode, Liu et al. [19] | 2008, IEEE Trans. Multimedia | Custom rectangular matrix barcode, RS FEC, GIF loop, Hough-transform detection | 3.3 kbps | |
| COBRA, Hao et al. [23] | 2012, MobiSys | 5-colour custom matrix barcode, HSV-space decoding, timing reference blocks, corner trackers | 225 kbps at 5 inch separation | Fills the n/c cell in Section 2 |
| Vanderhulst and Trappeniers [21] | 2013, PerCom Wksp | Standard QR + custom 3-byte header (index, amount, parity), sequences to 256 frames, video loop | 336 bps (V1, 3 FPS) to 472 kbps (V40, 20 FPS) | The 16-frame structured-append limit is what headers replace |
| CamTalk, Xie et al. [24] | 2013 | Bidirectional via front-facing cameras and screens | 3 kbps | 2 MP front cameras cited as the bottleneck |
| Fath et al. [27] | 2014, Photonics Research | Inflight screen to phone; RGB-layered colour QR (3x); meta code + payload code side by side; temporal sequence-wise FEC; tx rate at half capture rate | 18.4 to 54.29 kbps standard; 120.43 kbps colour | Sequence-wise (temporal) FEC shown superior to per-frame FEC. Closest surveyed relative of rateless thinking, but still fixed-rate |
| Motahari and Adjouadi [55]; Rathod and Ubale [56] | 2015; 2018 | DPSK + OFDM barcode modulation transplanted from RF | under 8 percent error with motion blur present | RF-technique transplant line |
| Freire and Di Francesco [25] | 2016, WoWMoM | Bidirectional, TCP-like protocol with SYN/ACK over dual screen-camera links | 3.2 kbps at 17 cm | Front-facing camera resolution cited as limiter |
| Xie et al. [31] | 2016, IEEE Access | 19 inch LED monitor to webcam at 50 cm | 24.6 to 68.3 kbps | Best: 4500-bit codes, 16 FPS, high FEC |
| Toh et al. [53] | 2016, WTS | Trifurcated data into R, G, B QR codes, layered into one colour matrix barcode; greyscale-separation decoding | no rate stated in survey | Phone-to-phone image and text exchange |
| TETRIS, Stafford et al. [32] | 2017, IEEE MASS | Phone-to-phone custom colour matrix barcode, 4 colours, timing strips, coloured corner blocks | 311.22 kbps max at 10 FPS, 10 percent FEC | |
| Lee et al. [54] | 2017, ICASI | ARQ retransmission over dual bidirectional links | 2.4 kbps | Camera synchronization and autofocus cited as the degraders |
| Mondal et al. [26] | 2018, I2CT | Commodity PCs, LED monitors + webcams, full duplex, base128 encoding | 60 kbps at 15 FPS | |
| Westhuizen and Chai [20] | 2018, Electronics Letters | 3D dynamic barcode (stacked 30x30 custom matrix) | 4.976 kbps (720p, 30 FPS); 3.552 kbps (1080p, 60 FPS); 99 percent efficiency | Reported as stated, including the counterintuitive 1080p decrease |
| QRStream, Mao/Chi et al. [28] | 2019, IEEE EMBC | Healthcare text transfer; metadata + payload frames, md5sum verification | 6.96 kbps at 500 ms frame interval, 4096-bit codes | |
| Liu et al. [57] | 2020, IOP MSE | Phone-to-phone; RGB-multilayered dynamic QR (3x); 15 FPS screened, 30 FPS recorded | 900 kbps colour; 300 kbps standard (Table 6 lists 150 to 900 kbps across FPS settings) | The survey's headline smartphone number |
| FareQR, Wang et al. [10] | 2020, IEEE/ACM SEC | RGB outline border locates the refresh line and de-obfuscates mixed transitional frames; Savitzky-Golay filtering for ambient light; Huawei P10 at 27 FPS to OnePlus 7 at 60 FPS | rate not stated in survey; 6 kb colour codes at 100 LUX | Transitional-frame elimination line, part 1 |
| RescQR, Han et al. [11] | 2024, IEEE Trans. Mobile Computing | Outline borders + Viterbi recovery of blurred transitional rows; front-camera distance estimation for density adaptation; monitor to phone at 45 cm (prose says 24 inch display, Table 6 says Samsung 19 inch) | 804 kbps at 30 FPS tx, 60 FPS capture | Most recent journal baseline; mandatory comparison for any new system |
| PixNet, Perli et al. [51], detail rows | 2010, MobiCom | Dell 30 inch LCD at 200 cm, streaming QR V5 | 1.544 Mbps (Nokia N82 phone, granularity 5); 3.47 Mbps (Casio EX-F1, granularity 2); 7.6673 Mbps (Nikon D3X, granularity 2) | The 12 Mbps at 10 m figure was PixNet's own OFDM matrix barcode with digital cameras, not QR. 33 percent throughput decline at 120 degree viewing angle |

Static and print-domain capacity multipliers (not streaming systems):

- Blasinski [41] and Bulan et al. [42]: CMY per-colorant-channel barcodes with interference cancellation, 3x, print domain (IEEE Trans. Image Processing 2013).
- Andre and Ferreira [45]: CMY primaries times 2 intensity levels per channel = 6 layers, 6x capacity (Electronics Letters 2014). Static.
- Galiyawala and Pandya [44]: n layers via 2^n colours; 24x claimed with 2^24 colours; measured at n=14: 53.157 s to multiplex and 1236.105 s to demultiplex, offline (INDICON 2014). Unusable for streaming as published.
- Abas et al. [49]: 24x monochrome / 9x colour via compression + multiplexing + multilayer colourizing, simulation only (2020).
- Huang et al. [46], [47]: multiplexed colour QR with direct readability via greyscale segmentation (2022, 2023). Layer counts and rates to be pulled in A2.
- Vongpradhip [43]: 3 QR codes into one via 8 special characters with 3-bit mappings; symbol-domain multiplexing, not colour layering. This resolves the Fig. 33 question from pass 1.
- Melgar et al. [38]: 5-colour CQR, 2x (2012). Taveerad and Vongpradhip [39]: 16 colours, 4 bits per module, reduced readability (2015). Grillo et al. [40]: log2 N bits per module (2010).

Cross-cutting survey facts worth retaining: transmitting at rates the camera can complete means only 12 to 15 percent of screen display capability is used [11]; screen refresh reaches 120 to 144 Hz while cameras capture at 30 to 60 FPS, making the camera the bottleneck; and the survey's transport mechanisms are exclusively per-frame RS FEC, fixed-rate temporal FEC, ARQ, and video looping. No rateless code appears anywhere in its 60 references.

---

## 3. Channel impairment inventory

Every system above is an answer to some subset of these. Any new system must state its position on each.

1. Perspective distortion (off-axis capture). PixNet: corner detection + OFDM phase correction. QR/cimbar: finder patterns + homography.
2. Motion and defocus blur. COBRA: adaptive block sizes. StegaStamp: differentiable blur in training.
3. Frame synchronization and transitional frames: sender refresh and receiver shutter are unsynchronized, so captures straddle two displayed codes. LightSync's core problem; Decimen treats it as normal loss absorbed by fountain coding; the survey treats transitional-frame elimination as a distortion class, with FareQR's RGB outline borders (locate the refresh line, de-obfuscate mixed regions) and RescQR's Viterbi recovery of blurred transitional rows (804 kbps) as the strongest published fixes.
4. Rolling shutter: rows sampled at different times, mixing frames within one capture; named by the survey as a fundamental equipment constraint. Event cameras (RA-L 2025) sidestep it entirely.
5. Display refresh vs camera fps aliasing, and platform dishonesty about actual fps (Decimen's iOS finding).
6. ISP nonlinearity: auto-exposure, auto white balance, tone mapping, denoising, demosaicing. LFM's central result: the camera-display transfer function is large, pair-specific, and must be modeled (they used 1.9 TB across 25 pairs) or learned embedding fails outright.
7. CFA / Bayer sampling lattice: all surveyed decoders operate post-ISP on reconstructed RGB. None exploit the raw mosaic lattice. This is the EXP-001 premise; it survives this literature pass, subject to the survey full-read (Section 5, action A2).
8. Ambient light and screen brightness variation.
9. Flicker fusion constraint: binds regime 3 only. A visible-rate system deliberately discards it, which is exactly why the visible regime is 100-1000x faster.
10. One-way transport: rateless codes are the settled answer; the open sub-questions are degree-distribution consistency across implementations (Decimen's Math.log finding) and RaptorQ vs LT vs wirehair overhead at SCC block counts.

---

## 4. Where the numbers stand (rate landscape)

Corrected after the survey full-read. Conditions are not comparable across rows; every figure carries its setup.

- Hidden regime goodput: ~1 kbps (DeepLight) to 120 kbps (ChromaCode). Payload-per-frame in learned systems: 56 bits (StegaStamp) to ~2.5 kbit (UnseenCode).
- Visible academic line, smartphone receiver: 3.3 kbps (VCode, 2008) to 225 kbps (COBRA, 2012) to 311 kbps (TETRIS, 2017) to 472 kbps (V40 video loop, 2013) to 804 kbps (RescQR, 2024) to 900 kbps (Liu et al. RGB 3x, 2020). PixNet's streaming-QR stack with a 2010 phone (Nokia N82): 1.544 Mbps at 2 m.
- Visible academic line, precision receivers: 3.47 Mbps (Casio EX-F1 high-speed camera) and 7.6673 Mbps (Nikon D3X DSLR), streaming QR at 2 m; 12 Mbps at 10 m with PixNet's own OFDM matrix barcode and digital cameras.
- Visible practical tools: ~850 kbit/s (libcimbar, custom symbology, monitor to phone) to ~1.0-1.5 Mbit/s (Decimen, dense QR + 120 fps + stacking, phone to phone) [unverified].

Structural observation, restated precisely: the published smartphone-receiver ceiling has been flat at roughly 0.8 to 1.5 Mbps from 2010 (Nokia N82, 5 MP class) through 2024 (RescQR on modern flagships), across a period in which phone cameras gained more than an order of magnitude in resolution, frame rate, and raw-capture capability. The survey's own DSLR rows prove the same displayed content supports 2 to 5 times more through a better receiver alone, and it notes that only 12 to 15 percent of screen display capability is used at camera-manageable frame rates. The binding constraints are receiver processing, symbology, fixed-rate FEC, and the transitional-frame problem, not channel physics. The unverified Decimen figure sits at parity with the 2010 PixNet-plus-phone number, which sharpens rather than weakens the headroom argument.

---

## 5. Gap analysis (stated falsifiably)

Each gap is written as a claim that a single counterexample paper would kill. Verification actions are listed in Section 7.

- G1 (revised after A1; the original broad form is falsified). Colour-layered QR streaming as such is established prior art: RGB 3x layering in streaming systems dates to Langlotz and Bimber (2007) and Fath et al. (2014), with Liu et al. (2020) reaching 900 kbps phone-to-phone, and 6x static layering shown by Andre and Ferreira (2014). What remains unpublished, on the survey's own coverage: (a) more than 3 simultaneous payload layers decoded in real time (Galiyawala and Pandya's 24x scheme needed 53 s to multiplex and 1236 s to demultiplex 14 layers, offline; Abas et al.'s 24x is simulation only); (b) any nonlinear or learned demixer (every surveyed decoder separates layers by linear channel inversion, greyscale conversion, or interference cancellation); (c) any rateless transport. Revised, defensible claim: no published streaming system decodes more than 3 overloaded payload layers per frame in real time, and none uses a learned demixer. multispecqr (up to 9 palette layers with CNN unmixing) sits exactly at this boundary, and the 1236-second offline demultiplex figure is the strongest available motivation sentence for learned demixing. Risk level: low for the revised claim, pending the A2 pull of [46] and [47] (2022-2023 direct-readability multiplexed colour QR), which are the only cited works that could plausibly encroach.
- G2. Every published learned encoder/decoder for the display-camera channel targets the imperceptible, low-payload regime (56 bits to ~2.5 kbit per frame; goodputs at or below ~1 kbps except ChromaCode-class hand-designed systems). No published work applies end-to-end learned code design to the visible maximum-rate regime, where all competitive systems (QR, cimbar, OFDM) are hand-designed. Risk level: low; the partition held across every source in pass 1 and across all 60 survey references in A1 (the survey contains no learned encoder or decoder of any kind). A dedicated search for learned visible barcode variants remains queued (A3).
- G3. No surveyed decoder operates on raw CFA data; all are post-ISP. Risk level: low; confirmed against the survey full text, where every surveyed decoder operates on post-ISP RGB, HSV, or greyscale data. Raw-sensor decoding exists in adjacent OCC/LED work, so scope the claim to screen-to-camera symbol decoding (A4).
- G4. No energy accounting exists anywhere in this literature: no joules per delivered megabyte, no comparison against BLE / Wi-Fi Direct / NFC / AirDrop energy cost for the same transfer. Risk level: low, confirmed against the survey full text (no energy figures anywhere in its 60 references). This is a distinctive, portfolio-aligned axis (TOML / joules-per-task lineage) that no one in either the tool or academic tier touches.
- G5 (strengthened after A1). The academic streaming-QR line and the fountain-coded tool line are disjoint literatures. The survey's transport mechanisms are exclusively per-frame RS FEC, fixed-rate temporal sequence-wise FEC (Fath), ARQ retransmission (Lee), and brute-force video looping; no rateless code appears in its 60 references, and txqr, BC-UR, cimbar, and Decimen are absent. Conversely, the tool line has never adopted the academic line's transitional-frame recovery (FareQR outline borders, RescQR Viterbi) or colour layering. A system that merges the two sides inherits a clean related-work narrative and an immediate additive rate advantage from each. RaptorQ (RFC 6330) remains untried in both lines.

---

## 6. Publication assessment

### 6.1 Direct answer on this document

This landscape, and any comparison-table paper built from it, is not top-tier publishable. A competent survey already exists (IEEE Access 2024). A deeper survey would target ACM Computing Surveys or IEEE COMST, which is a different project with a different effort profile and is not recommended given the portfolio.

### 6.2 The three latent papers and their venues

Shape A. Systems rate-record paper. "A visible screen-to-camera link at N Mb/s phone-to-phone," built from: custom symbology (qrez direction or cimbar-successor), overloaded color layers with learned demixing, channel-adaptive modulation, RaptorQ transport, measured across many device pairs. Natural venues: MobiCom, MobiSys (this literature's home: PixNet MobiCom 2010, COBRA MobiSys 2012, LightSync MobiCom 2013, InFrame++ MobiSys 2015, ChromaCode MobiCom 2018), secondarily SenSys / NSDI. These are top-tier systems venues. ICLR is the wrong venue for this shape and it would be rejected there on scope regardless of quality. Bar to clear: a real, reproducible rate record with honest baselines rerun on identical hardware, not quoted numbers: libcimbar, a QR+fountain stack, an RGB-layered colour streamer reproducing the Liu et al. 3x scheme, and RescQR-style transitional-frame recovery where code is obtainable; plus multi-pair generalization and full-stack reliability (file-level hash verification, not frame-level BER only). Published numbers to beat: 900 kbps (Liu 2020, phone-to-phone colour), 804 kbps (RescQR, IEEE TMC 2024, monitor-to-phone), and 1.544 Mbps (PixNet streaming QR with a 2010 phone at 2 m).

Shape B. ML methodology paper. "End-to-end discovery of high-rate visible optical codes," framed as: learning discrete modulation constellations through a physical, partially non-differentiable channel; a differentiable or hybrid measured-channel simulator (EXP-001 data becomes the training channel); sim-to-real transfer measured explicitly; and an analysis section showing what structure the learned code discovers (the interesting scientific payoff: does gradient descent rediscover finder patterns, OFDM-like frequency allocation, CFA-lattice alignment?). Natural venues in order of cultural fit: CVPR (the StegaStamp / LFM lineage lives there and reviewers understand physical-channel learning), then NeurIPS, then ICLR. ICLR is viable only if the methodological contribution stands independent of the application, for example a general technique for learning discrete codes through non-differentiable physical channels, demonstrated on the screen-camera channel as the flagship plus at least one secondary channel. Without that generality, expect the "engineering application, resubmit to a systems or vision venue" review. This is the honest answer to the ICLR question: possible, but it is the highest-risk of the viable top-tier targets, and the paper must be built for it from day one rather than reframed into it.

Shape C. Measurement and limits paper. "The capacity of the smartphone optical channel": the pre-registered reachable-region measurement (EXP-001) extended into an information-theoretic ceiling estimate per device pair, the gap between ceiling and deployed systems, and joules per delivered megabyte versus BLE, Wi-Fi Direct, NFC, and AirDrop. Venues: MobiCom (measurement papers are welcome), IEEE JSAC or TMC for the journal version. This shape is also the empirical foundation both A and B cite, and the energy axis (G4) makes it distinctive rather than incremental.

### 6.3 Adversarial reviewer pass (pre-mortem, per lab-runner 9c)

1. Critical. Novelty collisions, two-sided. Learned-code side: LFM / StegaStamp / DeepLight / Deep D2C-Net, defended by the regime partition (imperceptible low-payload vs visible max-rate), which survived A1 across all 60 survey references; A3 still pending. Colour-multiplexing side: any claim of novelty for colour-layered streaming as such is now known to be false (2007-2020 prior art, Section 2b); claims must be scoped to layer count beyond 3 in real time, learned demixing, and rateless transport. If A3 surfaces published learned visible high-rate codes, Shape B collapses to an improvement paper and should be redirected to Shape A.
2. Critical. Baseline honesty. Quoting Decimen's self-reported 186 KB/s or libcimbar's 850 kbit/s as baselines without rerunning them on the paper's own hardware is a strawman-adjacent weakness and violates the no-strawman rule. Both are open source; both must be rerun.
3. Major. Per-pair channel variation. LFM's central finding is that the camera-display transfer function varies strongly across the 25 pairs they measured. Single-device-pair results will be attacked immediately. Minimum: 3 sender displays x 3 receiver cameras, reported per-pair.
4. Major. Sim-to-real gap. Any learned code trained in simulation must report the simulated-vs-physical rate gap explicitly, with the measured channel (EXP-001) as the bridge.
5. Major. Statistical rigor: multi-run, multi-distance, multi-illumination, confidence intervals on every rate figure, per lab-runner defaults. Every number traceable to a logged EXP.
6. Minor. Unit hygiene. This literature confuses KB/s and kbps repeatedly (the txqr row is an object lesson). All reporting in bits per second with explicit conversion.
7. Minor. If claiming "capacity," the channel model assumptions (bandwidth definition, noise model, synchronization assumptions) must be stated or the word must be avoided.

### 6.4 Recommended strategy

Conference-first, matching the stated program strategy for optical-learned-demux: Shape C (measurement + energy) as the fast, fully controllable first paper directly on top of EXP-001; Shape A or B as the flagship depending on where EXP-001 says the headroom is. If the reachable-region data shows large unexploited chroma/spatial-frequency margin, Shape B (learned codes, CVPR-first) is the stronger flagship; if the margin is mostly protocol and symbology, Shape A (MobiCom) is. Decision point deliberately deferred until EXP-001 data exists.

---

## 7. Action items before any novelty claim ships

- A1. COMPLETE (2026-08-04). Survey full text read from user-supplied PDF. Extractions in Section 2b; G1 revised (broad form falsified, narrow form stated), G2/G3/G4 confirmed against all 60 references, G5 strengthened (disjoint literatures). Fig. 33 context resolved: Vongpradhip's multiplexing is symbol-domain (special characters), not colour layering.
- A2. Pull primary texts to bound revised G1: [46] and [47] Huang et al. (Electron. Lett. 2022; Chin. J. Electron. 2023, direct-readability multiplexed colour QR; the only encroachment risk on the more-than-3-layers claim), [11] RescQR (IEEE TMC 2024, strongest recent baseline, check for code release), [57] Liu et al. (2020, the 900 kbps setup details), [27] Fath et al. (2014, temporal FEC scheme), [41] Blasinski (IEEE TIP 2013, interference cancellation math), [44] Galiyawala and Pandya (2014), [45] Andre and Ferreira (2014), [49] Abas et al. (2020), [53] Toh et al. (2016).
- A3. Dedicated searches for learned visible high-rate codes ("neural barcode design," "learned 2D code," "differentiable barcode," "end-to-end modulation learning display camera") to pressure-test G2.
- A4. Scope G3 by checking raw-sensor decoding in the adjacent LED-OCC literature so the claim is stated for screen-to-camera symbology only.
- A5. Rerun libcimbar and one QR+fountain stack (qrfontain or Decimen) locally on identical hardware to establish honest baseline numbers on owned devices. These become the baseline rows of every future results table.
- A6. Fold the impairment inventory (Section 3) into the EXP-001 protocol as explicit logged conditions: display model and refresh, camera model, requested vs actual fps (read back), exposure/ISO/AWB lock state, distance, angle, illumination, raw CFA capture on/off.

---

## 8. Source register

Primary sources located this pass (URLs verbatim):

- txqr: https://github.com/divan/txqr and https://divan.dev/posts/fountaincodes/
- qrfontain: https://github.com/dridk/qrfontain
- Decimen Optical Transfer: https://github.com/bashalarmistalt/decimen-optical-transfer/ , https://decimen-optical-transfer.online/ , commentary: https://explainx.ai/blog/decimen-optical-transfer-airgapped-qr-fountain-codes-july-2026
- libcimbar: https://github.com/sz3/libcimbar (PERFORMANCE.md, DETAILS.md), proof of concept: https://github.com/sz3/cimbar
- BC-UR / Animated QR: https://developer.blockchaincommons.com/animated-qrs/ , https://eips.ethereum.org/EIPS/eip-4527 , https://coldcard.com/learn/advanced-concepts/air-gap-signing-methods
- PixNet: https://groups.csail.mit.edu/netmit/wordpress/wp-content/themes/netmit/papers/full_paper5_pixnet.pdf and ACM DL 10.1145/1859995.1860012
- COBRA: ACM DL 10.1145/2307636.2307645
- Streaming QR survey: V. Sewpersadh, N. Pillay, H. Xu, IEEE Access vol. 12, 2024, DOI 10.1109/ACCESS.2024.3461970. Full text read from user-supplied PDF, 2026-08-04. Key primaries extracted for A2: [11] Han et al., RescQR, IEEE Trans. Mobile Comput. 23(5), 2024; [57] W. Liu et al., IOP Conf. Ser. Mater. Sci. Eng. 790, 2020; [27] Fath, Schubert, Haas, Photon. Res. 2(5), 2014; [22] Langlotz and Bimber, ISVC 2007; [23] Hao, Zhou, Xing, COBRA, MobiSys 2012; [51] Perli, Ahmed, Katabi, PixNet, MobiCom 2010; [44] Galiyawala and Pandya, INDICON 2014; [45] Andre and Ferreira, Electron. Lett. 50(24), 2014; [41] Blasinski, Bulan, Sharma, IEEE Trans. Image Process. 22(4), 2013; [46] Y. Huang, P. Cao, J. Li, Electron. Lett. 58(8), 2022; [47] Y. Huang, P. Cao, G. Lyu, Chin. J. Electron. 32(3), 2023
- ChromaCode: MobiCom 2018, https://walleve.github.io/ChromaCode/ and ACM DL 10.1145/3241539.3241543
- DeepLight: https://arxiv.org/abs/2105.05092 and ACM DL 10.1145/3412382.3458269
- StegaStamp: https://arxiv.org/abs/1904.05343 (CVPR 2020)
- LFM (camera-display transfer function): summarized in https://arxiv.org/pdf/2103.01607 (deep data hiding survey)
- Deep D2C-Net: Optics Express 29(8), 2021
- Revelio: ICASSP 2025, DOI 10.1109/ICASSP49660.2025.10888394
- Event-camera OCC: IEEE RA-L 10(2), 2025, DOI 10.1109/LRA.2024.3517292
- Ring-structure concatenated coding: ICAIIC 2025, DOI 10.1109/ICAIIC64266.2025.10920832
- Passive SCC related-work chain (InFrame, InFrame++, TextureCode context): https://arxiv.org/abs/2403.16185

Retrievals: IEEE Xplore blocked automated fetch (HTTP 418); resolved by user-supplied PDF upload, 2026-08-04. A1 closed.
