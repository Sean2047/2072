**Technical Appendix: Muule Technical Specifications**

This appendix gives the engineering-parameter detail behind §3.12, "Muule: The Personal Mobility Module," of the *2072* worldbuilding document — for reference in drafting.

# **I. Wheel-Assembly Specifications**

Muule's four-wheel form is built from two classes of wheel assembly: the main wheel (drive wheel) and the auxiliary wheel (trailing wheel). Both share the same diameter (Ø 0.60 m) and the same high-speed rating, which simplifies parts management. In the two-wheel form the auxiliary wheels fold away and stow at the rear of the body; during the stationary transformation, a single-degree-of-freedom deployment arm swings downward and locks mechanically on ground contact, triggering the body to tilt back 45°, which lowers the center of gravity and brings the occupant into a half-reclined posture.

| Item | Main wheel (drive) | Auxiliary wheel (trailing) |
| --- | --- | --- |
| Diameter | Ø 0.60 m | Ø 0.60 m (matches main wheel) |
| Width | W 0.24 m (full wheel) | W 0.12 m (standard motorcycle front-wheel spec) |
| Count | 2 (one per side) | 2 (one per side, folded and stowed at the rear of the body) |
| Function | Drive + steer + brake (active in both two- and four-wheel forms) | Load-bearing + brake (dedicated to the four-wheel form) |
| Stowage | Permanently deployed, always in ground contact | Single-degree-of-freedom deployment arm folded at the rear of the body, deploys into position when stationary |
| Deployment lock | — | Mechanically locks once the deployment arm is in position; lock is confirmed before any load is placed on it |
| Rotation speed at 160 km/h | Approx. 1,415 rpm | Approx. 1,415 rpm (same diameter, same speed) |
| Tire specification | High-speed tire, within a mature technology envelope | Same specification as the main wheel |

# **II. The Stationary-Transformation Timing Sequence**

Form-switching is strictly confined to moments when the vehicle is fully stopped and the occupant is outside the vehicle; transforming while under way is prohibited. Standard procedure: the user exits and stands outside the vehicle, triggers the transformation command, and Muule completes deployment automatically (approximately 3 seconds); only once the user has boarded and closed the door may the vehicle enter a traffic lane. On entering an expressway, transformation is completed in the curbside transformation zone ahead of the entrance, followed in sequence by the inspection zone and the battery-swap zone.

| Time | Event |
| --- | --- |
| T = 0 | Vehicle fully stopped; parking brake engages automatically |
| T + 0.5 s | Left and right auxiliary-wheel deployment arms unlock in sync and begin swinging downward |
| T + 1.5 s | Auxiliary wheels make ground contact; the body hinge unlocks and the body begins tilting back (approx. 45°) |
| T + 2.5 s | Body reaches the 45° locked position; auxiliary-wheel deployment arms lock mechanically; occupant seat automatically adjusts to the half-reclined posture |
| T + 3.0 s | System confirms the four-wheel form and all lock states; parking brake releases; driving is permitted |
| Total duration | Approximately 3 seconds (completed at a standstill; no moving-safety window is required) |

# **III. Weight Breakdown**

Relative to the prior design: the split mechanism is removed (approx. −5 kg) along with the pod's lowering rail (−4 kg), while the auxiliary-wheel assembly is added (+18 kg) along with the body-tilt hinge mechanism (+3 kg), for a net increase of approximately +12 kg. Unladen weight moves from 80 kg to approximately 92 kg.

| Component | Weight | Notes |
| --- | --- | --- |
| Main-wheel assembly ×2 (tire + hub + hub motor) | 20 kg | Ø 0.60 m × W 0.24 m; split mechanism removed, hub simplified |
| Auxiliary-wheel assembly ×2 (tire + hub + deployment arm + locking mechanism) | 18 kg | Ø 0.60 m × W 0.12 m; includes single-degree-of-freedom deployment arm and mechanical lock |
| Center-structure shell (carbon fiber) | 13 kg | Includes door, hinges, sealing |
| Body-tilt hinge and locking mechanism | 3 kg | Hinge shaft and locking pins for the body's 45° rearward tilt |
| Battery pack (solid-state, 5–7 kWh) | 12 kg | 500 Wh/kg; roughly 50 km of low-speed range |
| Power and control system | 10 kg | Electronic control, balance, UWB, thermal management, wiring harness |
| Track-width adjustment mechanism (titanium alloy) | 7 kg | Track width adjustable 0.90–1.10 m |
| Passenger-pod interior | 9 kg | Adjustable seat (upright ↔ half-reclined, linked), seatbelt, interior trim |
| **Unladen total** | **Approx. 92 kg** |  |
| **Operating weight at design load** | **Approx. 319 kg** | 92 kg unladen + 227 kg design load |
| **Operating weight at maximum load** | **Approx. 455 kg** | 92 kg unladen + 363 kg maximum load |

# **IV. Full Technical Parameters**

[Stability note] In the four-wheel form the center-of-gravity height is approximately 0.55 m, 0.10 m lower than in the two-wheel form (0.65 m). Even four-point support gives a rollover threshold angle of approximately 45°, higher than an ordinary car (approximately 36°). A Mandatory Autonomous-Driving Expressway corridor is dominated by straight sections and large-radius curves, keeping lateral acceleration well below the threshold, so high-speed stability is more than adequate.

| Parameter | Low-speed two-wheel form | High-speed four-wheel form |
| --- | --- | --- |
| Main-wheel diameter × width | Ø 0.60 m × W 0.24 m | Ø 0.60 m × W 0.24 m (unchanged) |
| Auxiliary-wheel diameter × width | — (folded and stowed) | Ø 0.60 m × W 0.12 m (deployed, ground contact) |
| Wheelbase (main → auxiliary wheel) | — | Approx. 0.90 m |
| Track width | 0.90–1.10 m (adjustable) | 0.90–1.10 m (unchanged) |
| Overall vehicle height | Approx. 1.05 m (upright) | Approx. 0.83 m (body tilted back 45°) |
| Overall vehicle length | Approx. 1.20 m | Approx. 1.65 m (including auxiliary-wheel overhang) |
| Overall vehicle width | Approx. 1.24 m | Approx. 1.24 m (unchanged) |
| Center-of-gravity height | Approx. 0.65 m | Approx. 0.55 m (after body tilts back) |
| Rollover threshold angle | — | Approx. 45° (higher than an ordinary car's 36°) |
| Occupant posture | Upright seated | Half-reclined (approx. 45° back), business-class-like |
| Top speed | 40 km/h | 160 km/h |
| Form-transition condition | — | Vehicle stationary (speed = 0); completes in approx. 3 s |
| Balancing method | Gyroscope + electronic control | Four-point support + road guidance |
| Manual-driving interface | Phone + glasses-kit panoramic view + joystick | Phone + glasses-kit panoramic view + joystick |
| Power source | Onboard battery | Onboard battery |
| Unladen weight | 92 kg | 92 kg |
| Design load | 227 kg | 227 kg |
| Maximum load | 363 kg | 363 kg |

# **V. Battery-Swap and Trip Management**

The in-motion ejector-belt swap design has been dropped. Battery-swap logic maps directly onto today's highway refueling logic:

① Entrance swap (standard flow): after completing transformation at the expressway entrance, the vehicle proceeds into the swap zone and takes on a fully charged battery (short trips) or a high-capacity battery (long, cross-cluster trips; roughly 2–3 times standard capacity). A high-capacity battery can cover an entire single expressway leg without an intermediate stop.

② Mid-route exit swap (when range runs short): the road system continuously computes remaining charge against the navigation target; once charge falls below a safety margin it prompts the user, in advance, to exit the expressway and swap at the exit or a rest stop before re-entering. Battery swapping is standard equipment at rest stops. Prompt threshold: if the vehicle is projected not to reach the next exit, the first prompt fires approximately 15 km ahead of that point.

③ Exit swap (closing out the trip): after leaving the expressway, the vehicle swaps back to a standard battery at the exit swap zone, with billing merged into the entrance charge and settled automatically — no action required from the user. ③ Automatic exit swap: the road system slows the vehicle on the exit ramp; once it drops to low speed the vehicle releases from system control, and the exit swap zone exchanges the battery used for the expressway run, with the charge merged into the entrance valuation and billed as one transaction. Magnetic-reluctance braking nodes are concentrated at the end of entrance acceleration lanes, at exit deceleration sections, and along emergency stopping bays; their function is to assist speed transitions and provide fault guidance, not to supply power — this node-based deployment costs far less to build than induction coils running the full length of the corridor.

# **VI. Battery Specification and Cost**

The onboard solid-state battery is 5–7 kWh, weighs approximately 12 kg, and delivers roughly 50 km of range in low-speed mode; in high-speed mode (160 km/h, energy use approximately 100 Wh/km) range is roughly 50–70 km. By 2072, solid-state batteries cost approximately $15–25/kWh (in 2025 dollar purchasing-power terms), or roughly $75–175 per unit, with a cycle life of approximately 2,000–5,000 cycles — under heavy use, a replacement is needed roughly every six months to a year and a half. This consumable cost is the fundamental reason the economic viability boundary of the battery-swap network is directly tied to logistics density and does not scale without limit.

# **VII. Operating-State Speed Parameters**

| State | Form | Speed ceiling / range |
| --- | --- | --- |
| Walking-pace follow | Two-wheel | 20 km/h |
| Urban autonomous driving (ordinary roads) | Four-wheel | Approx. 70 km/h |
| Urban autonomous driving (expressway-grade roads) | Four-wheel | Approx. 100 km/h |
| Full autonomous, high-speed | Four-wheel | Up to 160 km/h |
| Power-loss push mode | Two-wheel | Walking speed; the 92 kg unladen weight is pushable |

Two-wheel/four-wheel switching threshold: scenarios under 20 km/h (sidewalks, indoors) use the two-wheel form; entering any traffic lane (ordinary roads, expressway-grade roads, highways) always uses the four-wheel form.

# **VIII. Parking Footprint Parameters**

Unladen, Muule weighs 92 kg and cannot be carried indoors by hand the way a bicycle can, so it needs dedicated parking space. In the two-wheel form its footprint is approximately 0.6 m × 1.2 m; the same area accommodates 8–10 Muules, equivalent to a single car's parking space — the quantitative basis for the economics of converting parking infrastructure.

# **IX. Phone–Muule Interaction and Monitoring Granularity**

In walking-pace follow mode, Muule stays approximately 2 meters behind the user at all times, with position and status data synchronized in real time to the city management system — one of the highest-density sources of behavioral data in the provisioning monitoring system (it distinguishes specific behaviors such as walking, low-speed riding, and high-speed cruising, not merely location points).

# **X. Cargo-Pod Specifications**

The cargo pod is an independent module, fitted with two small wheels (approximately Ø 0.2 m) and a folding handle. A single cargo pod holds approximately 60–80 liters, with a maximum load of approximately 30–50 kg (within Muule's design-load margin); a front and a rear interface can each carry a pod at once, for a combined capacity of approximately 120–160 liters. In the four-wheel cargo configuration, the cargo pods integrate into the main pod's streamlined form, giving markedly lower aerodynamic drag at 160 km/h than a segmented, trailer-hitched configuration.

# **XI. High-Speed-Rail Vehicle-Carriage Specifications**

The vehicle-passage carriage is approximately 3.3 m wide, wide enough for two Muules abreast or a single, more loosely spaced row, with a walking aisle down the middle. The carriage's power-supply interface matches the power of a home slow charger, sized to deliver a full charge over the duration of a single high-speed-rail journey.
