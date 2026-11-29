# Titles and codes are BLS facts; display names, examples and Glimmer mapping are Jobley editorial.
FAMILIES = [
    ("11", "Management", "leadership-operations", "Coordinate volunteers, facilitate planning, or make a project checklist."),
    ("13", "Business and finance", "leadership-operations", "Create budget templates, document purchasing workflows, or compare approaches to nonprofit operations."),
    ("15", "Computing and math", "software", "Improve open-source tools, test accessibility, or help explain data methods."),
    ("17", "Architecture and engineering", "data-centers-trades", "Sketch concept options, document assumptions, or help design a planning checklist."),
    ("19", "Science and research", "ai-data", "Summarize published research, document open data, or help design evaluation plans."),
    ("21", "Community and social services", "community", "Map publicly available resources, improve outreach materials, or organize peer support."),
    ("23", "Legal", "leadership-operations", "Organize public references or draft a plain-language list of questions for qualified advisers."),
    ("25", "Education and libraries", "community", "Write learning guides, plan workshops, or organize public learning resources."),
    ("27", "Arts, design, sports and media", "design-media", "Create accessible design assets, help with captions, or plan community activities."),
    ("29", "Healthcare practitioners and technicians", "health-veterinary", "Improve general education materials or help plan how to share public health resources."),
    ("31", "Healthcare support", "health-veterinary", "Help with inclusive resource directories, accessible materials, or general coordination."),
    ("33", "Protective services and preparedness", "community", "Contribute to non-enforcement safety education or accessibility-minded emergency planning. No enforcement, weapons, or response duties."),
    ("35", "Food preparation and service", "kitchens-food", "Document kitchen workflows, plan menus, or contribute general food-safety education."),
    ("37", "Building and grounds maintenance", "data-centers-trades", "Prepare maintenance checklists, suggest accessibility improvements, or plan grounds upkeep."),
    ("39", "Personal care and services", "community", "Explain accessibility needs, help design welcoming activities, or write peer guidance."),
    ("41", "Sales and related work", "leadership-operations", "Make donation FAQs easier to understand or help organize outreach and inventory materials."),
    ("43", "Office and administrative support", "leadership-operations", "Write process guides, organize shared files, or create coordination templates."),
    ("45", "Farming, fishing and forestry", "farming", "Share growing knowledge, plan food sourcing, or document environmental considerations."),
    ("47", "Construction and extraction", "data-centers-trades", "Review site requirements, prepare trade education materials, or help with non-operational safety planning."),
    ("49", "Installation, maintenance and repair", "data-centers-trades", "Document maintenance steps, share training concepts, or help plan equipment handoffs."),
    ("51", "Production and manufacturing", "chips-manufacturing", "Draft process documentation, outline quality checks, or compare manufacturing workflows."),
    ("53", "Transportation and material moving", "delivery-driving", "Plan delivery routes, share accessibility considerations, or improve dispatch checklists."),
]

# Match a few scopes that have a more relevant Glimmer community than their broader family.
ROUTES = [
    (r"\b(data scientist|statistician|mathematician|operations research|survey researchers)", "ai-data"),
    (r"\b(film|video|camera operators|television|audio and video|broadcast|producers and directors)", "film-tv-production"),
    (r"\b(chip|semiconductor|computer hardware|microelectronic)", "chips-manufacturing"),
    (r"\b(aerospace|robotic|astronomer)", "robotics-space"),
    (r"\b(automotive service|motor vehicle electronic|automotive body|motorboat mechanic|automotive glass|motorcycle mechanic)", "motors"),
]

ALIASES = {
    "15-1252": "developer coder programmer frontend backend web engineer",
    "15-2051": "AI machine learning scientist ML analytics",
    "25-2021": "primary school teacher educator",
    "25-2031": "high school teacher educator",
    "29-1141": "RN nurse nursing",
    "29-1131": "vet animal doctor veterinary",
    "29-1021": "dentist dental",
    "35-1011": "chef cook head chef",
    "45-2092": "farmer growers farm worker agriculture",
    "53-3032": "driver trucker lorry driver delivery",
    "53-3033": "delivery courier van driver",
    "47-2111": "electrician electrical trades",
    "47-2152": "plumber plumbing",
    "49-3023": "mechanic auto technician",
    "43-3031": "bookkeeper bookkeeping accounts",
    "27-1024": "graphic designer visual design",
}
