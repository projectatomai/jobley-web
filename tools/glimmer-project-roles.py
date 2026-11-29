"""Workstream-specific starter projects for the Jobley community board."""

from pathlib import Path
from runpy import run_path

# group, role, Glimmer route, scope, description, first task, curriculum, illustration
ROLES = [
    (
        "Motors, robotics and space", "Vehicle autonomy safety researcher",
        "atom-motors",
        "Civilian simulation and offline replay only. Use synthetic or authorized, de-identified recordings. No vehicle control, hardware modification, or road testing. Simulation does not establish road readiness.",
        "Help evaluate a future electric vehicle autonomy concept using simulated camera, radar and distance-sensor data. Document how perception fails and what evidence a qualified reviewer would need. This is simulation-only work, not a deployment or safety claim.",
        "Use a fictional intersection on paper or in a local simulator. Compare a normal synthetic camera clip with a missing or obscured view, plus mock radar and distance-sensor readings. Write down which observations are uncertain and where the evaluation cannot reach a conclusion.",
        (
            "Read the published test-scenario framework to understand how to define scope, expected observations, repeatable inputs and safety evidence. Keep the work offline.",
            "Replay synthetic recordings with no connection to a vehicle. Record false detections, missed observations, and conditions where sensors disagree. Keep any recordings anonymous and authorized.",
            "Share a scenario matrix, a failure log, and examples of missing evidence for an independent reviewer. Label all outcomes as simulation results only.",
            "https://www.nhtsa.gov/automated-vehicles-safety/published-reports-and-documents",
        ),
        "autonomy-perception",
    ),
    (
        "Nanotechnology", "Nanotechnology evidence researcher",
        "atom-nanotechnology",
        "Civilian public-source research and education only. Use published results or fictional data. No material fabrication, handling, product testing or field deployment.",
        "Help explain how public studies measure nanoscale features in civilian materials. Separate what a study measured from what its authors infer about optical properties or material performance.",
        "Choose a public paper or agency report on nanoscale features in optical materials. Log the quantity, units, measurement method, uncertainty and the claim it actually supports.",
        (
            "Use the national nanotechnology primer to learn how size and structure can affect materials. Distinguish a feature’s dimension from a claim about material performance.",
            "On paper or in a spreadsheet, use a fictional dataset to compare measurements with different units and uncertainties. Mark results that are too close to tell apart.",
            "Share an annotated evidence table with links and a brief explanation of what each measurement can and cannot support.",
            "https://www.nano.gov/about-nanotechnology/",
        ),
        "nanoscale-grid",
    ),
    (
        "Quantum computing", "Quantum computing simulator researcher",
        "atom-quantum-computing",
        "Civilian education and local simulation only. No hardware access, cloud account, cryptographic attacks or claims of practical speedup.",
        "Build and document tiny quantum-circuit exercises that beginners can reproduce locally, with a clear explanation of their expected outcomes and limits.",
        "Sketch a one-qubit circuit that starts at zero, applies an X gate and measures. Predict the result before comparing it with a local simulator or pencil-and-paper model.",
        (
            "Learn the basic distinctions among a qubit state, a gate, a measurement and a classical output. Start with a software model rather than hardware.",
            "Compare the X-gate circuit with a Hadamard-gate circuit starting at zero. Predict the outcomes, then compare ideal probabilities with a small sample of simulated measurements.",
            "Share annotated circuits, expected results, your simulator settings or hand calculations, and a note on why this exercise says nothing about real-world speedup.",
            "https://quantum.cloud.ibm.com/learning/courses/basics-of-quantum-information/quantum-circuits/introduction",
        ),
        "quantum-circuit",
    ),
    (
        "14-inch laptop", "14-inch laptop repairability researcher",
        "atom-build-14-inch-laptop",
        "Concept research only for one 14-inch Linux thin client. Wi-Fi and 5G are design targets; 6G is future research, not a launch feature. No device is available.",
        "Help design a repairable 14-inch Linux thin client that prioritizes battery runtime and a modest, low-cost processor. It should connect securely to your desktop for demanding work.",
        "Sketch one 14-inch concept. Mark how to access the battery and draw a fictional workflow that switches from local work to a secure connection to the user’s desktop.",
        (
            "Learn how replaceable parts and clear service instructions support repair, and how a thin client divides work between a portable device and a desktop.",
            "Use a paper mockup to compare battery-runtime assumptions and how a session behaves when switching between Wi-Fi and 5G or losing its connection. Use fictional accounts and no live remote access.",
            "Share an annotated layout, a battery-runtime test plan, and questions for qualified security review on authentication and reconnecting.",
            "https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions",
        ),
        "laptop",
    ),
    (
        "Linux desktop computers", "Linux desktop accessibility and QA",
        "atom-build-linux-desktop",
        "Virtual-machine desktop research only. No installer or hardware is being distributed here.",
        "Help make a Linux desktop for desktop computers easier to set up, navigate, and recover when something goes wrong.",
        "Try a keyboard-only setup and file search in a disposable virtual machine with sample files. Note what worked and where focus got lost.",
        (
            "Practice keyboard navigation, readable defaults, and screen-reader setup in a disposable virtual machine.",
            "Repeat a basic file task at larger text sizes. Record expected behavior, actual behavior, and exact test conditions.",
            "Share an accessibility test matrix with one reproducible obstacle and a suggested improvement.",
            "https://help.gnome.org/gnome-help/a11y.html",
        ),
        "desktop",
    ),
    (
        "Dual-screen foldable phone", "Dual-screen foldable interaction designer",
        "atom-build-flip-phone",  # Keep the existing Glimmer community URI.
        "Design research only. This is a book-style phone concept with two full-size screens, not a product announcement.",
        "Design how everyday tasks move across two full-size screens on a book-style foldable phone, from reading to side-by-side work.",
        "Draw a reading and note-taking flow with one screen active and with both screens open. Mark the seam and where focus should return.",
        (
            "Learn how folded and open postures affect layout, controls, reading order, and continuity.",
            "Try a clickable mockup with fictional content. Verify that changing posture keeps the same document, reading position and focus.",
            "Share two annotated layouts, a list of posture changes, and one unresolved accessibility question.",
            "https://developer.android.com/develop/ui/compose/layouts/adaptive/foldables/learn-about-foldables",
        ),
        "foldable",
    ),
    (
        "Open home hardware", "Open home hardware repairability researcher",
        "atom-open-home-hardware",
        "Open design research only. No live power, plumbing or pressurized equipment. This is not an installation service.",
        "Help compare open, repairable designs for household appliances and fixtures. Keep filtration and water softening as separate projects.",
        "Sketch a cardboard model for reaching a replaceable part in a compact washer. Record which tools and fasteners a qualified tester would need.",
        (
            "Look at access to parts, interchangeable fasteners, documentation, and whether components can be separated for repair.",
            "Compare two paper enclosure concepts by part count, reversibility, accessibility, and parts availability. Do not plug in or modify an appliance.",
            "Share an annotated parts-access sketch and a source log so another team can review the design.",
            "https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions",
        ),
        "hardware",
    ),
    (
        "Nuclear disarmament", "Nuclear disarmament policy researcher",
        "atom-nuclear-disarmament",
        "Public policy and humanitarian research only. No weapons design or technical material.",
        "Help make public information about nuclear disarmament, treaty commitments, and how to reach elected representatives or other public officials easier to find.",
        "Make a dated source table for two jurisdictions using official treaty records. Distinguish signature from ratification and mark any gaps.",
        (
            "Learn the public differences between treaty adoption, signature, ratification, and entry into force.",
            "Draft a neutral question residents can ask their representatives about their stated position and reasons. Link only published official contact channels.",
            "Share a one-page treaty and contact guide with a source, verification date and scope for every entry.",
            "https://www.un.org/en/peaceandsecurity/what-nuclear-disarmament",
        ),
        "accord",
    ),
    (
        "Uncrewed submersible safety", "Uncrewed submersible safety reviewer",
        "atom-submersible-safety",
        "Public investigative review and tabletop exercises only. No occupied vehicles, fabrication, pressure testing or field deployment.",
        "Turn published accident findings into questions for independent reviewers of a future uncrewed research program.",
        "Select three findings from a public investigation and put them in a risk register. Separate established findings from assumptions.",
        (
            "Read how investigators separate evidence, probable cause, contributing factors, and recommendations.",
            "Walk through a fictional uncrewed mission interruption on paper; define who stops the exercise and when outside review is needed.",
            "Share a source-linked hazard register covering roles, stop criteria, and unanswered review questions, not build instructions.",
            "https://www.ntsb.gov/investigations/Pages/DCA23FM036.aspx",
        ),
        "submersible",
    ),
    (
        "Menopause evidence", "Menopause evidence reviewer",
        "atom-menopause-research",
        "Health education and public-source review only. No clinical services, trials, pharmaceutical development, or claims to reverse or prevent natural menopause.",
        "Help explain what public evidence says about the menopause transition, everyday support, and when to talk to a qualified clinician.",
        "Pick a public guideline about a menopause-related concern. Record who the guidance applies to, what it covers, and what it does not establish.",
        (
            "Distinguish natural menopause, perimenopause, and early or premature menopause using a public health primer.",
            "Compare two public sources about a fictional reader’s question. Separate practical support and outcomes from claims about changing the biological transition.",
            "Write a dated, source-linked explainer that reports uncertainty and avoids collecting personal health information or offering individual treatment advice.",
            "https://womenshealth.gov/menopause/menopause-basics",
        ),
        "evidence",
    ),
    (
        "Adoption and fostering", "Animal adoption and foster support",
        "atom-health-veterinary",
        "Design and education only. This is not a live listing or intake service. Shelters keep control of placement and application decisions.",
        "Help design a way for shelters and rescues to share dogs available for adoption or fostering and for people to find public listings near them.",
        "Mock up three fictional listings with city or region, current status, an update date, accessibility notes, and the shelter’s contact route. Never use a private foster-home address.",
        (
            "Learn how shelters, rescues, and foster networks support placement and why up-to-date listings and official contact routes matter.",
            "Try a fictional search by town, postal code, or region. Check results for duplicate listings, expired listings, and an accessible empty state.",
            "Share a map-free mockup and a short privacy checklist: use coarse seeker location, never expose foster or adopter addresses, and point inquiries to the shelter.",
            "https://www.aspca.org/adopt-pet/adoption-tips",
        ),
        "animal",
    ),
]

ROLES.extend(run_path(str(Path(__file__).with_name("vehicle-research-roles.py")))["ROLES"])
ROLES.extend(run_path(str(Path(__file__).with_name("transport-and-home-hvac-roles.py")))["ROLES"])
ROLES.extend(run_path(str(Path(__file__).with_name("integrated-open-homes-roles.py")))["ROLES"])
