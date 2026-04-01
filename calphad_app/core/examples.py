"""Pre-built example presets for each calculation panel.

All examples verified to work with COST507.tdb.
Covers: Al alloys, steels, Cu alloys, Ti alloys, Mg alloys, Ni superalloys.
"""

from __future__ import annotations
from dataclasses import dataclass, field


# ---------------------------------------------------------------------------
# Phase Diagram examples
# ---------------------------------------------------------------------------

@dataclass
class PhaseDiagramExample:
    name: str
    description: str
    el1: str
    el2: str
    t_min: float
    t_max: float


PHASE_DIAGRAM_EXAMPLES: list[PhaseDiagramExample] = [
    PhaseDiagramExample("Al-Si (casting alloys)", "Eutectic at ~850 K. Simple diagram — good starting point. FCC aluminum + diamond silicon. Basis of all Al casting alloys.", "AL", "SI", 300, 1300),
    PhaseDiagramExample("Al-Cu (aerospace 2xxx)", "Eutectic at ~821 K with Al2Cu (theta) intermetallic. Basis of 2xxx aerospace alloys. Shows peritectic and eutectic reactions.", "AL", "CU", 300, 1400),
    PhaseDiagramExample("Fe-C (steel foundation)", "The most important diagram in metallurgy. Shows austenite, ferrite, cementite, and the eutectoid at ~1000 K.", "FE", "C", 300, 2000),
    PhaseDiagramExample("Cu-Zn (brass)", "Complex diagram with alpha, beta, gamma brass phases. Demonstrates order-disorder transitions in brass alloys.", "CU", "ZN", 300, 1400),
    PhaseDiagramExample("Ti-Al (aerospace intermetallics)", "Alpha-Ti (HCP), beta-Ti (BCC), Ti3Al, gamma-TiAl. Lightweight high-temperature aerospace intermetallic alloys.", "TI", "AL", 500, 2000),
    PhaseDiagramExample("Al-Mg (marine 5xxx)", "Eutectic at ~723 K. Beta (Al3Mg2) and Gamma (Al12Mg17) phases. Basis of 5xxx marine/structural alloys.", "AL", "MG", 300, 1000),
    PhaseDiagramExample("Fe-Cr (stainless steel basis)", "Shows ferrite and sigma phase regions. Sigma causes embrittlement in stainless steels — a major industrial concern.", "FE", "CR", 300, 2200),
    PhaseDiagramExample("Cu-Sn (bronze)", "Peritectic system with multiple intermetallic phases. Basis of all bronze alloys used since the Bronze Age.", "CU", "SN", 300, 1400),
    PhaseDiagramExample("Ni-Al (superalloys)", "Shows gamma (FCC) + gamma-prime (Ni3Al) — the key strengthening mechanism in Ni-based superalloys for jet engines.", "NI", "AL", 300, 2000),
    PhaseDiagramExample("Mg-Zn (Mg alloys)", "Shows MgZn2 (eta) phase used for precipitation strengthening in Mg alloys. Also relates to 7xxx Al alloy design.", "MG", "ZN", 300, 1000),
]


# ---------------------------------------------------------------------------
# Equilibrium examples
# ---------------------------------------------------------------------------

@dataclass
class EquilibriumExample:
    name: str
    description: str
    compositions: dict
    temperature: float


EQUILIBRIUM_EXAMPLES: list[EquilibriumExample] = [
    EquilibriumExample("Al-5%Cu at 800 K (two-phase)", "FCC + Al2Cu (theta) — the strengthening precipitate in 2xxx alloys. Classic age-hardening equilibrium.", {"CU": 0.05}, 800),
    EquilibriumExample("Al-7%Si at 900 K (fully liquid)", "Above the liquidus — alloy is fully liquid. Compare with 800 K to see how temperature changes phase balance.", {"SI": 0.07}, 900),
    EquilibriumExample("Al-7%Si at 800 K (solid)", "Below eutectic — FCC aluminum + diamond silicon. The two-phase microstructure of a casting alloy.", {"SI": 0.07}, 800),
    EquilibriumExample("Fe-0.8%C at 1000 K (eutectoid)", "Near the eutectoid composition. Shows the austenite-to-pearlite transformation region critical to steel heat treatment.", {"C": 0.04}, 1000),
    EquilibriumExample("Cu-30%Zn at 800 K (alpha brass)", "Single-phase alpha brass (FCC). Used in cartridge cases, plumbing fittings, and musical instruments.", {"ZN": 0.30}, 800),
    EquilibriumExample("Ti-10%Al at 1200 K (dual-phase Ti)", "Alpha + beta titanium coexistence. The basis of Ti-6Al-4V, the most widely used titanium alloy.", {"AL": 0.10}, 1200),
    EquilibriumExample("Ni-15%Al at 1000 K (superalloy)", "Gamma (FCC) + gamma-prime (Ni3Al). This two-phase mixture gives superalloys extraordinary high-temperature strength.", {"AL": 0.15}, 1000),
    EquilibriumExample("Al-4%Mg at 700 K (single phase)", "Single-phase FCC — Mg fully dissolved. This is why 5xxx alloys are not age-hardened: they are solid solution strengthened.", {"MG": 0.04}, 700),
    EquilibriumExample("Fe-18%Cr at 900 K (ferritic stainless)", "BCC ferrite phase. Ferritic stainless steel (like 430 grade). Check for sigma phase stability.", {"CR": 0.18}, 900),
    EquilibriumExample("Al-1%Mg-0.6%Si at 450 K (6061 aging)", "Ternary equilibrium at aging temperature. Look for Mg2Si precipitate — the key strengthener in 6xxx alloys.", {"MG": 0.01, "SI": 0.006}, 450),
]


# ---------------------------------------------------------------------------
# Stepping examples
# ---------------------------------------------------------------------------

@dataclass
class SteppingExample:
    name: str
    description: str
    el1: str
    el2: str
    comp: float
    t_min: float
    t_max: float
    t_step: float


STEPPING_EXAMPLES: list[SteppingExample] = [
    SteppingExample("Al-7%Si (casting solidification)", "Solidus, liquidus, and eutectic plateau visible. The flat region near 850 K is where eutectic Al+Si freezes.", "AL", "SI", 0.07, 300, 1000, 5),
    SteppingExample("Al-5%Cu (theta precipitation)", "Al2Cu (theta) phase appears below ~550 K. This precipitate is why 2024 aluminum gets stronger when aged.", "AL", "CU", 0.05, 300, 1000, 5),
    SteppingExample("Fe-0.4%C (medium carbon steel)", "Full phase sequence: ferrite to austenite to liquid. Shows the eutectoid and solidus/liquidus clearly.", "FE", "C", 0.02, 500, 1800, 10),
    SteppingExample("Cu-10%Sn (bronze solidification)", "Peritectic cascade — multiple solid phases form at different temperatures. This is why bronze casting is tricky.", "CU", "SN", 0.10, 300, 1400, 5),
    SteppingExample("Ti-10%Al (alpha/beta transition)", "HCP alpha to BCC beta transition. The alpha/beta ratio controls the mechanical properties of Ti-6Al-4V.", "TI", "AL", 0.10, 500, 2000, 10),
    SteppingExample("Ni-15%Al (gamma-prime dissolution)", "Gamma-prime (Ni3Al) dissolves as temperature rises. The solvus temperature is critical for superalloy heat treatment.", "NI", "AL", 0.15, 800, 1700, 5),
    SteppingExample("Al-4%Mg (5xxx marine)", "Simple — FCC solid solution across most of the range. Shows why 5xxx alloys are weldable and corrosion-resistant.", "AL", "MG", 0.04, 300, 1000, 5),
    SteppingExample("Mg-6%Zn (Mg alloy solidification)", "Shows MgZn2 formation. Mg-Zn alloys are lightweight alternatives to aluminum for automotive applications.", "MG", "ZN", 0.06, 300, 950, 5),
    SteppingExample("Fe-20%Cr (sigma embrittlement)", "Watch for sigma phase appearing at intermediate temperatures. This causes the '475 C embrittlement' problem in stainless steels.", "FE", "CR", 0.20, 600, 1800, 10),
    SteppingExample("Cu-30%Zn (brass phases)", "Alpha brass (FCC) at low T. Shows the transition to beta brass at higher temperatures.", "CU", "ZN", 0.30, 300, 1300, 5),
]


# ---------------------------------------------------------------------------
# Ternary Isothermal examples
# ---------------------------------------------------------------------------

@dataclass
class TernaryExample:
    name: str
    description: str
    el1: str
    el2: str
    el3: str
    temperature: float


TERNARY_EXAMPLES: list[TernaryExample] = [
    TernaryExample("Al-Si-Cu at 800 K (casting)", "Phase regions for A380-type die-casting alloys. Shows FCC, silicon, and Al2Cu intermetallic fields.", "AL", "SI", "CU", 800),
    TernaryExample("Al-Mg-Si at 800 K (6xxx)", "Mg2Si formation region — the precipitate that strengthens 6061, 6063, and other 6xxx series alloys.", "AL", "MG", "SI", 800),
    TernaryExample("Al-Cu-Mg at 800 K (2xxx)", "Aerospace 2xxx alloy family (2024, 2014). Shows the interaction between Cu and Mg alloying additions.", "AL", "CU", "MG", 800),
    TernaryExample("Fe-Cr-Ni at 1200 K (stainless)", "The Schaeffler diagram basis. Shows austenite (FCC) vs ferrite (BCC) stability — critical for welding stainless steel.", "FE", "CR", "NI", 1200),
    TernaryExample("Fe-Cr-C at 1100 K (tool steel)", "Carbide stability regions. M23C6 and M7C3 carbides control the hardness and wear resistance of tool steels.", "FE", "CR", "C", 1100),
    TernaryExample("Ti-Al-V at 1200 K (Ti-6Al-4V)", "The most important titanium alloy. Shows alpha/beta phase fields — V stabilizes the beta (BCC) phase.", "TI", "AL", "V", 1200),
    TernaryExample("Mg-Al-Zn at 600 K (AZ alloys)", "AZ91 and AZ31 magnesium alloys. Shows Mg17Al12 (beta) phase region — the main precipitate in Mg-Al alloys.", "MG", "AL", "ZN", 600),
    TernaryExample("Al-Zn-Mg at 800 K (7xxx)", "Basis of 7075 and 7050 — the strongest aluminum alloys. MgZn2 (eta) is the key strengthening precipitate.", "AL", "ZN", "MG", 800),
    TernaryExample("Cu-Zn-Sn at 800 K (gunmetal)", "Traditional gunmetal/red brass alloy system. Shows the complex interaction between zinc and tin additions.", "CU", "ZN", "SN", 800),
    TernaryExample("Fe-C-Mn at 1100 K (structural steel)", "Mn is the most common alloying element in structural steel. Shows how Mn expands the austenite field.", "FE", "C", "MN", 1100),
]


# ---------------------------------------------------------------------------
# Thermo Properties examples
# ---------------------------------------------------------------------------

@dataclass
class ThermoPropsExample:
    name: str
    description: str
    compositions: dict
    t_min: float
    t_max: float
    t_step: float


THERMO_PROPS_EXAMPLES: list[ThermoPropsExample] = [
    ThermoPropsExample("Al-7%Si Gibbs Energy", "Watch G drop as temperature rises. Melting shows up as a kink near 850 K where the eutectic forms.", {"SI": 0.07}, 300, 1000, 10),
    ThermoPropsExample("Fe-0.4%C steel transformation", "See Gibbs energy through ferrite to austenite to liquid. Slope changes mark phase transformations.", {"C": 0.02}, 500, 1800, 15),
    ThermoPropsExample("Al-5%Cu aging range", "Gibbs energy across the solvus. Below ~550 K, Al2Cu precipitates form — this is the aging temperature range.", {"CU": 0.05}, 300, 1000, 10),
    ThermoPropsExample("Pure Ni melting", "Near-pure nickel through its melting point (~1728 K). The G curve shows a sharp kink at the melting transition.", {"AL": 0.001}, 800, 2000, 15),
    ThermoPropsExample("Cu-30%Zn brass", "Alpha brass properties. The single-phase FCC region gives a smooth Gibbs energy curve until melting begins.", {"ZN": 0.30}, 300, 1300, 10),
    ThermoPropsExample("Ti-10%Al alpha/beta", "Gibbs energy through the alpha-beta transus. The HCP to BCC transition appears as a slope change.", {"AL": 0.10}, 600, 2000, 15),
    ThermoPropsExample("Mg-9%Al (AZ91 basis)", "Shows Mg17Al12 dissolution. The beta phase dissolves at ~410 C — the solution treatment temperature for AZ91.", {"AL": 0.09}, 300, 950, 10),
    ThermoPropsExample("Ni-15%Al superalloy", "Gamma-prime solvus visible in the Gibbs energy curve. Critical for superalloy heat treatment design.", {"AL": 0.15}, 800, 1700, 10),
    ThermoPropsExample("Fe-20%Cr ferritic stainless", "Watch for sigma phase stability window. The Gibbs energy reflects the embrittlement risk at 600-900 K.", {"CR": 0.20}, 500, 1800, 15),
    ThermoPropsExample("Al-1%Mg-0.6%Si (6061)", "Ternary thermodynamic properties. Shows the precipitation regime where Mg2Si forms during aging.", {"MG": 0.01, "SI": 0.006}, 300, 1000, 10),
]


# ---------------------------------------------------------------------------
# Driving Force examples
# ---------------------------------------------------------------------------

@dataclass
class DrivingForceExample:
    name: str
    description: str
    compositions: dict
    temperature: float


DRIVING_FORCE_EXAMPLES: list[DrivingForceExample] = [
    DrivingForceExample("Al-5%Cu at 600 K (theta precipitation)", "Al2Cu (theta) has a high driving force — that is why it precipitates during aging. Higher force = faster nucleation.", {"CU": 0.05}, 600),
    DrivingForceExample("Al-7%Si at 800 K (eutectic Si)", "Diamond-Si has driving force below the eutectic. This is why silicon particles form in the casting.", {"SI": 0.07}, 800),
    DrivingForceExample("Fe-0.4%C at 900 K (pearlite)", "Cementite (Fe3C) driving force in the eutectoid range. This controls pearlite formation rate during cooling.", {"C": 0.02}, 900),
    DrivingForceExample("Ni-15%Al at 1000 K (gamma-prime)", "Gamma-prime (Ni3Al) precipitation driving force. The magnitude determines how quickly the alloy age-hardens.", {"AL": 0.15}, 1000),
    DrivingForceExample("Ti-10%Al at 1100 K (ordering)", "Ti3Al ordered phase driving force. Shows the thermodynamic tendency for chemical ordering in titanium aluminides.", {"AL": 0.10}, 1100),
    DrivingForceExample("Al-4%Mg at 400 K (beta sensitization)", "Beta (Al3Mg2) driving force at sensitization temperature. This phase causes intergranular corrosion in 5xxx alloys.", {"MG": 0.04}, 400),
    DrivingForceExample("Fe-20%Cr at 800 K (sigma risk)", "Sigma phase driving force in high-Cr steel. High driving force means fast sigma formation — embrittlement risk.", {"CR": 0.20}, 800),
    DrivingForceExample("Mg-9%Al at 450 K (beta-Mg)", "Mg17Al12 (beta) precipitation driving force in AZ91. This controls the response to aging treatment.", {"AL": 0.09}, 450),
    DrivingForceExample("Cu-10%Sn at 600 K (bronze)", "Intermetallic phase driving forces in bronze. Multiple compounds compete to form — see which has the highest force.", {"SN": 0.10}, 600),
    DrivingForceExample("Al-5%Cu-0.5%Mg at 450 K (2024 aging)", "Ternary driving forces during T6 aging. Multiple precipitate phases compete — S-phase vs theta (Al2Cu).", {"CU": 0.05, "MG": 0.005}, 450),
]


# ---------------------------------------------------------------------------
# T-Zero examples
# ---------------------------------------------------------------------------

@dataclass
class TZeroExample:
    name: str
    description: str
    el1: str
    el2: str
    comp: float
    phase1: str
    phase2: str
    t_min: float
    t_max: float


TZERO_EXAMPLES: list[TZeroExample] = [
    TZeroExample("Al-Mg FCC vs Liquid", "T0 ~ 857 K — where FCC and liquid have equal Gibbs energy. Below T0, FCC is more stable; above, liquid wins.", "AL", "MG", 0.10, "FCC_A1", "LIQUID", 500, 1200),
    TZeroExample("Al-Cu FCC vs Liquid", "T0 ~ 868 K. Compare with the equilibrium liquidus to understand the undercooling needed for solidification.", "AL", "CU", 0.05, "FCC_A1", "LIQUID", 500, 1200),
    TZeroExample("Fe-C BCC vs FCC (martensite)", "T0 for the martensite transformation. Below this temperature, BCC is energetically favored over FCC.", "FE", "C", 0.02, "BCC_A2", "FCC_A1", 500, 1500),
    TZeroExample("Ti-Al HCP vs BCC (beta transus)", "T0 for the alpha/beta transition in Ti-6Al. Controls the microstructure after quenching from the beta field.", "TI", "AL", 0.10, "HCP_A3", "BCC_A2", 800, 2000),
    TZeroExample("Cu-Zn FCC vs BCC (brass)", "Alpha-to-beta brass transition T0. Determines which phase forms during rapid solidification of brass.", "CU", "ZN", 0.30, "FCC_A1", "BCC_A2", 400, 1200),
    TZeroExample("Fe-Cr BCC vs FCC", "Ferrite/austenite T0 with chromium. Cr is a ferrite stabilizer — it raises the T0 line.", "FE", "CR", 0.10, "BCC_A2", "FCC_A1", 500, 1800),
    TZeroExample("Ni-Al FCC vs Liquid", "Solidification T0 in Ni superalloys. The undercooling below this determines the solidification morphology.", "NI", "AL", 0.10, "FCC_A1", "LIQUID", 1000, 1900),
    TZeroExample("Al-Si FCC vs Diamond", "T0 between FCC aluminum and diamond silicon. Shows the relative stability of the two solid phases.", "AL", "SI", 0.05, "FCC_A1", "DIAMOND_A4", 300, 900),
    TZeroExample("Fe-Ni FCC vs BCC (invar)", "T0 in Fe-Ni. Near 30%Ni is the Invar composition — famous for its near-zero thermal expansion.", "FE", "NI", 0.30, "FCC_A1", "BCC_A2", 300, 1500),
    TZeroExample("Mg-Al HCP vs FCC", "T0 between Mg-HCP and Al-FCC solutions. Determines the massive transformation behavior in Mg-Al alloys.", "MG", "AL", 0.05, "HCP_A3", "FCC_A1", 300, 900),
]


# ---------------------------------------------------------------------------
# Single Phase Properties examples
# ---------------------------------------------------------------------------

@dataclass
class SinglePhaseExample:
    name: str
    description: str
    el1: str
    el2: str
    comp: float
    phases: list
    prop: str
    t_min: float
    t_max: float
    t_step: float


SINGLE_PHASE_EXAMPLES: list[SinglePhaseExample] = [
    SinglePhaseExample("Al-5%Cu: FCC vs Liquid (GM)", "Gibbs energy crossover — the curves cross near T0. Below that, solid FCC is more stable than liquid.", "AL", "CU", 0.05, ["FCC_A1", "LIQUID"], "GM", 300, 1000, 10),
    SinglePhaseExample("Al-7%Si: FCC vs Diamond (GM)", "Relative stability of the two solid phases in Al-Si alloys. FCC (Al) is more stable at most temperatures.", "AL", "SI", 0.07, ["FCC_A1", "DIAMOND_A4"], "GM", 300, 1000, 10),
    SinglePhaseExample("Fe-C: BCC vs FCC (GM)", "Ferrite vs austenite Gibbs energy — they cross at the transformation temperature. Key to steel heat treatment.", "FE", "C", 0.02, ["BCC_A2", "FCC_A1"], "GM", 600, 1600, 10),
    SinglePhaseExample("Fe-C: BCC vs FCC (enthalpy)", "Enthalpy difference drives the latent heat of the ferrite/austenite transformation. Important for thermal modeling.", "FE", "C", 0.02, ["BCC_A2", "FCC_A1"], "HM", 600, 1600, 10),
    SinglePhaseExample("Ti-Al: HCP vs BCC (GM)", "Alpha vs beta Ti Gibbs energy. The crossover is the T0 for the martensitic transformation in Ti alloys.", "TI", "AL", 0.10, ["HCP_A3", "BCC_A2"], "GM", 800, 2000, 15),
    SinglePhaseExample("Ni-Al: FCC vs Liquid (entropy)", "Entropy difference between solid and liquid Ni-Al. The entropy of fusion controls the undercooling behavior.", "NI", "AL", 0.10, ["FCC_A1", "LIQUID"], "SM", 1200, 1900, 10),
    SinglePhaseExample("Cu-Zn: FCC vs BCC (GM)", "Alpha vs beta brass Gibbs energy. Shows why alpha brass transforms to beta at high temperature.", "CU", "ZN", 0.30, ["FCC_A1", "BCC_A2"], "GM", 400, 1200, 10),
    SinglePhaseExample("Fe-Cr: BCC vs FCC (GM)", "Chromium stabilizes BCC (ferrite). The G curves show how Cr expands the ferrite stability field.", "FE", "CR", 0.10, ["BCC_A2", "FCC_A1"], "GM", 500, 1800, 15),
    SinglePhaseExample("Al-Mg: FCC vs HCP (enthalpy)", "Enthalpy of the FCC to HCP transformation in Al-Mg. The small difference explains why both phases can coexist.", "AL", "MG", 0.10, ["FCC_A1", "HCP_A3"], "HM", 300, 950, 10),
    SinglePhaseExample("Mg-Zn: HCP vs Liquid (GM)", "Solidification energetics of Mg-Zn. The G crossover gives the T0 for rapid solidification processing.", "MG", "ZN", 0.06, ["HCP_A3", "LIQUID"], "GM", 300, 950, 10),
]


# ---------------------------------------------------------------------------
# Volume / Phase Fractions examples
# ---------------------------------------------------------------------------

@dataclass
class VolumeExample:
    name: str
    description: str
    el1: str
    el2: str
    comp: float
    t_min: float
    t_max: float
    t_step: float


VOLUME_EXAMPLES: list[VolumeExample] = [
    VolumeExample("Al-7%Si (casting phases)", "Phase fractions vs temperature for an A356-type alloy. FCC + Diamond Si at low T, liquid above eutectic.", "AL", "SI", 0.07, 300, 1000, 10),
    VolumeExample("Al-5%Cu (theta phase)", "FCC + Al2Cu at low temperature, transitioning to liquid. The theta phase fraction shows the precipitation amount.", "AL", "CU", 0.05, 300, 1000, 10),
    VolumeExample("Fe-0.4%C (steel phases)", "Full phase fraction sequence: ferrite to austenite to liquid. The eutectoid and solidus are clearly visible.", "FE", "C", 0.02, 500, 1800, 15),
    VolumeExample("Cu-10%Sn (bronze)", "Bronze phase fractions. Multiple intermetallics appear and disappear at different temperatures.", "CU", "SN", 0.10, 300, 1400, 10),
    VolumeExample("Ti-10%Al (alpha/beta)", "Alpha (HCP) to beta (BCC) transition. The volume fraction of each phase controls mechanical properties.", "TI", "AL", 0.10, 600, 2000, 15),
    VolumeExample("Ni-15%Al (gamma-prime)", "Gamma-prime fraction vs temperature. The solvus temperature (where gamma-prime disappears) is critical for heat treatment.", "NI", "AL", 0.15, 800, 1700, 10),
    VolumeExample("Fe-20%Cr (sigma risk)", "Watch for sigma phase fraction at 700-1000 K. High sigma content causes severe embrittlement.", "FE", "CR", 0.20, 600, 1600, 10),
    VolumeExample("Mg-9%Al (AZ91 basis)", "Mg17Al12 (beta) phase fraction dissolves on heating. The solution temperature is visible as beta goes to 0.", "MG", "AL", 0.09, 300, 950, 10),
    VolumeExample("Cu-30%Zn (brass transition)", "Alpha (FCC) to beta (BCC) brass transition on heating. Industrial hot working is done in the beta-phase field.", "CU", "ZN", 0.30, 300, 1300, 10),
    VolumeExample("Al-1%Mn (dispersoid)", "Al6Mn dispersoid phase fraction. These fine particles control recrystallization in 3xxx series aluminum alloys.", "AL", "MN", 0.01, 300, 1000, 10),
]


# ---------------------------------------------------------------------------
# Scheil Solidification examples
# ---------------------------------------------------------------------------

@dataclass
class ScheilExample:
    name: str
    description: str
    elements: list
    compositions: dict
    start_temp_k: float
    step_k: float


SCHEIL_EXAMPLES: list[ScheilExample] = [
    ScheilExample("Al-7%Si (A356 casting)", "Classic casting alloy. Look for a eutectic plateau near 850 K where the last liquid freezes as Al+Si eutectic.", ["AL", "SI"], {"SI": 0.07}, 1000, 1.0),
    ScheilExample("Al-10%Si (hypereutectic)", "Higher silicon — more prominent eutectic plateau. More liquid remains at the eutectic temperature.", ["AL", "SI"], {"SI": 0.10}, 1000, 1.0),
    ScheilExample("Al-5%Cu (2xxx aerospace)", "Al2Cu (theta) forms at end of solidification. Microsegregation tab shows Cu enrichment in remaining liquid.", ["AL", "CU"], {"CU": 0.05}, 1000, 1.0),
    ScheilExample("Al-4%Mg (5xxx marine)", "Straightforward solidification. Compare with equilibrium stepping to see the non-equilibrium effect.", ["AL", "MG"], {"MG": 0.04}, 1000, 1.0),
    ScheilExample("Al-1%Mg-0.6%Si (6061)", "Ternary — most common structural Al alloy. Look for Mg2Si forming in the last stages of solidification.", ["AL", "MG", "SI"], {"MG": 0.01, "SI": 0.006}, 1000, 1.0),
    ScheilExample("Al-Si-Cu (A380 die-cast)", "Complex casting alloy with Si eutectic + Cu-rich phases. Shows why die-castings have complex microstructures.", ["AL", "SI", "CU"], {"SI": 0.09, "CU": 0.03}, 1000, 1.0),
    ScheilExample("Al-5%Zn-2%Mg (7xxx basis)", "Basis of 7075/7050. MgZn2 (eta) and other phases form during the terminal stages of solidification.", ["AL", "ZN", "MG"], {"ZN": 0.05, "MG": 0.02}, 1000, 1.0),
    ScheilExample("Fe-0.4%C (steel)", "Steel solidification. Peritectic reaction (delta ferrite to austenite) is a key feature of low-carbon steel casting.", ["FE", "C"], {"C": 0.02}, 1800, 1.0),
    ScheilExample("Cu-10%Sn (bronze)", "Bronze solidification. Peritectic cascades create complex as-cast microstructures with multiple intermetallics.", ["CU", "SN"], {"SN": 0.10}, 1400, 1.0),
    ScheilExample("Mg-9%Al (AZ91)", "Die-casting Mg alloy. Mg17Al12 (beta) forms as divorced eutectic — a distinctive feature of AZ91 castings.", ["MG", "AL"], {"AL": 0.09}, 950, 1.0),
]
