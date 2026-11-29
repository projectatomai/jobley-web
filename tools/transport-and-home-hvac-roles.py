"""Public-source modeling roles; do not interact with operating equipment."""

HVAC_CATEGORY = "Home HVAC"
HVAC_ROUTE = "atom-home-hvac"
HVAC_SCOPE = "Home HVAC education and research only. Work with fictional homes and sample data. No installation or commissioning of real equipment, electrical work, refrigerant handling or live diagnostics. Qualified contractors are needed for actual systems."

ROLES = [
    (
        "Electric semi-trucks", "Electric semi-truck route and charging researcher",
        "atom-electric-semi-trucks",
        "Civilian desk research only. Use fictional routes and spreadsheet models. No vehicle operation, energized charging equipment, installations or route-readiness claims.",
        "Compare potential use cases for electric semi-trucks by documenting where fleet duty cycles, charging windows and depot constraints may limit a concept.",
        "Make a fictional route table with day mileage, payload category and time at the depot. Highlight the assumptions that most affect the comparison.",
        (
            "Read the published depot study to understand why heavy-duty vehicle dwell times and routes matter to charging demand.",
            "Compare invented energy use and schedule assumptions for two fictional routes, changing only one variable at a time. Do not specify an actual charger or site design.",
            "Share an assumptions table, scenario comparison and open questions for qualified fleet and utility reviewers.",
            "https://www.nrel.gov/docs/fy24osti/88241.pdf",
        ),
        "semi-route-study",
    ),
    (
        "Electric aircraft propulsion", "Electric aircraft propulsion feasibility researcher",
        "atom-electric-aircraft-propulsion",
        "Civilian spreadsheet and literature research only. No energized systems, propeller operation, hardware modifications, ground runs, flight tests or airworthiness claims.",
        "Compare published electrified aircraft concepts and identify the assumptions that would need review before a concept could be considered feasible.",
        "List three fictionalized mission constraints and use them to organize a comparison of two concept architectures. Separate public research findings from invented example data.",
        (
            "Read NASA’s architecture overview and distinguish energy source, power conversion, propulsion and aircraft integration.",
            "Build a comparison table using invented values to examine sensitivities to mass, assumed energy demand and cooling. Do not size equipment or assess whether a real aircraft can fly.",
            "Share the comparison, literature references, sensitivity notes and questions for qualified aerospace reviewers.",
            "https://www.nasa.gov/eap-aircraft-concepts/aircraft-configurations/",
        ),
        "aircraft-study",
    ),
    (
        HVAC_CATEGORY, "Home HVAC load and duct design researcher", HVAC_ROUTE, HVAC_SCOPE,
        "Compare home heating and cooling demands by looking at envelope conditions and air distribution in fictional floor plans. Do not produce a design for a real building.",
        "Sketch a sample home and mark which windows, rooms, and return-air assumptions need confirmation before any sizing decisions.",
        (
            "Read about the building envelope, air leakage and heat loss as related pieces of the same home system.",
            "Compare two fictional floor plans and mark how changes in insulation and layout could change comfort assumptions. Do not specify equipment, ducts, or on-site work.",
            "Share annotated drawings and a load-data checklist for a qualified designer.",
            "https://www.energy.gov/cmei/scep/wap/whole-house-weatherization",
        ),
        "home-load-study",
    ),
    (
        HVAC_CATEGORY, "Home heat pump performance and controls researcher", HVAC_ROUTE, HVAC_SCOPE,
        "Compare public heat pump performance concepts and mock up clear thermostat status messages using fictional weather and load data.",
        "Make a synthetic day-by-day table of outdoor conditions, assumed demand, and missing measurements. Highlight the values that prevent a performance comparison.",
        (
            "Read the public consumer overview and distinguish listed capacity and efficiency from performance in a specific home and climate.",
            "Compare two illustrated control screens for clarity during invented changes in weather or demand. Do not adjust a real thermostat or produce live control logic.",
            "Share a synthetic comparison with an annotated display and questions for qualified designers.",
            "https://www.energystar.gov/products/energy_star_home_upgrade/clean_heating_cooling",
        ),
        "heat-pump-study",
    ),
    (
        HVAC_CATEGORY, "Home ventilation and indoor air quality researcher", HVAC_ROUTE, HVAC_SCOPE,
        "Review whole-home ventilation options and make a plain-language comparison of fresh-air goals, uncertainties and maintenance questions.",
        "On a fictional drawing, mark occupied areas, potential pollutant sources and questions about indoor and outdoor conditions. Do not collect private household information.",
        (
            "Use the public primer to distinguish whole-house ventilation approaches and source control from filtration.",
            "Compare two fictional approaches on paper. Record humidity, maintenance and outdoor-air assumptions without specifying airflow targets for a real home.",
            "Share a simple comparison and a list of questions an occupant could bring to a qualified ventilation professional.",
            "https://bsesc.energy.gov/energy-basics/hvac-whole-house-ventilation-0",
        ),
        "ventilation-study",
    ),
    (
        HVAC_CATEGORY, "Home HVAC installation, service and commissioning researcher", HVAC_ROUTE, HVAC_SCOPE,
        "Review what evidence qualified contractors document when handing off or servicing a system, using mock records and public quality guidance.",
        "Draft a fictional handover checklist with equipment identity, design assumptions and pages where a qualified installer would record results.",
        (
            "Read the public overview of installation quality and distinguish design review, contractor measurements and the homeowner handoff.",
            "Compare two fictional service records to see which leaves questions unanswered. Do not operate equipment, open panels or take measurements.",
            "Share a document checklist, a homeowner handoff template and a list of steps that require a qualified contractor.",
            "https://www.energystar.gov/saveathome/heating-cooling/hvac-quality-installation",
        ),
        "hvac-commissioning-study",
    ),
]
