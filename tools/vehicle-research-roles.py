"""Simulation, paper design, and unpowered mockup roles for future electric vehicles."""

MOTORS_GROUP = "Motors, robotics and space"
MOTORS_ROUTE = "atom-motors"
COMPONENTS = "https://afdc.energy.gov/vehicles/how-do-all-electric-cars-work.html"
DRIVE_SYSTEMS = "https://www.energy.gov/cmei/vehicles/advanced-motors-and-power-systems"
TESTING = "https://www.nhtsa.gov/automated-vehicles-safety/published-reports-and-documents"
CYBER_SAFETY = "https://www.nhtsa.gov/crash-avoidance/automotive-cybersecurity"
SCOPE = "Civilian research only. Work with paper models, unpowered mockups, or offline simulations and synthetic data. No energized equipment, vehicle connections or modifications, hardware actuation, road testing, certification, or public-road readiness claims."

# title, description, starter, concept, exercise, artifact, public source, original diagram motif
_SPECS = [
    (
        "EV battery and BMS researcher",
        "Study how a future battery management system (BMS) would observe battery health, temperature and charge without handling a real battery.",
        "In a spreadsheet, compare two invented battery log traces and write down what an absent reading makes impossible to conclude.",
        "Distinguish the traction pack, thermal system and the monitoring needed to track battery state.",
        "Compare fictional temperature and charge trends that differ only in data completeness. Record assumptions rather than suggesting real operating thresholds.",
        "Share a synthetic trace and a monitoring evidence checklist for qualified review.", COMPONENTS, "battery-study",
    ),
    (
        "EV motor and power electronics researcher",
        "Compare motor, inverter and controller roles for a conceptual electric drivetrain. Keep analysis to abstract power-flow models.",
        "Draw a block diagram for energy flow from the traction battery through the inverter and motor. Label which assumptions need external evidence.",
        "Read how an electric drive system separates motor, power electronics, and controls.",
        "Compare two fictional efficiency curves in a spreadsheet. Document which values are assumptions and which would need evidence.",
        "Share a block diagram and comparison table, without a circuit design or build instructions.", DRIVE_SYSTEMS, "motor-study",
    ),
    (
        "Vehicle chassis, brakes and steering researcher",
        "Review chassis layout, braking and steering requirements using drawings and nonfunctional models.",
        "Annotate a fictional vehicle layout with packaging constraints and questions about how braking and steering functions would be verified.",
        "Read a public safety assessment and distinguish controllability, mounting space, service access and independent review.",
        "Compare two paper layouts for service access and interference. Log what the layout cannot establish about stopping or handling.",
        "Share drawings and a requirements-to-evidence table. It is not a design release.", TESTING, "chassis-study",
    ),
    (
        "Vehicle embedded systems and networks researcher",
        "Sketch how fictional vehicle modules exchange status and detect stale information in an offline model. No connection to a real vehicle or network.",
        "Draw two fictional modules and assign each an invented status field, an owner, and a description of what an unknown status means.",
        "Distinguish a component interface from the message timing and diagnostics needed to understand it.",
        "Use an in-memory toy model to compare an on-time status with a delayed or missing one. Do not use production protocols or equipment.",
        "Share an interface contract and a sample timing log with clear assumptions and review questions.", TESTING, "network-study",
    ),
    (
        "Vehicle sensors and calibration researcher",
        "Study camera, radar and lidar measurement limits and calibration evidence with synthetic comparisons only.",
        "On paper, compare three fictional sensor observations of the same object. Mark disagreements in distance, visibility and time.",
        "Learn why range, visibility and timestamp assumptions differ among cameras, radar and lidar.",
        "Compare two synthetic scenes, one with an obscured view. Sketch how to record calibration uncertainty without adjusting a real sensor.",
        "Share a measurement comparison and a calibration evidence checklist. Do not treat the result as a calibration procedure.", TESTING, "sensor-study",
    ),
    (
        "Vehicle perception and sensor fusion researcher",
        "Assess object perception and the limits of combining fictional sensor observations in offline replay.",
        "Review a toy timeline where camera and range observations disagree. Mark the interval during which the object is uncertain.",
        "Distinguish an individual observation, its confidence and the combined assessment of a scene.",
        "Score missed observations and false detections against the known answers in a synthetic dataset. Compare the results when one input is omitted.",
        "Share a labeled replay, uncertainty annotations, and examples where combining inputs did not help.", TESTING, "fusion-study",
    ),
    (
        "Vehicle localization and mapping researcher",
        "Explore how a fictional vehicle estimates its location on a model map. Do not collect real location records.",
        "Sketch a toy road map with five landmarks. Mark two sections where the same observations could imply different positions.",
        "Learn why map freshness, sensor uncertainty and repeated landmarks affect a position estimate.",
        "Overlay two invented paths over a paper map, with an uncertainty band for each, and mark where the estimate stops being credible.",
        "Share an annotated map and a note on assumptions, missing landmarks and ambiguous paths.", TESTING, "map-study",
    ),
    (
        "Vehicle planning and control researcher",
        "Compare proposed motion plans on a tabletop or in a local simulator. Do not produce commands for real actuators.",
        "Draw two hypothetical paths through a fictional low-speed scene and explain why one should be rejected under explicit toy constraints.",
        "Distinguish a proposed path, a simulated result and the evidence needed before making a safety claim.",
        "Compare two offline model runs against the same fictional constraints, then mark one condition where both leave too much uncertainty.",
        "Share a scenario sheet and candidate comparisons for review, not deployable control code.", TESTING, "planning-study",
    ),
    (
        "Vehicle simulation and QA researcher",
        "Design repeatable offline test cases for an electric vehicle concept and record where failures repeat or evidence is missing.",
        "Write one scenario card: environment, inputs, expected observations, pass condition, and what the case cannot test.",
        "Learn how scenario-based testing separates environment, expectations and reproducible evidence.",
        "Run the same synthetic case with fixed inputs in a local model twice. Vary only one factor and document any change in results.",
        "Share a versioned scenario matrix, failure summaries, and gaps reserved for qualified independent review.", TESTING, "validation-study",
    ),
    (
        "Vehicle functional safety and human factors researcher",
        "Study safety assumptions and clear driver-facing messages through writeups and nonfunctional screens only.",
        "Sketch a nonfunctional dashboard state for a fictional system that can no longer judge its environment. Ask what a person would understand from the message.",
        "Read the agency’s human-factors design and functional safety reports. Separate alert comprehension from evidence about correct system behavior.",
        "Compare two tabletop message designs for legibility, plain language and clear system status. Do not test with anyone operating a vehicle.",
        "Share a risk register and usability notes while flagging questions for qualified safety and human factors reviewers.", TESTING, "interface-study",
    ),
    (
        "EV manufacturing and quality researcher",
        "Plan documentation and traceability for hypothetical future manufacturing. No fabrication, energized assembly or production processes are authorized.",
        "Create a fictional component tracking sheet with a part revision, inspection status and what must be reviewed before accepting a change.",
        "Distinguish design revision, inspection evidence, and component traceability.",
        "Follow a paper mockup through three fictional checkpoints. Identify which record would help someone understand a rejected part.",
        "Share an example build record and quality review questions. Existing EV service volunteers cover repairability and service planning.", COMPONENTS, "production-study",
    ),
    (
        "Vehicle defensive cybersecurity researcher",
        "Review privacy, secure-update governance and defensive documentation for a fictional vehicle. No probing or exploit testing.",
        "Draw a fictional diagram of which teams own release decisions, update records and safety reviews. Mark where permissions should be limited.",
        "Read public vehicle cybersecurity guidance on controlled updates, access boundaries and documentation.",
        "Review a synthetic software inventory for missing owners, versions and review records. Do not assess or reproduce vulnerabilities in real systems.",
        "Share a defensive review checklist covering ownership, signed-update evidence and safe recovery review. Do not collect credentials or share attack methods.", CYBER_SAFETY, "defensive-study",
    ),
]

ROLES = [
    (MOTORS_GROUP, title, MOTORS_ROUTE, SCOPE, description, first_task, (concept, exercise, artifact, source), motif)
    for title, description, first_task, concept, exercise, artifact, source, motif in _SPECS
]
