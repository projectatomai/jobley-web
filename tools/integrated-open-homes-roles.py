"""Desk-only interdisciplinary research roles for Integrated Open Homes."""

CATEGORY = "Integrated Open Homes"
ROUTE = "atom-integrated-open-homes"
SCOPE = (
    "Research concepts only. Use fictional drawings, sample data and offline simulations. "
    "Do not build, install, energize or commission real systems. "
    "No construction, compliance, certification, price or availability claims."
)
DESIGN = "https://bsesc.energy.gov/energy-basics/how-design-performance"

BRIEFS = [
    (
        "Home architecture and maintainability researcher", "home-maintainability",
        "Create shared concept layouts that make inspection, repair and part replacement possible without dismantling unrelated systems.",
        "Draw an imaginary floor plan and trace how a bulky appliance would be removed while keeping normal circulation clear.",
        "Read how a whole-house design approach brings designers and trades together early.",
        "Compare two fictional service-core arrangements for replacement access, maintenance disruption and impact on adjacent rooms.",
        "Share annotated plans and an interface log listing the design assumptions each trade must confirm.", DESIGN,
    ),
    (
        "Home building envelope and durability researcher", "home-envelope",
        "Study how roof, walls, windows and floors work together across contrasting climates, distinct from the solar tile product work.",
        "Color-code conceptual heat, air, bulk water and vapor paths on a non-buildable wall and roof sketch.",
        "Read the public building-science guidance for whole-home weatherization.",
        "Compare hypothetical summer and winter conditions and flag places where moisture or air leakage assumptions change. Do not detail a buildable assembly.",
        "Share a climate matrix, annotated section and evidence questions for qualified enclosure specialists.",
        "https://www.energy.gov/cmei/scep/wap/whole-house-weatherization",
    ),
    (
        "Home renewable energy and storage integration researcher", "home-energy-storage",
        "Compare generation, storage, demand and resilience together rather than designing an individual roof tile or battery.",
        "Build a fictional hourly load and solar generation table and label the essential loads separately from optional ones.",
        "Read why electricity storage and solar generation serve different purposes in a home energy concept.",
        "Model sunny and cloudy days with invented inputs to see when demand and generation diverge. Do not size or wire real hardware.",
        "Share the simulated scenarios and list unverified constraints for electrical and utility reviewers.",
        "https://www.energy.gov/cmei/systems/solar-integration-solar-energy-and-storage-basics",
    ),
    (
        "Home electronics and appliance efficiency researcher", "home-appliance-loads",
        "Map appliance and electronics loads at household scale, noting standby energy, repairability and offline usability.",
        "Create a fictional appliance ledger with operating and standby demand and the assumptions behind each number.",
        "Use the public guide to identify common household lighting and appliance efficiency considerations.",
        "Compare invented daily routines with and without a change to standby or run time; note where usability or repair may be affected.",
        "Share a sample load inventory and a plain-language tradeoff table, without ranking or endorsing brands.",
        "https://www.energystar.gov/newhomes/features-benefits/lighting-appliances",
    ),
    (
        "Home water and plumbing integration researcher", "home-water-paths",
        "Compare household water use, fixture access and leak response without designing a real potable system.",
        "Draw separate concept paths for supply, drainage and hot water, marking where a future designer would verify assumptions.",
        "Read the water-efficiency guidance for new homes and distinguish fixture performance from whole-home measures.",
        "Model two fictional floor plans with different hot-water travel assumptions and mock up a leak alert. Do not specify piping or treatment.",
        "Share the diagram, fictional comparisons and questions for licensed plumbing and water-quality reviewers.",
        "https://www.epa.gov/watersense/homes-technical-reference-manual",
    ),
    (
        "Home shared duct coordination and commissioning researcher", "home-duct-handoff",
        "Document handoffs among architecture, enclosure and HVAC around duct routes and access. Leave equipment selection and real commissioning to qualified teams.",
        "Overlay hypothetical duct zones, service access and structural zones, then flag two drawing conflicts for review.",
        "Read the public installation quality overview to distinguish design documents from measurements a qualified installer takes.",
        "Run an imaginary handoff with sample drawings and check which team owns the ventilation, enclosure and access questions.",
        "Share a responsibility matrix and mock evidence checklist. Do not assume any systems can safely share air paths.",
        "https://www.energystar.gov/saveathome/heating-cooling/hvac-quality-installation",
    ),
    (
        "Home inclusive design and accessibility researcher", "home-access",
        "Improve everyday use of entrances, kitchens, bathrooms and controls using sample layouts and varied access needs.",
        "Trace an everyday route through a fictional home for three personas with different movement, vision or reach needs.",
        "Read the residential design discussion in HUD’s public guidance for covered multifamily dwellings as a reference, not as universal law.",
        "Compare two paper layouts and recorded barriers such as thresholds, reach, confusing labels and lighting transitions.",
        "Share an annotated route study, an accessible controls sketch and questions for users and local accessibility specialists.",
        "https://www.hud.gov/sites/default/files/FHEO/documents/ACCESSIBILITY-DESIGN-AND-CONSTRUCTION-Joint-Statement-HUD-and-DOJ-Rescission-Statute-of-Limitations.pdf",
    ),
    (
        "Home lifecycle affordability and local construction researcher", "home-lifecycle",
        "Compare upfront and lifetime costs and record where locally available materials, trades and service capacity can change outcomes.",
        "Build a fictional cost sheet with materials, labor, utilities, maintenance and replacement listed separately.",
        "Read the public lifecycle cost guide and separate upfront expense from later operation, maintenance and replacement.",
        "Compare two made-up regions with different supply and labor assumptions. Flag substitutions needing separate safety and performance evidence.",
        "Share the model, assumptions and a local adaptation checklist without quoting prices or promising construction.",
        "https://www.nist.gov/publications/building-life-cycle-cost-blcc-user-guide",
    ),
]

ROLES = [
    (CATEGORY, title, ROUTE, SCOPE, summary, first_task, (reading, practice, deliverable, source), art)
    for title, art, summary, first_task, reading, practice, deliverable, source in BRIEFS
]
