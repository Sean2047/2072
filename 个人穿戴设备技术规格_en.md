# **Technical Appendix: Personal Wearable Device Specifications**

*This appendix expands on the technical detail behind §3.11, "The Personal Wearable and Carry-On Device System," of the* 2072 *worldbuilding document — for reference in drafting.*

## **I. Phone Module**

Carries a basic battery of its own, capacity approximately 1,000–1,500 mAh, sufficient for roughly one to two hours of everyday use — used chiefly as a buffer and for emergencies, with the primary source of power being the magnetically attached battery module. The folding-screen form has matured, and the body is extremely thin.

## **II. Battery Module**

Magnetically attached to the back of the phone, removable at any time. Retinal projection draws far more power than an ordinary screen display, and the glasses themselves carry no battery — power is drawn through a wired interface from the phone at one's side. The cable connecting phone and glasses carries two loads at once: data (video stream and sensor signals) and power (the sustained current the glasses require). The battery module moves the source of this current from the phone's internal battery to an external module, and it also carries an added heat-dissipation layer, handling thermal load during intensive computation.

## **III. Glasses Module**

**Retinal-projection engine.** An array of extremely miniaturized laser projectors casts the image directly onto the retina rather than onto a lens, covering the full field of view with no visible frame, so that the virtual layer and the real scene merge completely at the level of perception. Resolution exceeds the natural perceptual limit of the human eye; focal length adjusts in real time to the user's current point of gaze; extended use is no more fatiguing than viewing the world with the naked eye.

**Gaze tracking and input.** Sensors on the inner rim of the eye socket track gaze direction at millisecond precision: a fixation held longer than about a second registers as a "selection," a rapid blink as a "confirmation." Combined with temple-mounted electromyographic sensors (a light bite → confirm, a frown → back), this forms an interaction system that needs almost no hand movement.

**The engineering case for a wired connection.** Connection to the phone uses a dedicated high-speed wired interface; wired is a design choice, not a step backward, for two reasons. The first is latency: retinal projection is extremely sensitive to transmission delay — beyond roughly 20 milliseconds it induces dizziness — and wireless transmission carries unpredictable sources of delay even at short range, from protocol handshaking to interference jitter; wired is the only reliable way to eliminate this class of random latency. The second is power: the glasses themselves carry no battery, since a battery would add significant weight and crowd the frame's design space, preventing the glasses from matching the weight (roughly 40 grams) and appearance of ordinary eyewear. The wired interface carries both data and power at once, with the glasses' entire operating load continuously supplied from the phone side (typically the battery module).

**Spatial-sensing array.** Depth sensors and cameras on the front of the frame build a real-time three-dimensional map of the surroundings, letting the augmented-reality layer attach precisely to the surfaces of physical objects. Object recognition, facial recognition (with user authorization), gesture recognition, and adaptation to ambient light are all based on this real-time 3D model.

**Division of compute.** The glasses themselves are not a center of compute — they are an external display and sensing terminal for the phone. Heavy computation is transmitted in real time over the wired interface for the phone to process, with the phone further offloading to network edge nodes when needed; the glasses retain only interface rendering and sensor pre-processing. This division of labor keeps the glasses' weight at roughly 40 grams, comparable to ordinary glasses today, producing no added fatigue when worn all day.

## **IV. Ring Module**

Worn on the index finger, wirelessly connected to the phone. A combination of inertial and electromyographic sensors recognizes actions such as bending, pinching, and swiping the finger. The basic gesture logic — an upward swipe of the index finger scrolls, a pinch selects, a closed fist dismisses — is already standardized by 2072, with the gesture language shared across devices from different brands. A miniature vibration motor supplies tactile feedback, replacing the physical sensation of a touchscreen.

## **V. Layers of Use by Scenario (Glasses-Module Display Modes)**

Low-intensity mode (walking, commuting, social settings): a semi-transparent information overlay, prioritizing navigation cues, calendar reminders, and contact recognition. Medium-intensity mode (work, meetings): a virtual workspace with adjustable immersion, expanding an A4-sized information space into a multi-screen work environment wrapping the field of view. High-intensity mode (networked collaboration, use inside a Muule): a full immersive layer compatible with the Simulation Pod system, but without force feedback — a portable complement to the Simulation Pod, not a replacement for it.
