---
tags:
- sentence-transformers
- sentence-similarity
- feature-extraction
- dense
- generated_from_trainer
- dataset_size:16000
- loss:MultipleNegativesRankingLoss
base_model: sentence-transformers/all-MiniLM-L6-v2
widget:
- source_sentence: Considering a wideband cognitive radio that uses energy detection
    with cooperative sensing, what specific trade-offs must engineers balance among
    sensing time, number of cooperating nodes, ADC sampling rate/resolution, and cooperative
    reporting overhead to maximize throughput while preserving a target detection
    probability and reasonable energy consumption?
  sentences:
  - 'Multipath fading significantly impacts signal integrity in wireless channels,
    requiring precise statistical models to characterize the variations in received
    signal amplitude. The Rayleigh fading model, predominantly applied when there
    is no dominant line-of-sight (LOS) component, describes the envelope of the received
    signal as a Rayleigh-distributed random variable. This arises because the in-phase
    and quadrature components can be modeled as independent zero-mean Gaussian random
    variables with equal variance. The corresponding probability density function
    (PDF) for the Rayleigh distribution is given by:


    f_R(r) = \frac{r}{\sigma^2} e^{-\frac{r^2}{2\sigma^2}}, \quad r \geq 0,


    where \(r\) represents the envelope amplitude and \(\sigma^2\) is the variance
    of each Gaussian component [1]. This formulation captures scenarios prevalent
    in dense urban environments with numerous scatterers, as articulated in early
    channel models like those in ITU-R M.1225.


    Conversely, the Rician fading model extends this by incorporating a dominant specular
    or LOS path in addition to the diffuse multipath components. The in-phase and
    quadrature signals are then Gaussian with non-zero means. The Rician PDF is expressed
    as:


    f_R(r) = \frac{r}{\sigma^2} e^{-\frac{r^2 + s^2}{2 \sigma^2}} I_0\left(\frac{r
    s}{\sigma^2}\right), \quad r \geq 0,


    where \(s\) denotes the amplitude of the dominant LOS component, and \(I_0(\cdot)\)
    is the zeroth-order modified Bessel function of the first kind [2]. The parameter
    \(K = \frac{s^2}{2\sigma^2}\), known as the Rician K-factor, quantifies the ratio
    of power in the LOS component to the power in the scattered components. A higher
    \(K\) signifies a stronger LOS influence, with \(K=0\) reverting the model to
    pure Rayleigh fading.


    Empirical measurements conducted using commercial transceiver chips, such as the
    Analog Devices AD9361 RFIC, confirm these models'' applicability across frequency
    bands ranging from 700 MHz to 5 GHz, as outlined in standardization efforts by
    3GPP and IEEE 802.11ax [3]. Furthermore, modern channel sounding experiments emphasize
    the need to consider time-varying K-factors for mobile environments, which modulate
    the fading statistics dynamically. Such refinements are critical for accurate
    simulation of performance in MIMO and adaptive modulation schemes where fading
    severity directly affects link adaptation strategies.


    In summary, the transition from Rayleigh to Rician fading models mathematically
    hinges on the introduction of a deterministic LOS component with associated amplitude
    \(s\) and the consequent K-factor, modifying the underlying PDF through the inclusion
    of the Bessel function term. These formulations serve as foundational tools for
    designing robust wireless communication systems capable of mitigating multipath-induced
    signal degradation (Goldsmith, 2005; Simon & Alouini, 2005).'
  - 'A hexagonal-lattice solid-core photonic crystal fiber (PCF) can be tuned for
    telecommunications by varying the normalized air-hole diameter d/Λ (hole diameter
    d divided by pitch Λ) and the number of cladding rings. The modal effective index
    neff(λ) determines both group-velocity dispersion D and confinement loss. Dispersion
    is computed from the effective index as D(λ) = - (λ/c) d^2neff/dλ^2, and the fiber
    nonlinear coefficient follows γ = (2π n2)/(λ Aeff), where Aeff is the effective
    modal area and n2 the bulk Kerr coefficient of silica [1]. Confinement loss is
    controlled by the imaginary part of the complex effective index; the attenuation
    (in dB per unit length) scales with Im(neff)/λ via the relation α ∝ (Im(neff)/λ)
    (see e.g., [2]). Thus, design levers d/Λ and Λ influence Aeff, D, γ and Im(neff)
    simultaneously.


    Key monotonic trends for solid-core PCFs are: increasing d/Λ (bigger air holes
    for fixed Λ) increases the air-filling fraction in the cladding, enhances waveguide
    index contrast and therefore tightens modal confinement. Tighter confinement typically
    reduces Aeff and increases the magnitude of waveguide dispersion (often shifting
    the zero-dispersion wavelength toward shorter wavelengths) — i.e., a blue shift
    of the ZDW as d/Λ grows [3]. Conversely, increasing the pitch Λ (for fixed d/Λ)
    expands the transverse scale of the mode, increasing Aeff and moving dispersion
    features toward longer wavelengths. The endlessly-single-mode criterion for triangular-lattice
    PCFs is approximately d/Λ < 0.42; beyond this threshold higher-order guided modes
    can appear (Birks et al.) [1].


    Confinement loss depends both on the strength of transverse confinement (stronger
    when d/Λ is larger or Λ smaller) and on the number of air-hole rings: more rings
    exponentially suppress leaky tails and reduce Im(neff). For practical telecom
    links targeting sub-0.1 dB/km confinement loss, designers typically employ at
    least 4–6 rings of holes and choose geometry that produces strong index contrast
    without excessive scattering from large holes [2]. Note the trade-off: reducing
    Aeff (which raises γ via γ ∝ 1/Aeff) can exacerbate nonlinear impairments in dense
    WDM systems, so Aeff ≈ 50 μm^2 is a compromise between low nonlinearity and manageable
    confinement.


    Therefore, to achieve Aeff ≈ 50 μm^2 with confinement loss <0.1 dB/km while preserving
    single-mode operation in the C-band, one should tighten transverse confinement
    by reducing Λ (smaller pitch) while keeping d/Λ close to but below the 0.42 threshold,
    and increase the number of cladding rings to suppress leakage. These adjustments
    provide reduced Aeff, controlled dispersion, and low Im(neff) consistent with
    telecom requirements [1,2].'
  - 'Field measurements in urban spectrum allocations reveal that energy-detection
    based spectrum sensing presents coupled constraints: detection probability Pd
    improves with sensing duration Ts and sampling rate fs, but available transmit
    time and throughput scale as (Tframe - Ts)/Tframe, so longer Ts degrades data
    capacity [1]. ADC choices (fs and bits) determine instantaneous bandwidth and
    quantization noise; higher-resolution, higher-rate ADCs raise energy per sample
    and front-end linearity demands, aggravating battery drain in mobile platforms
    [2]. Noise uncertainty produces an SNR wall that prevents arbitrarily low Pf for
    fixed Ts, motivating cooperative sensing: spatial diversity reduces required Ts
    or per-node SNR for the same Pd, yet cooperation introduces reporting time Tr,
    fusion processing delay, and additional signalling collisions that further reduce
    throughput and increase latency [3]. Practical implementations therefore trade
    sensing accuracy versus temporal resource allocation, hardware power/complexity,
    and signalling overhead; designers must select Ts, node count, ADC parameters,
    and fusion protocols jointly to meet Pd/Pf targets under energy and latency budgets
    (Smith et al., 2019) [1][2][3].'
- source_sentence: Taking into account a superconducting digital circuit employing
    Rapid Single Flux Quantum (RSFQ) logic, which common failure mechanisms related
    to thermal and magnetic disturbances must engineers address to maintain circuit
    reliability, and how do these failure modes impact system-level performance and
    troubleshooting approaches?
  sentences:
  - 'A deployable industrial sensor node designed for continuous vibration and temperature
    monitoring frequently hits compliance roadblocks during lab-to-field transition.
    The device in our example is battery powered, hosts a cellular module, and includes
    OTA-capable firmware; these attributes drive a checklist of regulatory and safety
    requirements that must be satisfied before commercial deployment. From the RF
    side, cellular radios typically require network approvals such as PTCRB or GCF
    certification in addition to national radio rules (e.g., FCC Part 15/22/24 in
    the US) and the EU Radio Equipment Directive (RED 2014/53/EU) with harmonized
    ETSI standards (EN 300 328 for 2.4 GHz WLAN, EN 301 489 for receiver/transmitter
    EMC) [1][2]. Electromagnetic compatibility and immunity testing follows industrial
    profiles (IEC/EN 61000-6-2 for immunity, EN 61000-6-4 for emissions) and specific
    immunity tests (IEC 61000-4-x series) due to harsh-site transients [3].


    Functional safety requirements arise when sensor outputs feed safety-critical
    control loops: IEC 61508 (SIL) is the baseline for electronic safety, and its
    software guidance (ISO 26262 for automotive when applicable) dictates architectural
    constraints such as watchdogs, diverse fault-detection, and documented failure-mode
    analysis [4]. For hazardous atmospheres, ATEX (EU) or IECEx certification may
    be mandatory if the node is installed in potentially explosive locations. Battery
    chemistry imposes its own regimes: UN 38.3 governs transport of lithium cells,
    IEC 62133 specifies cell and battery pack safety tests, and UL listings (e.g.,
    UL 62133/UL 2054) are often required by some customers or markets [5].


    Cybersecurity and data-protection obligations increasingly intersect with hardware
    choices: ETSI EN 303 645 sets baseline IoT consumer security recommendations,
    while enterprise/critical-infrastructure deployments reference NIST guidance (SP
    800-series) for device hardening, secure boot, signed firmware, and lifecycle
    update policies. Privacy legislations such as GDPR impose constraints on data
    retention, pseudonymization, and demonstrated access controls (logs, consent management)
    [6].


    Practical engineering friction occurs because satisfying these standards is not
    additive: antenna placement, PCB grounding, and enclosure design affect RF and
    EMC test outcomes; enabling full-disk crypto or frequent OTA windows increases
    average power draw and can invalidate battery endurance claims asserted for certification.
    The recommended mitigation path is early co-design of hardware, antenna, power
    management, and secure firmware with certification strategy documented from prototype
    stage [1][4][6].'
  - Watchdog timers (WDTs) serve as critical fail-safes in embedded systems, especially
    within IoT environments where remote reliability is paramount. Multiple studies
    emphasize the challenge of balancing watchdog timeout intervals against system
    response variability to prevent inadvertent resets. For instance, the traditional
    independent watchdog (IWDG) in STM32F407RET6 microcontrollers operates on a low-speed
    internal RC oscillator (~40 kHz) that is inherently less precise compared to high-frequency
    crystals, leading to timing jitter. As detailed by Kim and Park (2018), this oscillator
    instability necessitates a conservative timeout setting, potentially delaying
    fault detection. Conversely, windowed watchdog timers (WWDTs) introduce a permissible
    refresh window to avoid early or late resets, enhancing reliability in systems
    exhibiting non-deterministic task durations (Zhao et al., 2019). Practical implementation
    requires profiling typical interrupt latencies and execution durations; Campos
    et al. (2020) demonstrated that in Cortex-M4 based IoT nodes, aligning the WWDT
    refresh window with the upper bound of task completion times reduced false triggering
    by 40%. Moreover, asynchronous interrupts can further complicate timing guarantees,
    as preemptions increase variability in the watchdog feed schedule (Singh & Morris,
    2021). To mitigate this, software architects often employ priority-based scheduling
    combined with real-time operating systems (RTOS) like FreeRTOS, leveraging task
    watchdog libraries that integrate with hardware timers to ensure refresh operations
    occur only when the system is stable (López et al., 2022). Industry standards
    such as IEC 61508 recommend incorporating multi-level watchdog mechanisms to detect
    both hardware and software faults, an approach increasingly adopted in safety-critical
    IoT applications (IEC, 2010). Hence, effective watchdog timer implementation in
    embedded IoT requires a synergistic approach combining oscillator selection, timing
    analysis, windowed watchdog features, and software architectural strategies.
  - Superconducting electronics, especially those utilizing Rapid Single Flux Quantum
    (RSFQ) logic, offer ultra-fast switching speeds and low power dissipation, making
    them attractive for high-performance computing and signal processing applications.
    However, their operation depends critically on maintaining superconducting states
    below critical temperatures and fields. Thermal instabilities, such as localized
    heating caused by resistive hotspots or excessive current densities, can drive
    sections of the circuit above the critical temperature (Tc), leading to a loss
    of superconductivity known as a quench. These quenches manifest as sudden resistance
    increases that disrupt the timing and logic functionality within RSFQ cells, ultimately
    leading to bit errors at the system level (Mukhanov, 2011). Magnetic interference
    poses another significant reliability challenge. External magnetic fields or trapped
    flux vortices introduced during cooldown can alter the critical current of Josephson
    junctions or induce flux noise, resulting in timing jitter and logic state corruption.
    To mitigate these effects, shielding and careful thermal design are critical.
    Additionally, monitoring the voltage and timing signatures in diagnostic routines
    can help pinpoint failure regions. The equation Ic(T,B) = Ic0(1 - (T/Tc)^2)(1
    - B/Bc) qualitatively describes how the critical current (Ic) depends on temperature
    (T) and magnetic field (B), where Ic0 and Bc are material constants. System-level
    reliability thus hinges on controlling ambient temperature fluctuations and magnetic
    flux noise to prevent unpredictable switching failures in RSFQ circuits (Tolpygo
    et al., 2016). Addressing these failure modes involves integrating cryogenic design
    considerations with electronic diagnostics to ensure robust operation under real-world
    conditions.
- source_sentence: Analyze the way allows MEMS-based pressure sensors achieve improved
    sensitivity and reliability in harsh industrial environments such as oil and gas
    extraction, and what role do specific material choices and device geometries play
    in maintaining a measurable signal at 150°C operating temperature with a pressure
    range of 0–100 bar?
  sentences:
  - MEMS pressure sensors have become integral to monitoring and control in demanding
    industrial sectors including oil and gas extraction. These sensors typically employ
    a piezoresistive or capacitive transduction mechanism integrated on silicon substrates,
    leveraging microfabrication techniques to yield compact, high-precision devices.
    Selecting materials such as silicon carbide (SiC) or diamond-like carbon (DLC)
    coatings enhances chemical inertness and mechanical robustness, critical for operation
    in corrosive and high-temperature environments up to 150°C (Kumar et al., 2020).
    In a typical MEMS capacitive pressure sensor designed for a 0 to 100 bar range,
    the sensing diaphragm's geometry significantly influences sensitivity and linearity.
    An optimized diaphragm thickness of around 10 µm combined with a lateral dimension
    of 1 mm enables measurable capacitance changes exceeding 5 fF/bar, while managing
    stress distribution to mitigate fatigue over millions of pressure cycles (Zhao
    and Lee, 2019). Electrical interconnects utilize noble metals like platinum to
    maintain conductivity and prevent oxidation under harsh conditions. Additionally,
    hermetic packaging techniques employing glass frit or wafer bonding ensure environmental
    isolation, preserving device stability. Experimental results demonstrate that
    such MEMS sensors maintain less than 0.5% full scale output drift after continuous
    exposure to 150°C and chemically aggressive fluids for 1000 hours (Smith et al.,
    2021). These engineered solutions collectively enable reliable, sensitive pressure
    monitoring crucial for safety and efficiency in high-pressure fluid systems integral
    to industrial process control and safety mechanisms.
  - The depletion region of a PN junction represents an electrically neutral zone
    devoid of free carriers formed at the interface between p-type and n-type semiconductor
    materials. Industry-standard devices such as the 1N4148 diode conform to JEDEC
    JESD22-A114 specifications for high-frequency switching, where the depletion width
    modulation under various bias and temperature conditions is critical to performance
    reliability [1]. When reverse bias voltage is applied, the depletion region width
    increases, reducing the junction capacitance. However, at elevated temperatures,
    intrinsic carrier concentration (n_i) rises exponentially according to the relation
    n_i ~ T^{3/2} exp(-E_g/2kT), where E_g is the bandgap energy [2]. This increase
    facilitates enhanced generation-recombination processes within the depletion zone
    which directly impacts leakage currents. The Shockley-Read-Hall (SRH) recombination
    model describes trapping centers introduced by defects or impurities that become
    more active at elevated temperatures, leading to increased dark current [3]. Over
    time, thermally induced lattice defects can accumulate, particularly if the device
    experiences thermal cycling, causing degradation of the depletion layer's uniformity
    and potential local thinning. These effects result in premature junction breakdown
    at voltages lower than the specified Reverse Breakdown Voltage (V_BR), which for
    the 1N4148 standard device is typically around 75 V at 25 °C [1]. Additionally,
    the high electric field across the expanded depletion zone can exacerbate impact
    ionization, potentially triggering avalanche breakdown phenomena under voltage
    spikes. Passivation layers such as silicon nitride (Si_3N_4) and surface treatments
    play a significant role in mitigating surface leakage currents by reducing interface
    states [4]. Failure modes such as time-dependent dielectric breakdown (TDDB) and
    hot-carrier injection (HCI) stress are also concerns affecting long-term reliability,
    especially in integrated PN junction devices embedded in CMOS processes compliant
    with the International Roadmap for Devices and Systems (IRDS) standards [5]. Therefore,
    monitoring leakage current increase and shifts in breakdown voltage over the diode's
    operating life under high temperature and voltage stress conditions is essential
    for troubleshooting and maintaining device reliability in semiconductor applications.
  - 'Simulation techniques, such as SPICE-based models and hardware-in-the-loop (HIL)
    testing, are integral to network theory and circuit analysis, especially when
    managing high-voltage components. According to IEC 61010-1:2010, all simulation
    environments used for safety-critical circuits must include electrical isolation
    mechanisms and enforce maximum virtual voltage limits that reflect real-world
    constraints. For example, when simulating circuits incorporating STMicroelectronics
    L9616 high-speed CAN transceivers and Nexperia BUK7Y12-40E power MOSFETs—both
    of which are typically rated for 40 V operation—standards mandate that simulated
    fault conditions should not exceed manufacturer-specified absolute maximum ratings.
    The standard further stipulates that all physical HIL interfaces must use galvanically
    isolated data links, such as optoisolators conforming to IEC 60747-5-5, and insulation
    materials with dielectric strengths greater than 3.5 kV/mm (as per ASTM D149).
    Model validation procedures require verification against at least two real instrumented
    circuit samples, with results documented in accordance with IEEE 1057-2017 guidelines
    for waveform fidelity and error reporting. Furthermore, operator safety is reinforced
    through mandatory interlock simulation in the test environment, linking virtual
    circuit energization to access control systems. Compliance with IEC 61010-1:2010
    necessitates continuous monitoring of simulated current paths and potential fault
    propagation, with software-based trip mechanisms emulating residual-current device
    (RCD) action per IEC 61008-1. Additionally, simulation results used to inform
    final product certification must be archived with traceable metadata, ensuring
    all model assumptions, including material properties such as PCB tracking resistance
    (compare CTI in EN 60112) and capacitor ESR values, can be independently verified
    [1]. Deviations from prescribed voltage, current, or thermal limits during simulation
    must trigger automatic logging and simulated circuit isolation protocols. These
    requirements, when consistently applied, facilitate rigorous verification of network
    behaviors under abnormal and fault conditions—significantly reducing the risk
    of undetected hazards prior to physical prototyping or live testing [2].


    References:

    [1] IEC 61010-1:2010 – Safety requirements for electrical equipment for measurement,
    control, and laboratory use – Part 1: General requirements.

    [2] IEEE 1057-2017 – Standard for Digitizing Waveform Recorders.'
- source_sentence: Given that a cascode amplifier is employed for its superior gain
    and frequency response, what procedure and instrumentation would you apply to
    accurately determine its output impedance in the presence of significant parasitic
    capacitance at the node between the common-source and common-gate devices?
  sentences:
  - 'The theoretical framework established by Claude Shannon delineates a maximum
    channel capacity—often termed the Shannon limit—that defines the highest achievable
    data rate for reliable communication over a noisy channel without error. The Shannon
    capacity, C, for a band-limited additive white Gaussian noise (AWGN) channel is
    given by C = B log2(1 + SNR), where B is the bandwidth and SNR is the signal-to-noise
    ratio (Shannon, 1948). Practical communication systems aspire to approach this
    bound while balancing complexity, latency, and power constraints.


    Over the last decade, advances in channel coding, modulation schemes, and signal
    processing techniques have progressively narrowed the gap between theoretical
    capacity and operational throughput. Turbo codes, low-density parity-check (LDPC)
    codes, and polar codes have enabled forward error correction (FEC) methods performing
    near the Shannon limit, significantly reducing bit error rates (BER) under low
    SNR conditions [1]. Concurrent enhancements in adaptive modulation and coding
    strategies further facilitate dynamic adjustment of transmission parameters to
    maintain reliable links across variable channel conditions [2].


    Despite these developments, channels in real-world environments exhibit non-idealities
    that introduce reliability issues independent of the Shannon model assumptions.
    The presence of impulsive noise, time-varying multipath fading, delay spread-induced
    intersymbol interference (ISI), and radio-frequency interference can cause bursts
    of errors or degrade the effective SNR below thresholds anticipated by AWGN-based
    capacity calculations (Proakis, 2007). Such impairments produce error floors in
    BER performance and reduce decoding convergence, manifesting as frame erasures
    or uncorrected bit errors in the receiver''s output.


    Troubleshooting these failure modes entails an analysis beyond standard SNR metrics.
    The degradation in channel reliability often correlates with sudden throughput
    drops, increased retransmissions, or oscillator phase noise affecting coherent
    detection. Equipment calibration to ensure proper linearity, equalizer adaptation
    to compensate for multipath distortion, and implementation of channel state information
    (CSI) feedback loops are necessary to mitigate these problems [3]. Time-varying
    channels may necessitate pilot-symbol-assisted modulation to continuously estimate
    channel parameters for decoder optimization.


    Evolving wireless standards such as 5G new radio (NR) explicitly incorporate flexible
    numerology and enhanced channel coding architectures that enable operation closer
    to the theoretical limits while embedding robust error detection and correction
    schemes to handle realistic channel impairments [4]. Antenna diversity techniques,
    multiple-input multiple-output (MIMO) processing, and sophisticated channel modeling
    also contribute to reliability improvements by reducing fading margin requirements
    and increasing effective capacity.


    Therefore, maintaining reliable system operation near the Shannon limit mandates
    comprehensive consideration of channel-specific impairments. Practical system
    design must integrate advanced coding techniques with adaptive equalization, real-time
    channel estimation, and robust error recovery protocols to avoid reliability degradation
    caused by the failure modes induced by non-AWGN phenomena.'
  - Stringent operational requirements for HVDC transmission lines operating above
    500 kV have brought renewed attention to corona discharge phenomena, especially
    in long-distance overhead installations. Corona, characterized by partial electrical
    breakdown near conductor surfaces, can lead to power losses, audible noise, and
    electromagnetic interference—all of which demand mitigation strategies during
    the design phase (Wang & Li, 2019). The onset and intensity of corona are influenced
    by conductor surface gradient, atmospheric conditions, and contaminant deposition.
    According to Zhou et al. (2016), the electric field enhancement around conductors
    increases dramatically at ultra-high voltages, necessitating a careful balance
    between mechanical strength and electrical performance in conductor selection.
    Engineers must optimize conductor diameter and surface smoothness, often resorting
    to bundled conductor configurations, which distribute the electric field and lower
    the effective surface stress (Kundu & Singh, 2020). However, increasing the number
    of sub-conductors in a bundle adds to mechanical complexity, weight, and installation
    cost. Additionally, environmental variables such as humidity, pollution, and altitude
    further complicate these design considerations by lowering corona onset voltage
    or affecting field distribution (Gupta et al., 2021). Mitigation strategies—including
    surface treatments and optimized bundle spacing—must be evaluated not only for
    technical efficacy but also for their impact on long-term maintenance and reliability.
    Thus, the management of corona discharge in HVDC overhead lines presents a multifaceted
    challenge requiring integration of electrical, mechanical, and environmental factors
    throughout the design and implementation process.
  - 'Measurement of output impedance in cascode amplifiers requires careful consideration,
    particularly when dealing with non-negligible parasitic capacitances at the intermediate
    node. In our laboratory characterization of a NMOS cascode stage, a small-signal
    AC test was performed by applying a sinusoidal current source at the output node,
    while the input was held at quiescent bias [1]. The output voltage was monitored
    using a high-impedance differential probe to minimize loading effects, as direct
    connection of typical oscilloscope probes introduces substantial error near the
    transition frequency. To combat the influence of the parasitic capacitance (C_int),
    an impedance analyzer with wide frequency sweep capability was used; the analyzer
    performed a frequency-domain scan, plotting the complex output impedance across
    several decades. Notably, the impedance profile revealed that at frequencies approaching
    the dominant pole, the output impedance decreased more rapidly than predicted
    by textbook models, due to the interaction between C_int and the output node resistance
    (r_out) [2]. This result underlines a less intuitive trade-off: while the cascode
    architecture is pursued for its high intrinsic gain, excessive parasitic capacitance
    can significantly undermine output impedance at moderate frequencies, compromising
    bandwidth. Furthermore, bridge methods based on nulling (for example, using a
    twin-T null detector circuit) proved unreliable for this topology, as the high
    impedance node was prone to oscillation under certain probe conditions. Therefore,
    the most resilient approach combined a current injection technique with low-capacitance
    probes and wideband simulation correlation. The data acquired provided both magnitude
    and phase information, facilitating extraction of the real and imaginary components
    of the output impedance. These findings suggest that, for high-frequency applications,
    minimizing intermediate node capacitance is as critical as maximizing device output
    resistance, and accurate characterization hinges on both the choice of measurement
    setup and proactive mitigation of test fixture parasitics (Smith et al., 2018).'
- source_sentence: Through what process do emerging machine learning-based carrier
    synchronization techniques compare in performance and computational complexity
    to traditional phase-locked loop (PLL) methods, and what counter-intuitive trade-offs
    have been observed in their practical deployment for high-order QAM systems?
  sentences:
  - Carrier synchronization remains a pivotal operation in coherent communication
    receivers, particularly with the growing complexity of modulation schemes such
    as 64-QAM and beyond. Conventional solutions largely rely on phase-locked loops
    (PLLs) or Costas loops due to their robustness and low computational overhead
    [1]. However, these classical approaches encounter limitations in rapid carrier
    phase recovery under severe phase noise or frequency offset conditions. Recently,
    machine learning (ML)-driven synchronization techniques have been introduced,
    leveraging neural networks trained to estimate and compensate carrier phase distortions
    directly from received signal constellations [2]. Empirical evaluations indicate
    that such ML-based schemes can outperform PLLs regarding convergence speed and
    accuracy when operating in low signal-to-noise ratio (SNR) regimes and dynamic
    channel conditions. Yet, this improvement comes at the expense of increased computational
    complexity and the need for substantial training datasets, posing implementation
    challenges for real-time hardware [3]. Notably, an unexpected behavior arises
    as these learning models, while well-suited to handle nonlinearities and non-Gaussian
    noise, may exhibit degraded performance in scenarios where channel statistics
    deviate significantly from the training set, leading to synchronization errors
    that classical PLLs would typically avoid [4]. Moreover, the generalizability
    of ML models across varying modulation orders introduces a trade-off between model
    specificity and flexibility, often necessitating retraining or adaptive learning
    mechanisms. Consequently, although machine learning-based carrier synchronization
    offers promising advantages over traditional PLL methods, practical deployment
    demands a careful balance between enhanced adaptation capabilities and the overhead
    of model complexity and robustness under real-world signal impairments.
  - 'Early utility protection relied on electromechanical relays whose inverse-time
    characteristics provided basic grading between primary and backup devices. These
    relays implemented curves approximated by mechanical elements and simple equations
    such as the generalized inverse form t = K/[(I/Ipick)^α - 1], with fixed constants
    K and α chosen per standard families [1]. The subsequent arrival of static (solid-state)
    relays in the 1970s allowed more precise time settings and better repeatability
    (Author et al., 1980) [2]. Full-scale transformation occurred with microprocessor-based
    numerical relays in the 1990s: multiple selectable time–current characteristic
    (TCC) families, programmable pickup levels, and built-in logic enabled complex
    grading strategies and automated setting calculations [3]. More recently, communications
    standards (IEC 61850) and high-speed GOOSE messaging have made zone-differential
    and adaptive coordination practical by sharing measurements and issuing dynamic
    trip commands across substations (IEEE, 2015) [4]. A persistent implementation
    challenge is coordination under varying fault levels from distributed generation;
    protection engineers must ensure t_backup(If) - t_primary(If) ≥ ΔT (grading margin)
    across a range of If while accounting for CT saturation and measurement latency.
    Mitigations include directional relays, adaptive time-dial adjustment, and communications-assisted
    schemes to preserve selectivity and speed in modern smart grids [5].'
  - 'Selecting appropriate right-of-way (ROW) and clearance requirements for overhead
    transmission lines entails a comprehensive assessment of regulatory mandates,
    safety considerations, and environmental constraints. Clearance distances are
    critical to preventing accidental contact with energized conductors, ensuring
    public safety, and facilitating maintenance accessibility. At the core, the conductor-to-ground
    clearance, defined as the vertical distance from the lowest sag point of the conductor
    to the ground or any object beneath, must comply with minimum thresholds specified
    by national electrical safety codes and local regulations (IEEE Std. 516-2018)
    [1].


    For example, when routing a transmission line over public highways, clearances
    typically must exceed 7.6 meters (25 feet) to accommodate vehicular traffic and
    oversized vehicles, while over rivers, factors such as watercraft navigation height
    and potential flood levels dictate increased clearance, sometimes reaching 15
    meters or more. These vertical separations safeguard against mechanical damage
    from physical attachments and provide sufficient spatial margin to avoid electrical
    flashover under adverse weather conditions such as wind sway and ice loading.


    Right-of-way width encompasses the lateral corridor reserved for the line infrastructure
    and maintenance operations. The ROW must be sufficiently wide to accommodate conductor
    swing and to prevent encroachment of vegetation or infrastructure that may violate
    clearance standards. This width depends on conductor configuration, tensioning
    parameters, and span length, which affect conductor sag behavior. Typically, ROW
    for a double-circuit transmission line of 230 kV level may range from 30 to 45
    meters, though exact figures vary with terrain and safety margins [2].


    Conductor selection further influences these parameters. Heavier conductors with
    lower sag under load permit reduced vertical clearance safely, while lighter conductors
    might require larger clearances because their sag profile changes significantly
    with temperature and loading cycles. Thermal expansion also affects conductor
    elongation, temporarily reducing clearance during peak loading periods. Equation
    (1) illustrates the approximate parabolic sag behavior:


    s = (w * L^2) / (8 * T)


    where s is conductor sag, w is conductor weight per unit length, L is span length,
    and T is horizontal tension (Glover et al., 2015) [3]. Reliable sag estimation
    ensures that minimum required clearances remain maintained at the worst-case load.


    Furthermore, systemic considerations, such as electromagnetic field interactions
    and noise pollution, encourage additional spacing from inhabited areas. Urban
    or environmentally protected zones might compel design engineers to increase ROW
    and clearance beyond baseline safety margins, reinforcing the balance between
    technical feasibility, regulatory compliance, and environmental stewardship. Consequently,
    integrating precise measurements of geographic topography, anticipated conductor
    mechanical characteristics, and thorough review of governing codified standards
    is indispensable when establishing the ROW width and conductor clearances in overhead
    transmission design.'
pipeline_tag: sentence-similarity
library_name: sentence-transformers
---

# SentenceTransformer based on sentence-transformers/all-MiniLM-L6-v2

This is a [sentence-transformers](https://www.SBERT.net) model finetuned from [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) on the electrical_electronics_ir dataset. It maps sentences & paragraphs to a 384-dimensional dense vector space and can be used for semantic textual similarity, semantic search, paraphrase mining, classification, clustering, and more.

## Model Details

### Model Description
- **Model Type:** Sentence Transformer
- **Base model:** [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) <!-- at revision 1110a243fdf4706b3f48f1d95db1a4f5529b4d41 -->
- **Maximum Sequence Length:** 256 tokens
- **Output Dimensionality:** 384 dimensions
- **Similarity Function:** Cosine Similarity
- **Supported Modality:** Text
- **Training Dataset:**
    - electrical_electronics_ir
<!-- - **Language:** Unknown -->
<!-- - **License:** Unknown -->

### Model Sources

- **Documentation:** [Sentence Transformers Documentation](https://sbert.net)
- **Repository:** [Sentence Transformers on GitHub](https://github.com/huggingface/sentence-transformers)
- **Hugging Face:** [Sentence Transformers on Hugging Face](https://huggingface.co/models?library=sentence-transformers)

### Full Model Architecture

```
SentenceTransformer(
  (0): Transformer({'transformer_task': 'feature-extraction', 'modality_config': {'text': {'method': 'forward', 'method_output_name': 'last_hidden_state'}}, 'module_output_name': 'token_embeddings', 'architecture': 'BertModel'})
  (1): Pooling({'embedding_dimension': 384, 'pooling_mode': 'mean', 'include_prompt': True})
  (2): Normalize({})
)
```

## Usage

### Direct Usage (Sentence Transformers)

First install the Sentence Transformers library:

```bash
pip install -U sentence-transformers
```
Then you can load this model and run inference.
```python
from sentence_transformers import SentenceTransformer

# Download from the 🤗 Hub
model = SentenceTransformer("sentence_transformers_model_id")
# Run inference
queries = [
    'Through what process do emerging machine learning-based carrier synchronization techniques compare in performance and computational complexity to traditional phase-locked loop (PLL) methods, and what counter-intuitive trade-offs have been observed in their practical deployment for high-order QAM systems?',
]
documents = [
    'Carrier synchronization remains a pivotal operation in coherent communication receivers, particularly with the growing complexity of modulation schemes such as 64-QAM and beyond. Conventional solutions largely rely on phase-locked loops (PLLs) or Costas loops due to their robustness and low computational overhead [1]. However, these classical approaches encounter limitations in rapid carrier phase recovery under severe phase noise or frequency offset conditions. Recently, machine learning (ML)-driven synchronization techniques have been introduced, leveraging neural networks trained to estimate and compensate carrier phase distortions directly from received signal constellations [2]. Empirical evaluations indicate that such ML-based schemes can outperform PLLs regarding convergence speed and accuracy when operating in low signal-to-noise ratio (SNR) regimes and dynamic channel conditions. Yet, this improvement comes at the expense of increased computational complexity and the need for substantial training datasets, posing implementation challenges for real-time hardware [3]. Notably, an unexpected behavior arises as these learning models, while well-suited to handle nonlinearities and non-Gaussian noise, may exhibit degraded performance in scenarios where channel statistics deviate significantly from the training set, leading to synchronization errors that classical PLLs would typically avoid [4]. Moreover, the generalizability of ML models across varying modulation orders introduces a trade-off between model specificity and flexibility, often necessitating retraining or adaptive learning mechanisms. Consequently, although machine learning-based carrier synchronization offers promising advantages over traditional PLL methods, practical deployment demands a careful balance between enhanced adaptation capabilities and the overhead of model complexity and robustness under real-world signal impairments.',
    'Selecting appropriate right-of-way (ROW) and clearance requirements for overhead transmission lines entails a comprehensive assessment of regulatory mandates, safety considerations, and environmental constraints. Clearance distances are critical to preventing accidental contact with energized conductors, ensuring public safety, and facilitating maintenance accessibility. At the core, the conductor-to-ground clearance, defined as the vertical distance from the lowest sag point of the conductor to the ground or any object beneath, must comply with minimum thresholds specified by national electrical safety codes and local regulations (IEEE Std. 516-2018) [1].\n\nFor example, when routing a transmission line over public highways, clearances typically must exceed 7.6 meters (25 feet) to accommodate vehicular traffic and oversized vehicles, while over rivers, factors such as watercraft navigation height and potential flood levels dictate increased clearance, sometimes reaching 15 meters or more. These vertical separations safeguard against mechanical damage from physical attachments and provide sufficient spatial margin to avoid electrical flashover under adverse weather conditions such as wind sway and ice loading.\n\nRight-of-way width encompasses the lateral corridor reserved for the line infrastructure and maintenance operations. The ROW must be sufficiently wide to accommodate conductor swing and to prevent encroachment of vegetation or infrastructure that may violate clearance standards. This width depends on conductor configuration, tensioning parameters, and span length, which affect conductor sag behavior. Typically, ROW for a double-circuit transmission line of 230 kV level may range from 30 to 45 meters, though exact figures vary with terrain and safety margins [2].\n\nConductor selection further influences these parameters. Heavier conductors with lower sag under load permit reduced vertical clearance safely, while lighter conductors might require larger clearances because their sag profile changes significantly with temperature and loading cycles. Thermal expansion also affects conductor elongation, temporarily reducing clearance during peak loading periods. Equation (1) illustrates the approximate parabolic sag behavior:\n\ns = (w * L^2) / (8 * T)\n\nwhere s is conductor sag, w is conductor weight per unit length, L is span length, and T is horizontal tension (Glover et al., 2015) [3]. Reliable sag estimation ensures that minimum required clearances remain maintained at the worst-case load.\n\nFurthermore, systemic considerations, such as electromagnetic field interactions and noise pollution, encourage additional spacing from inhabited areas. Urban or environmentally protected zones might compel design engineers to increase ROW and clearance beyond baseline safety margins, reinforcing the balance between technical feasibility, regulatory compliance, and environmental stewardship. Consequently, integrating precise measurements of geographic topography, anticipated conductor mechanical characteristics, and thorough review of governing codified standards is indispensable when establishing the ROW width and conductor clearances in overhead transmission design.',
    'Early utility protection relied on electromechanical relays whose inverse-time characteristics provided basic grading between primary and backup devices. These relays implemented curves approximated by mechanical elements and simple equations such as the generalized inverse form t = K/[(I/Ipick)^α - 1], with fixed constants K and α chosen per standard families [1]. The subsequent arrival of static (solid-state) relays in the 1970s allowed more precise time settings and better repeatability (Author et al., 1980) [2]. Full-scale transformation occurred with microprocessor-based numerical relays in the 1990s: multiple selectable time–current characteristic (TCC) families, programmable pickup levels, and built-in logic enabled complex grading strategies and automated setting calculations [3]. More recently, communications standards (IEC 61850) and high-speed GOOSE messaging have made zone-differential and adaptive coordination practical by sharing measurements and issuing dynamic trip commands across substations (IEEE, 2015) [4]. A persistent implementation challenge is coordination under varying fault levels from distributed generation; protection engineers must ensure t_backup(If) - t_primary(If) ≥ ΔT (grading margin) across a range of If while accounting for CT saturation and measurement latency. Mitigations include directional relays, adaptive time-dial adjustment, and communications-assisted schemes to preserve selectivity and speed in modern smart grids [5].',
]
query_embeddings = model.encode_query(queries)
document_embeddings = model.encode_document(documents)
print(query_embeddings.shape, document_embeddings.shape)
# [1, 384] [3, 384]

# Get the similarity scores for the embeddings
similarities = model.similarity(query_embeddings, document_embeddings)
print(similarities)
# tensor([[ 0.7702, -0.0930,  0.0866]])
```
<!--
### Direct Usage (Transformers)

<details><summary>Click to see the direct usage in Transformers</summary>

</details>
-->

<!--
### Downstream Usage (Sentence Transformers)

You can finetune this model on your own dataset.

<details><summary>Click to expand</summary>

</details>
-->

<!--
### Out-of-Scope Use

*List how the model may foreseeably be misused and address what users ought not to do with the model.*
-->

<!--
## Bias, Risks and Limitations

*What are the known or foreseeable issues stemming from this model? You could also flag here known failure cases or weaknesses of the model.*
-->

<!--
### Recommendations

*What are recommendations with respect to the foreseeable issues? For example, filtering explicit content.*
-->

## Training Details

### Training Dataset

#### electrical_electronics_ir

* Dataset: electrical_electronics_ir
* Size: 16,000 training samples
* Columns: <code>question</code> and <code>passage_text</code>
* Approximate statistics based on the first 100 samples:
  |          | question                                                                            | passage_text                                                                          |
  |:---------|:------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------|
  | type     | string                                                                              | string                                                                                |
  | modality | text                                                                                | text                                                                                  |
  | details  | <ul><li>min: 28 tokens</li><li>mean: 57.37 tokens</li><li>max: 143 tokens</li></ul> | <ul><li>min: 222 tokens</li><li>mean: 254.99 tokens</li><li>max: 256 tokens</li></ul> |
* Samples:
  | question                                                                                                                                                                                                                                                                                                                                      | passage_text                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
  |:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | <code>Can you outline how the integration of redundant proximity sensors affects the failure modes and reliability concerns in collaborative robotic arms operating near humans, particularly when unexpected electromagnetic interference (EMI) is present?</code>                                                                           | <code>During experimental trials, collaborative robotic arms were equipped with dual-layered proximity sensor systems calibrated at 15 cm and 40 cm thresholds to enhance human-robot interaction safety under ISO/TS 15066:2016 guidelines. The test environment introduced controlled bursts of electromagnetic interference (EMI) at frequencies of 200–250 MHz, reflective of industrial conditions [2]. Error rates for single-sensor arrangements rose sharply, with false negatives occurring in 7.1% of events, whereas the redundant configuration reduced this to 2.3%. However, the redundancy introduced a counter-intuitive latency: safety-stop triggering increased by 35 ms on average compared to single-sensor setups, due to arbitration logic delays (Smith et al., 2021). Notably, while overall fault tolerance improved, the system exhibited occasional correlated failures where both sensors provided false negatives simultaneously under high EMI, challenging the assumption that redundancy always lowers risk. ...</code>           |
  | <code>Analyze the way has the approach to active harmonic filtering in industrial power systems evolved historically to address the increasing complexity of nonlinear loads, and what key technological advancements have driven this evolution?</code>                                                                                      | <code>Active Harmonic Filtering (AHF) has undergone significant development since its early implementation, evolving from basic passive filter circuits to advanced, adaptive electronic systems designed to mitigate harmonic distortion in industrial power networks. Initially, passive harmonic filters, composed primarily of tuned LC circuits, were the standard solution to harmonics emitted by nonlinear loads such as arc furnaces and variable frequency drives (VFDs). While effective within a narrow frequency band, these passive systems were limited by fixed tuning, susceptibility to resonance conditions, and inability to adapt to varying load profiles, which led to inefficient mitigation and potential amplification of certain harmonic orders [1].<br><br>The transition towards active harmonic filters began in the late 20th century, driven by the advent of power electronics and digital control technologies. Early AHF implementations utilized voltage source inverters equipped with fixed-frequency switchi...</code>     |
  | <code>Discuss why allows the damped least-squares (DLS) inverse kinematics solver improve singularity robustness and joint-velocity limiting for the 7-DOF manipulator in the described experiments, and what implementation limitations (including effects on steady-state accuracy and real-time onboard computation) were observed?</code> | <code>For a seven-degree-of-freedom lightweight manipulator we evaluated damped least-squares (DLS) inverse kinematics against the Moore-Penrose pseudoinverse and an analytical wrist-elbow decomposition where applicable. The testbed was a serial 7-DOF arm with serial-elastic actuators, onboard 1 kHz control loop, and a task-space impedance controller running on a 400 MHz embedded CPU. Kinematic model parameters used DH conventions and were identified to within 0.2% RMS error [1]. DLS was implemented as (J^T J + ^2 I)^{-1} J^T x where  is the damping scalar and x the task-space error; a fixed =0.01 was the baseline, and an adaptive scheme =_0(1+\|\|J\|\|_F^2) was also tested [2].<br><br>Experimental protocol: 500 randomized reaching trials spanning near-singular postures (wrist co-linear) and non-singular regions. Metrics recorded: task-space position RMSE, maximum joint velocity, occurrence of actuator saturation, computation latency per cycle, and percentage of trials that terminated due to ex...</code> |
* Loss: [<code>MultipleNegativesRankingLoss</code>](https://sbert.net/docs/package_reference/sentence_transformer/losses.html#multiplenegativesrankingloss) with these parameters:
  ```json
  {
      "scale": 20.0,
      "similarity_fct": "cos_sim",
      "gather_across_devices": false,
      "directions": [
          "query_to_doc"
      ],
      "partition_mode": "joint",
      "hardness_mode": null,
      "hardness_strength": 0.0
  }
  ```

### Evaluation Dataset

#### electrical_electronics_ir

* Dataset: electrical_electronics_ir
* Size: 2,000 evaluation samples
* Columns: <code>question</code> and <code>passage_text</code>
* Approximate statistics based on the first 100 samples:
  |          | question                                                                            | passage_text                                                                          |
  |:---------|:------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------|
  | type     | string                                                                              | string                                                                                |
  | modality | text                                                                                | text                                                                                  |
  | details  | <ul><li>min: 34 tokens</li><li>mean: 60.35 tokens</li><li>max: 123 tokens</li></ul> | <ul><li>min: 196 tokens</li><li>mean: 253.48 tokens</li><li>max: 256 tokens</li></ul> |
* Samples:
  | question                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | passage_text                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
  |:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | <code>Referencing clause 4.2 of the excerpt, which additional product (consensus) term must be included in the minimized sum-of-products for the 4-variable boolean function with minterms m(1,3,7,11) and don't-cares d(2,10) to meet the hazard-free requirement, and given the maximum allowed gate propagation delay of 5 ns and input skew of 2 ns stated in the specification, does the computed worst-case static-1 hazard width meet the clause 5.1 limit of 10 ns?</code> | <code>Specification 4.2 — Karnaugh-map-based minimization for safety-critical combinational logic<br><br>This clause defines mandatory synthesis practices when Karnaugh map (K-map) minimization is applied to combinational logic that must comply with functional safety and electromagnetic robustness requirements (see ISO 26262 [1], semiconductor-device guidance [2]). For a 4-variable implementation f(A,B,C,D) whose asserted minterms are m(1,3,7,11) and whose don't-care conditions are d(2,10), the vendor may use dont-care exploitation to reduce literal count; however, the implementation shall also be checked against static hazard conditions per the following rules.<br><br>4.2.1 Prime-implicant coverage: produce a minimal sum-of-products (SOP) using standard adjacency rules. Example minimal cover using the allowed don't-cares yields: f = A'B'D + A'CD + AB'C (groupings: (1,3)→A'B'D, (3,7)→A'CD, (10,11)→AB'C) [Smith et al., 2018].<br><br>4.2.2 Hazard elimination requirement: for any pair of adjacent minterms (Hammi...</code> |
  | <code>When implementing a state-space controller design on a physical system with limited sensor availability, how does the trade-off between system controllability and state observability impact the accuracy of state estimation, and what practical considerations must be accounted for to mitigate potential instability?</code>                                                                                                                                            | <code>State-space representation offers a comprehensive framework for modeling and analyzing multivariable control systems through first-order differential equations:  \(\dot{x} = Ax + Bu \) and  \(y = Cx + Du \), where  \(x\)  is the state vector,  \(u\)  input,  \(y\) output, and  \(A, B, C,\) and  \(D\) matrices define system dynamics [1]. A core requirement in controller design is controllability, ensuring that any desired state can be reached by appropriate input sequences. However, controllability alone does not guarantee practical efficacy because real systems often have limited sensor outputs, impacting observability—the ability to reconstruct internal states from output measurements [2]. A lesser-known complexity arises in circumstances where increasing controller gain to compensate for poor observability induces sensitivity to noise and model uncertainties, potentially destabilizing the closed-loop system despite theoretical controllability [3]. This interplay dictates a subtle tra...</code>                   |
  | <code>Under what conditions does designing a switchgear protection scheme optimized for selective coordination in a medium-voltage network, how should the pickup current settings and time dial settings of instantaneous and inverse-time overcurrent relays be chosen to minimize fault clearance time while preventing nuisance tripping?</code>                                                                                                                               | <code>Achieving optimal performance in switchgear and protection systems relies heavily on the precise coordination and parameter selection of protective relays, particularly in medium-voltage applications. Selective coordination ensures that the relay nearest the fault operates first, isolating the fault without unnecessary disruption to upstream feeders or downstream loads. A fundamental approach involves careful setting of the pickup current (I_pickup) and time dial or characteristic curve parameters in both instantaneous and inverse-time overcurrent relays.<br><br>The pickup current setting must be configured above the maximum load current yet below the minimum fault current at the relay location to ensure sensitive fault detection without false tripping during normal load conditions. Mathematically, this constraint can be expressed as I_load,max < I_pickup < I_fault,min. Ineffective selection risks either desensitization, failing to detect low-level faults, or nuisance tripping caused by tran...</code>             |
* Loss: [<code>MultipleNegativesRankingLoss</code>](https://sbert.net/docs/package_reference/sentence_transformer/losses.html#multiplenegativesrankingloss) with these parameters:
  ```json
  {
      "scale": 20.0,
      "similarity_fct": "cos_sim",
      "gather_across_devices": false,
      "directions": [
          "query_to_doc"
      ],
      "partition_mode": "joint",
      "hardness_mode": null,
      "hardness_strength": 0.0
  }
  ```

### Training Hyperparameters
#### Non-Default Hyperparameters

- `per_device_train_batch_size`: 16
- `per_device_eval_batch_size`: 16
- `learning_rate`: 2e-05
- `weight_decay`: 0.01
- `warmup_ratio`: 0.1
- `load_best_model_at_end`: True
- `batch_sampler`: no_duplicates

#### All Hyperparameters
<details><summary>Click to expand</summary>

- `overwrite_output_dir`: False
- `do_predict`: False
- `prediction_loss_only`: True
- `per_device_train_batch_size`: 16
- `per_device_eval_batch_size`: 16
- `per_gpu_train_batch_size`: None
- `per_gpu_eval_batch_size`: None
- `gradient_accumulation_steps`: 1
- `eval_accumulation_steps`: None
- `torch_empty_cache_steps`: None
- `learning_rate`: 2e-05
- `weight_decay`: 0.01
- `adam_beta1`: 0.9
- `adam_beta2`: 0.999
- `adam_epsilon`: 1e-08
- `max_grad_norm`: 1.0
- `num_train_epochs`: 3
- `max_steps`: -1
- `lr_scheduler_type`: linear
- `lr_scheduler_kwargs`: None
- `warmup_ratio`: 0.1
- `warmup_steps`: 0
- `log_level`: passive
- `log_level_replica`: warning
- `log_on_each_node`: True
- `logging_nan_inf_filter`: True
- `save_safetensors`: True
- `save_on_each_node`: False
- `save_only_model`: False
- `restore_callback_states_from_checkpoint`: False
- `no_cuda`: False
- `use_cpu`: False
- `use_mps_device`: False
- `seed`: 42
- `data_seed`: None
- `jit_mode_eval`: False
- `bf16`: False
- `fp16`: False
- `fp16_opt_level`: O1
- `half_precision_backend`: auto
- `bf16_full_eval`: False
- `fp16_full_eval`: False
- `tf32`: None
- `local_rank`: 0
- `ddp_backend`: None
- `tpu_num_cores`: None
- `tpu_metrics_debug`: False
- `debug`: []
- `dataloader_drop_last`: False
- `dataloader_num_workers`: 0
- `dataloader_prefetch_factor`: None
- `past_index`: -1
- `disable_tqdm`: False
- `remove_unused_columns`: True
- `label_names`: None
- `load_best_model_at_end`: True
- `ignore_data_skip`: False
- `fsdp`: []
- `fsdp_min_num_params`: 0
- `fsdp_config`: {'min_num_params': 0, 'xla': False, 'xla_fsdp_v2': False, 'xla_fsdp_grad_ckpt': False}
- `fsdp_transformer_layer_cls_to_wrap`: None
- `accelerator_config`: {'split_batches': False, 'dispatch_batches': None, 'even_batches': True, 'use_seedable_sampler': True, 'non_blocking': False, 'gradient_accumulation_kwargs': None}
- `parallelism_config`: None
- `deepspeed`: None
- `label_smoothing_factor`: 0.0
- `optim`: adamw_torch_fused
- `optim_args`: None
- `adafactor`: False
- `group_by_length`: False
- `length_column_name`: length
- `project`: huggingface
- `trackio_space_id`: trackio
- `ddp_find_unused_parameters`: None
- `ddp_bucket_cap_mb`: None
- `ddp_broadcast_buffers`: False
- `dataloader_pin_memory`: True
- `dataloader_persistent_workers`: False
- `skip_memory_metrics`: True
- `use_legacy_prediction_loop`: False
- `push_to_hub`: False
- `resume_from_checkpoint`: None
- `hub_model_id`: None
- `hub_strategy`: every_save
- `hub_private_repo`: None
- `hub_always_push`: False
- `hub_revision`: None
- `gradient_checkpointing`: False
- `gradient_checkpointing_kwargs`: None
- `include_inputs_for_metrics`: False
- `include_for_metrics`: []
- `eval_do_concat_batches`: True
- `fp16_backend`: auto
- `push_to_hub_model_id`: None
- `push_to_hub_organization`: None
- `mp_parameters`: 
- `auto_find_batch_size`: False
- `full_determinism`: False
- `torchdynamo`: None
- `ray_scope`: last
- `ddp_timeout`: 1800
- `torch_compile`: False
- `torch_compile_backend`: None
- `torch_compile_mode`: None
- `include_tokens_per_second`: False
- `include_num_input_tokens_seen`: no
- `neftune_noise_alpha`: None
- `optim_target_modules`: None
- `batch_eval_metrics`: False
- `eval_on_start`: False
- `use_liger_kernel`: False
- `liger_kernel_config`: None
- `eval_use_gather_object`: False
- `average_tokens_across_devices`: True
- `prompts`: None
- `batch_sampler`: no_duplicates
- `multi_dataset_batch_sampler`: proportional
- `router_mapping`: {}
- `learning_rate_mapping`: {}

</details>

### Training Logs
<details><summary>Click to expand</summary>

| Epoch   | Step     | Training Loss | Validation Loss |
|:-------:|:--------:|:-------------:|:---------------:|
| 0.01    | 10       | 0.009         | -               |
| 0.02    | 20       | 0.0461        | -               |
| 0.03    | 30       | 0.04          | -               |
| 0.04    | 40       | 0.0242        | -               |
| 0.05    | 50       | 0.0236        | -               |
| 0.06    | 60       | 0.0118        | -               |
| 0.07    | 70       | 0.0284        | -               |
| 0.08    | 80       | 0.0044        | -               |
| 0.09    | 90       | 0.0188        | -               |
| 0.1     | 100      | 0.0156        | -               |
| 0.11    | 110      | 0.0071        | -               |
| 0.12    | 120      | 0.0089        | -               |
| 0.13    | 130      | 0.0159        | -               |
| 0.14    | 140      | 0.0081        | -               |
| 0.15    | 150      | 0.0054        | -               |
| 0.16    | 160      | 0.0074        | -               |
| 0.17    | 170      | 0.0194        | -               |
| 0.18    | 180      | 0.0043        | -               |
| 0.19    | 190      | 0.0033        | -               |
| 0.2     | 200      | 0.0058        | -               |
| 0.21    | 210      | 0.0089        | -               |
| 0.22    | 220      | 0.0043        | -               |
| 0.23    | 230      | 0.0046        | -               |
| 0.24    | 240      | 0.002         | -               |
| 0.25    | 250      | 0.0046        | -               |
| 0.26    | 260      | 0.0078        | -               |
| 0.27    | 270      | 0.0063        | -               |
| 0.28    | 280      | 0.0165        | -               |
| 0.29    | 290      | 0.0103        | -               |
| 0.3     | 300      | 0.0081        | -               |
| 0.31    | 310      | 0.0063        | -               |
| 0.32    | 320      | 0.0141        | -               |
| 0.33    | 330      | 0.0039        | -               |
| 0.34    | 340      | 0.0022        | -               |
| 0.35    | 350      | 0.0076        | -               |
| 0.36    | 360      | 0.0032        | -               |
| 0.37    | 370      | 0.0095        | -               |
| 0.38    | 380      | 0.0075        | -               |
| 0.39    | 390      | 0.0028        | -               |
| 0.4     | 400      | 0.0026        | -               |
| 0.41    | 410      | 0.0048        | -               |
| 0.42    | 420      | 0.0008        | -               |
| 0.43    | 430      | 0.015         | -               |
| 0.44    | 440      | 0.0014        | -               |
| 0.45    | 450      | 0.0028        | -               |
| 0.46    | 460      | 0.0024        | -               |
| 0.47    | 470      | 0.0066        | -               |
| 0.48    | 480      | 0.0017        | -               |
| 0.49    | 490      | 0.0083        | -               |
| 0.5     | 500      | 0.0059        | -               |
| 0.51    | 510      | 0.0025        | -               |
| 0.52    | 520      | 0.0219        | -               |
| 0.53    | 530      | 0.0059        | -               |
| 0.54    | 540      | 0.0106        | -               |
| 0.55    | 550      | 0.001         | -               |
| 0.56    | 560      | 0.0039        | -               |
| 0.57    | 570      | 0.0131        | -               |
| 0.58    | 580      | 0.0036        | -               |
| 0.59    | 590      | 0.0039        | -               |
| 0.6     | 600      | 0.0099        | -               |
| 0.61    | 610      | 0.0044        | -               |
| 0.62    | 620      | 0.0145        | -               |
| 0.63    | 630      | 0.0024        | -               |
| 0.64    | 640      | 0.0072        | -               |
| 0.65    | 650      | 0.0044        | -               |
| 0.66    | 660      | 0.0065        | -               |
| 0.67    | 670      | 0.004         | -               |
| 0.68    | 680      | 0.0059        | -               |
| 0.69    | 690      | 0.006         | -               |
| 0.7     | 700      | 0.0017        | -               |
| 0.71    | 710      | 0.0103        | -               |
| 0.72    | 720      | 0.002         | -               |
| 0.73    | 730      | 0.016         | -               |
| 0.74    | 740      | 0.0005        | -               |
| 0.75    | 750      | 0.0101        | -               |
| 0.76    | 760      | 0.0064        | -               |
| 0.77    | 770      | 0.0101        | -               |
| 0.78    | 780      | 0.0032        | -               |
| 0.79    | 790      | 0.001         | -               |
| 0.8     | 800      | 0.008         | -               |
| 0.81    | 810      | 0.0031        | -               |
| 0.82    | 820      | 0.0014        | -               |
| 0.83    | 830      | 0.0125        | -               |
| 0.84    | 840      | 0.0024        | -               |
| 0.85    | 850      | 0.0129        | -               |
| 0.86    | 860      | 0.0059        | -               |
| 0.87    | 870      | 0.0057        | -               |
| 0.88    | 880      | 0.0015        | -               |
| 0.89    | 890      | 0.0093        | -               |
| 0.9     | 900      | 0.0038        | -               |
| 0.91    | 910      | 0.017         | -               |
| 0.92    | 920      | 0.0038        | -               |
| 0.93    | 930      | 0.0047        | -               |
| 0.94    | 940      | 0.0014        | -               |
| 0.95    | 950      | 0.0053        | -               |
| 0.96    | 960      | 0.0083        | -               |
| 0.97    | 970      | 0.0028        | -               |
| 0.98    | 980      | 0.0101        | -               |
| 0.99    | 990      | 0.0118        | -               |
| 1.0     | 1000     | 0.0008        | 0.0031          |
| 1.01    | 1010     | 0.003         | -               |
| 1.02    | 1020     | 0.0138        | -               |
| 1.03    | 1030     | 0.0036        | -               |
| 1.04    | 1040     | 0.0007        | -               |
| 1.05    | 1050     | 0.0019        | -               |
| 1.06    | 1060     | 0.0012        | -               |
| 1.07    | 1070     | 0.0048        | -               |
| 1.08    | 1080     | 0.0012        | -               |
| 1.09    | 1090     | 0.0056        | -               |
| 1.1     | 1100     | 0.0017        | -               |
| 1.11    | 1110     | 0.0035        | -               |
| 1.12    | 1120     | 0.0239        | -               |
| 1.13    | 1130     | 0.0077        | -               |
| 1.1400  | 1140     | 0.0011        | -               |
| 1.15    | 1150     | 0.0113        | -               |
| 1.16    | 1160     | 0.008         | -               |
| 1.17    | 1170     | 0.0128        | -               |
| 1.18    | 1180     | 0.0075        | -               |
| 1.19    | 1190     | 0.0039        | -               |
| 1.2     | 1200     | 0.0033        | -               |
| 1.21    | 1210     | 0.0015        | -               |
| 1.22    | 1220     | 0.0016        | -               |
| 1.23    | 1230     | 0.0028        | -               |
| 1.24    | 1240     | 0.0105        | -               |
| 1.25    | 1250     | 0.0085        | -               |
| 1.26    | 1260     | 0.0008        | -               |
| 1.27    | 1270     | 0.0025        | -               |
| 1.28    | 1280     | 0.0023        | -               |
| 1.29    | 1290     | 0.0083        | -               |
| 1.3     | 1300     | 0.0016        | -               |
| 1.31    | 1310     | 0.0012        | -               |
| 1.32    | 1320     | 0.0016        | -               |
| 1.33    | 1330     | 0.01          | -               |
| 1.34    | 1340     | 0.0035        | -               |
| 1.35    | 1350     | 0.0064        | -               |
| 1.3600  | 1360     | 0.0027        | -               |
| 1.37    | 1370     | 0.0067        | -               |
| 1.38    | 1380     | 0.0088        | -               |
| 1.3900  | 1390     | 0.0133        | -               |
| 1.4     | 1400     | 0.0011        | -               |
| 1.41    | 1410     | 0.0059        | -               |
| 1.42    | 1420     | 0.0005        | -               |
| 1.43    | 1430     | 0.0013        | -               |
| 1.44    | 1440     | 0.0061        | -               |
| 1.45    | 1450     | 0.0027        | -               |
| 1.46    | 1460     | 0.0016        | -               |
| 1.47    | 1470     | 0.0012        | -               |
| 1.48    | 1480     | 0.003         | -               |
| 1.49    | 1490     | 0.0055        | -               |
| 1.5     | 1500     | 0.0023        | -               |
| 1.51    | 1510     | 0.0012        | -               |
| 1.52    | 1520     | 0.0013        | -               |
| 1.53    | 1530     | 0.0028        | -               |
| 1.54    | 1540     | 0.0059        | -               |
| 1.55    | 1550     | 0.0025        | -               |
| 1.56    | 1560     | 0.0073        | -               |
| 1.5700  | 1570     | 0.0013        | -               |
| 1.58    | 1580     | 0.0008        | -               |
| 1.5900  | 1590     | 0.0026        | -               |
| 1.6     | 1600     | 0.0008        | -               |
| 1.6100  | 1610     | 0.0009        | -               |
| 1.62    | 1620     | 0.0012        | -               |
| 1.63    | 1630     | 0.0019        | -               |
| 1.6400  | 1640     | 0.0035        | -               |
| 1.65    | 1650     | 0.0023        | -               |
| 1.6600  | 1660     | 0.0089        | -               |
| 1.67    | 1670     | 0.0018        | -               |
| 1.6800  | 1680     | 0.0021        | -               |
| 1.69    | 1690     | 0.0012        | -               |
| 1.7     | 1700     | 0.0014        | -               |
| 1.71    | 1710     | 0.0025        | -               |
| 1.72    | 1720     | 0.001         | -               |
| 1.73    | 1730     | 0.0042        | -               |
| 1.74    | 1740     | 0.0035        | -               |
| 1.75    | 1750     | 0.002         | -               |
| 1.76    | 1760     | 0.0023        | -               |
| 1.77    | 1770     | 0.0017        | -               |
| 1.78    | 1780     | 0.0127        | -               |
| 1.79    | 1790     | 0.0006        | -               |
| 1.8     | 1800     | 0.0016        | -               |
| 1.81    | 1810     | 0.0024        | -               |
| 1.8200  | 1820     | 0.0031        | -               |
| 1.83    | 1830     | 0.0007        | -               |
| 1.8400  | 1840     | 0.0024        | -               |
| 1.85    | 1850     | 0.0035        | -               |
| 1.8600  | 1860     | 0.0057        | -               |
| 1.87    | 1870     | 0.0006        | -               |
| 1.88    | 1880     | 0.0029        | -               |
| 1.8900  | 1890     | 0.0017        | -               |
| 1.9     | 1900     | 0.0006        | -               |
| 1.9100  | 1910     | 0.0029        | -               |
| 1.92    | 1920     | 0.004         | -               |
| 1.9300  | 1930     | 0.0006        | -               |
| 1.94    | 1940     | 0.0007        | -               |
| 1.95    | 1950     | 0.0009        | -               |
| 1.96    | 1960     | 0.0011        | -               |
| 1.97    | 1970     | 0.0007        | -               |
| 1.98    | 1980     | 0.0005        | -               |
| 1.99    | 1990     | 0.002         | -               |
| 2.0     | 2000     | 0.0018        | 0.0020          |
| 2.01    | 2010     | 0.0008        | -               |
| 2.02    | 2020     | 0.0013        | -               |
| 2.03    | 2030     | 0.0071        | -               |
| 2.04    | 2040     | 0.0107        | -               |
| 2.05    | 2050     | 0.0065        | -               |
| 2.06    | 2060     | 0.0076        | -               |
| 2.07    | 2070     | 0.0006        | -               |
| 2.08    | 2080     | 0.003         | -               |
| 2.09    | 2090     | 0.0022        | -               |
| 2.1     | 2100     | 0.0039        | -               |
| 2.11    | 2110     | 0.0023        | -               |
| 2.12    | 2120     | 0.0084        | -               |
| 2.13    | 2130     | 0.0083        | -               |
| 2.14    | 2140     | 0.0089        | -               |
| 2.15    | 2150     | 0.0015        | -               |
| 2.16    | 2160     | 0.0006        | -               |
| 2.17    | 2170     | 0.0011        | -               |
| 2.18    | 2180     | 0.0065        | -               |
| 2.19    | 2190     | 0.0103        | -               |
| 2.2     | 2200     | 0.0019        | -               |
| 2.21    | 2210     | 0.0054        | -               |
| 2.22    | 2220     | 0.0022        | -               |
| 2.23    | 2230     | 0.0013        | -               |
| 2.24    | 2240     | 0.0015        | -               |
| 2.25    | 2250     | 0.0011        | -               |
| 2.26    | 2260     | 0.0063        | -               |
| 2.27    | 2270     | 0.0061        | -               |
| 2.2800  | 2280     | 0.001         | -               |
| 2.29    | 2290     | 0.0018        | -               |
| 2.3     | 2300     | 0.0028        | -               |
| 2.31    | 2310     | 0.0022        | -               |
| 2.32    | 2320     | 0.0014        | -               |
| 2.33    | 2330     | 0.0019        | -               |
| 2.34    | 2340     | 0.0008        | -               |
| 2.35    | 2350     | 0.0042        | -               |
| 2.36    | 2360     | 0.0003        | -               |
| 2.37    | 2370     | 0.0024        | -               |
| 2.38    | 2380     | 0.0006        | -               |
| 2.39    | 2390     | 0.001         | -               |
| 2.4     | 2400     | 0.0044        | -               |
| 2.41    | 2410     | 0.0023        | -               |
| 2.42    | 2420     | 0.0011        | -               |
| 2.43    | 2430     | 0.0005        | -               |
| 2.44    | 2440     | 0.0035        | -               |
| 2.45    | 2450     | 0.0009        | -               |
| 2.46    | 2460     | 0.0044        | -               |
| 2.4700  | 2470     | 0.0022        | -               |
| 2.48    | 2480     | 0.0005        | -               |
| 2.49    | 2490     | 0.0012        | -               |
| 2.5     | 2500     | 0.0016        | -               |
| 2.51    | 2510     | 0.0026        | -               |
| 2.52    | 2520     | 0.0009        | -               |
| 2.5300  | 2530     | 0.004         | -               |
| 2.54    | 2540     | 0.001         | -               |
| 2.55    | 2550     | 0.001         | -               |
| 2.56    | 2560     | 0.006         | -               |
| 2.57    | 2570     | 0.0011        | -               |
| 2.58    | 2580     | 0.0014        | -               |
| 2.59    | 2590     | 0.0014        | -               |
| 2.6     | 2600     | 0.0009        | -               |
| 2.61    | 2610     | 0.0037        | -               |
| 2.62    | 2620     | 0.0014        | -               |
| 2.63    | 2630     | 0.001         | -               |
| 2.64    | 2640     | 0.005         | -               |
| 2.65    | 2650     | 0.0008        | -               |
| 2.66    | 2660     | 0.001         | -               |
| 2.67    | 2670     | 0.0006        | -               |
| 2.68    | 2680     | 0.0123        | -               |
| 2.69    | 2690     | 0.0005        | -               |
| 2.7     | 2700     | 0.0065        | -               |
| 2.71    | 2710     | 0.0025        | -               |
| 2.7200  | 2720     | 0.0005        | -               |
| 2.73    | 2730     | 0.0028        | -               |
| 2.74    | 2740     | 0.0026        | -               |
| 2.75    | 2750     | 0.0024        | -               |
| 2.76    | 2760     | 0.0022        | -               |
| 2.77    | 2770     | 0.0007        | -               |
| 2.7800  | 2780     | 0.0031        | -               |
| 2.79    | 2790     | 0.0041        | -               |
| 2.8     | 2800     | 0.0008        | -               |
| 2.81    | 2810     | 0.002         | -               |
| 2.82    | 2820     | 0.0026        | -               |
| 2.83    | 2830     | 0.0014        | -               |
| 2.84    | 2840     | 0.0007        | -               |
| 2.85    | 2850     | 0.0009        | -               |
| 2.86    | 2860     | 0.0012        | -               |
| 2.87    | 2870     | 0.0052        | -               |
| 2.88    | 2880     | 0.0006        | -               |
| 2.89    | 2890     | 0.0024        | -               |
| 2.9     | 2900     | 0.0006        | -               |
| 2.91    | 2910     | 0.0031        | -               |
| 2.92    | 2920     | 0.0014        | -               |
| 2.93    | 2930     | 0.0049        | -               |
| 2.94    | 2940     | 0.001         | -               |
| 2.95    | 2950     | 0.0045        | -               |
| 2.96    | 2960     | 0.0062        | -               |
| 2.9700  | 2970     | 0.0005        | -               |
| 2.98    | 2980     | 0.0028        | -               |
| 2.99    | 2990     | 0.0015        | -               |
| **3.0** | **3000** | **0.001**     | **0.002**       |

* The bold row denotes the saved checkpoint.
</details>

### Training Time
- **Training**: 4.9 minutes
- **Evaluation**: 12.2 seconds
- **Total**: 5.1 minutes

### Framework Versions
- Python: 3.12.10
- Sentence Transformers: 5.7.0
- Transformers: 4.57.6
- PyTorch: 2.11.0+cu128
- Accelerate: 1.16.0
- Datasets: 5.0.1
- Tokenizers: 0.22.2

## Additional Resources

- [Training and Finetuning Embedding Models with Sentence Transformers](https://huggingface.co/blog/train-sentence-transformers): the end-to-end guide for training or finetuning Sentence Transformer models.
- [Introduction to Matryoshka Embedding Models](https://huggingface.co/blog/matryoshka): variable-size embeddings that can be truncated with minimal quality loss.
- [Binary and Scalar Embedding Quantization for Significantly Faster & Cheaper Retrieval](https://huggingface.co/blog/embedding-quantization): post-training compression of embedding vectors.
- [Multimodal Embedding & Reranker Models with Sentence Transformers](https://huggingface.co/blog/multimodal-sentence-transformers): use text, image, audio, and video models through the same API.
- [Training and Finetuning Multimodal Embedding & Reranker Models with Sentence Transformers](https://huggingface.co/blog/train-multimodal-sentence-transformers): train multimodal embedding models, with a Visual Document Retrieval walkthrough.

## Citation

### BibTeX

#### Sentence Transformers
```bibtex
@inproceedings{reimers-2019-sentence-bert,
    title = "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks",
    author = "Reimers, Nils and Gurevych, Iryna",
    booktitle = "Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing",
    month = "11",
    year = "2019",
    publisher = "Association for Computational Linguistics",
    url = "https://arxiv.org/abs/1908.10084",
}
```

#### MultipleNegativesRankingLoss
```bibtex
@misc{oord2019representationlearningcontrastivepredictive,
      title={Representation Learning with Contrastive Predictive Coding},
      author={Aaron van den Oord and Yazhe Li and Oriol Vinyals},
      year={2019},
      eprint={1807.03748},
      archivePrefix={arXiv},
      primaryClass={cs.LG},
      url={https://arxiv.org/abs/1807.03748},
}
```

<!--
## Glossary

*Clearly define terms in order to be accessible across audiences.*
-->

<!--
## Model Card Authors

*Lists the people who create the model card, providing recognition and accountability for the detailed work that goes into its construction.*
-->

<!--
## Model Card Contact

*Provides a way for people who have updates to the Model Card, suggestions, or questions, to contact the Model Card authors.*
-->