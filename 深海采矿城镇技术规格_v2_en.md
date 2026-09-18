# Technical Appendix: Deep-Sea Mining Towns Technical Specification

This document is a technical appendix to the *2072* worldbuilding document, recording the engineering-parameter detail behind the Deep-Sea Mining Towns. The document's main text (§6.8) retains the narrative and community-life content; this appendix retains the technical specification data, for reference when needed.

## A.1 Submerged-Factory-Tier Module Parameters

### Module Dimensions and Structure
- A single module is approximately 20–30 m wide and 12–15 m tall
- The cluster as a whole spans approximately 80–150 m horizontally
- Primary pod structure: high-strength titanium-alloy frame plus composite-material shell, shell thickness approximately 80–120 mm
- Interior held at 1 atmosphere; exterior approximately 10–15 atmospheres; differential-pressure sensor precision ±0.05 atmosphere
- Divided into a number of independent watertight compartments; flooding in a single compartment does not cause an overall loss of pressure

### Module Function and Environmental Control

| Module | Function | Gas environment | Temperature control | Protective-suit requirement |
| --- | --- | --- | --- | --- |
| A (Primary Processing) | Slurry solid–liquid separation, crushing and grading, dewatering | Air (wet feed eliminates dust-explosion risk) | Loose (10–40°C) | Sealed chemical-protective suit |
| B (Hydrometallurgy) | Acid/alkaline leaching to extract nickel, cobalt, copper, rare earths | Nitrogen (purity >99.5%, dissolved oxygen held <0.1 mg/L) | 40–70°C (ore-dependent) | Fully sealed protective work suit + independent air supply |
| C (Electrolytic Refining) | Fusion-powered electrolysis cells producing high-purity metal | Nitrogen + hydrogen recovery, jointly explosion-suppressed | ±2°C precision control, 40–55% humidity | Fully sealed protective work suit + independent air supply |
| D (Transport-Pod Loading) | High-density metal storage; transport-pod ingress/egress | Air (frequent airlock cycling cannot hold a stable alternative) | Loose (10–35°C, <70% humidity) | Light sealed suit |
| E (Personnel Control Core) | Life support, control consoles, airlocks, submersible docking | Normal air (18–22°C, 45–60% humidity, CO₂ <1,000 ppm) | Habitation standard | No protective suit required |

### Mutual-Aid Pairing Between Modules (Two-Person-Team Rule)
- Modules A and B are each other's aid pair (adjacent, reachable within 30 seconds)
- Module C stands an independent two-person watch (its electrical-safety rating is the highest; a second person is mandatory inside this module)
- Modules D and E are each other's aid pair
- Following any call from a module, the corresponding on-duty personnel must respond within 2 minutes

## A.2 Thermal Management System

### Sources of Waste Heat
- Overpotential losses in Module C's (Electrolytic Refining) electrolysis cells convert approximately 10–15% of input electrical power to waste heat
- At a total electrolysis power of approximately 50 MW, waste-heat output is approximately 5,000–7,500 kW, at a temperature of approximately 50–70°C

### Waste-Heat Cascade Path
- Module C's waste heat → preheats Module B's incoming slurry feed (slurry heated from 5–10°C to the 40–70°C leaching-reaction temperature)
- At a slurry flow of approximately 50–100 tonnes/hour, preheating to 30°C recovers approximately 3,000 kW of waste heat, covering approximately 55–60% of Module B's heating demand
- Remaining waste heat flows in sequence to light heating for Module D (approx. 75 kW) → habitation heating for Module E (approx. 50 kW) → preheating for the commuter submersibles

### Heat Balance by Module

| Module | Net heat demand | Source |
| --- | --- | --- |
| A (Primary Processing) | Approx. 100 kW (dehumidification fans) | Own mechanical heat + electrical |
| B (Hydrometallurgy) | Approx. 5,250 kW heating | 3,000 kW from Module C's waste heat + 2,200 kW electrical heating |
| C (Electrolytic Refining) | Net heat rejection approx. 5,500 kW | Seawater heat exchanger |
| D (Transport-Pod Loading) | Approx. 75 kW heating | Waste heat from Module C |
| E (Personnel Control Core) | Approx. 50 kW heating | Waste heat from Module C + equipment/occupant self-heating |
| System total HVAC power draw | Approx. 2,775 kW (≈2.8 MW) | Approx. 5.6% of primary-process electrolysis power |

## A.3 Economic Viability

### Construction Cost
- A single submerged-factory tier costs approximately $0.8–1.5 billion to build (including the primary pod structures, industrial equipment, umbilical cable, and commuter submersibles)
- Approximately 35–45% of a deep-sea town's total investment

### Operating-Cost Structure
- Labor cost approximately 10–15% (20–40 personnel; highly automated)
- By 2072, energy cost is approximately 5–15% of today's industrial electricity price, already negligible relative to other cost factors
- Reagent consumption (acids, organic extractants) approximately 15–20%
- Maintenance cost approximately 20–30% (underwater maintenance is harder than maintenance on land)

### Break-Even (Reference: a Mid-Sized Town)
- Refined-metal output approximately 100–200 tonnes/day
- At 2072 steady-state metal prices, annual revenue is approximately $1.5–4.0 billion
- Pre-tax margin approximately 60–80%; construction cost is recovered in roughly 3–6 years
- Principal risk: rare-earth prices self-eroding as deep-sea supply scales up (rare earths account for approximately 25–35% of total revenue)

## A.4 Guide-Cable Transport-Pod System

- Loaded ascent: inflatable buoyancy floats hold net weight close to neutral; a winch controls ascent speed at approximately 0.5–1 m/s, with automatic release when the pod reaches 5–10 m below the surface along the guide cable
- Empty descent: seawater ballast is taken on to control descent speed
- Load on the winch is close to zero; the guide cable primarily bears lateral restraint force
- Fail-safe direction is upward; multiple guide cables run in parallel to keep operations continuous

## A.5 Transport-Fleet Parameters (Mid-Sized Town)

- At approximately 100–200 tonnes/day of refined-metal output, this corresponds to approximately 50–100 sealed transport pods (approximately 2 tonnes each)
- Transport-ship capacity is approximately 2,000–5,000 tonnes, corresponding to roughly 10–25 days of output
- 2–3 dedicated ships maintain a steady sailing schedule
- Voyage to the nearest coastal port is approximately 500–2,000 km, roughly 1–4 days one way (15–20 knots)

## A.6 Three-Tier Structure: Depth and Staffing

| Tier | Depth | Personnel | Principal function |
| --- | --- | --- | --- |
| Surface tier | Sea surface | 400–800 (all residents) | Residential community, transport-pod docks, aviation deck, AUV/ROV control station, logistics dispatch |
| Submerged-factory tier | 100–150 m underwater | 20–40 (daily commute) | Primary processing → hydrometallurgy → electrolytic refining → transport-pod loading → personnel control core |
| Seabed tier | 4,000–5,000 m | Extremely few crewed visits (special tasks only) | Unmanned mining-vehicle fleets, slurry collection and transfer, waste reinjection |

## A.7 Surface-Tier Facility Parameters

- Transport-pod dock: low-profile dock, freeboard approximately 1–2 m
- Aviation platform: electromagnetically assisted takeoff/landing track approximately 300 m; scheduled flights reach a coastal port in 1–3 hours
- Actual staffing is approximately 60 in the submerged-factory tier, plus approximately 100 in surface operations and approximately 130 in life-support services, for a combined workforce of approximately 290; including dependents, total population is approximately 500–700 (a 24-hour, seven-day work cycle, with roughly 8 people rotating through each post)

## A.8 Submerged-Factory-Tier Environmental Parameters

- 100–150 m underwater, a depth at which wave energy has attenuated by approximately 95%
- Commuter submersibles take approximately 10–15 minutes to descend 100–150 m, with no decompression concerns

## A.9 Seabed-Tier Operating Parameters

- Operating depth 4,000–5,000 m
- Sonar wide-area sensing range approximately 100–300 m
- Crewed-dive frequency approximately 1–2 per month

## A.10 Response Threshold for Isolated Operations

- If coverage for immediate rescue would take longer than approximately 30 minutes to respond, the two-person-team requirement becomes mandatory

## A.11 Field Scale and Relocation Cycle

- The Clarion-Clipperton Zone (CCZ) covers approximately 4.5 million km², with uneven nodule coverage
- A single operating area's nodule-mining life is approximately 20–30 years
- Relocation distance can reach several hundred kilometers, over a relocation cycle of approximately 3–6 months (including AUV/ROV disassembly and recovery, the platform's own transit, and redeployment of the seabed system)

## A.12 Scale of Environmental-Monitoring Dispersion

- Sediment-plume dispersion can extend several tens of kilometers
