"""All website content lives here. Edit text, products and prices in this one file."""

COMPANY = {
    "name": "VtrixOrbit Technologies",
    "tagline": "Consult • Implement • Integrate • Optimize",
    "sub": "Free your business from manual work through smart automation.",
    "email": "info.vtrixorbittechnologies@gmail.com",
    "phone": "+91 8140633796",
    "reach": "India",
}

SOCIAL = {
    "facebook": "https://www.facebook.com/share/1JqZ3Xqaj9/",
    "instagram": "https://www.instagram.com/vtrixorbittechnologies?utm_source=qr&knvt=aDh2NG9xODdjMzB1",
    "whatsapp": "https://wa.me/918140633796",
    "linkedin": "https://www.linkedin.com/in/vtrixorbit-technologies-b3134a418?utm_source=share_via&utm_content=profile&utm_medium=member_android",
}

PARTNERS = [
    {
        "name": "Aasaan ERP",
        "line": "Business ERP and enterprise solutions",
        "who": "SMEs, MSMEs, manufacturers, distributors, waste-management firms and growing enterprises.",
        "products": [
            {
                "name": "Aasaan ERP Enterprise",
                "title": "ERP for growing and established organisations",
                "text": "A complete ERP for complex operations: multiple locations, plants, supply chains and finance.",
                "caps": ["Finance and accounting", "CRM and sales", "Purchase and inventory", "Manufacturing, BOM and routing",
                         "Quality management", "HR and payroll", "GST and compliance", "Multi-company, multi-location"],
                "ideal": "Medium and large manufacturers, distributors, contractors and service firms.",
            },
            {
                "name": "Aasaan ERP Lite",
                "title": "Simple, affordable, cloud-based ERP",
                "text": "Everyday sales, purchase, stock and accounts in one place, for small and growing businesses.",
                "caps": ["CRM and lead capture", "Sales pipeline and follow-ups", "Quotations and invoicing", "Purchase and inventory",
                         "GST reports", "Task management", "Dashboards", "Mobile access"],
                "ideal": "SMEs and MSMEs in trading, services, IT, FMCG, pharma and finance.",
            },
            {
                "name": "AWM – Aasaan Waste Management",
                "title": "ERP built for waste, recycling and scrap",
                "text": "Digitises collection, transport, recycling, processing and disposal.",
                "caps": ["Collection and route management", "Fleet and GPS tracking", "Weighbridge integration", "RFID and QR tracking",
                         "MRF and scrap inventory", "Service orders and billing", "Asset and container tracking", "Compliance reports"],
                "ideal": "Waste companies, recyclers, scrap businesses and municipal contractors.",
            },
            {
                "name": "AasaanMart",
                "title": "B2B supplier discovery and procurement",
                "text": "A buyer-supplier network where businesses post requirements and compare quotations.",
                "caps": ["Buyer and seller registration", "Supplier discovery", "Product listings", "Location-based matching",
                         "Purchase requirements", "Supplier quotations", "WhatsApp communication"],
                "ideal": "Manufacturers, wholesalers, traders and suppliers looking for vendors or enquiries.",
            },
        ],
    },
    {
        "name": "Solver Solutions",
        "line": "Industry-specific business and education software",
        "who": "Retail, wholesale, trading, manufacturing, restaurants, hotels, schools and colleges.",
        "products": [
            {
                "name": "Speed Plus 9",
                "title": "GST billing, inventory and accounting",
                "text": "Desktop ERP with mobile apps, web POS and online ordering for day-to-day commerce.",
                "caps": ["GST billing and invoicing", "POS and barcode", "Batch, expiry and serial numbers", "Purchase and supplier management",
                         "E-invoice and e-way bill", "Multi-branch operations", "Web store and online orders", "Restaurant and hotel operations"],
                "ideal": "Retailers, wholesalers, distributors, small manufacturers, restaurants and hotels.",
            },
            {
                "name": "i-Genius 2.0",
                "title": "School and college management ERP",
                "text": "Admissions, fees, attendance, exams and parent communication in one system, with mobile apps.",
                "caps": ["Admission and registration", "Fee collection and UPI payment", "Attendance", "Exams and report cards",
                         "Timetables and library", "Transport management", "WhatsApp and SMS", "Parent and teacher apps"],
                "ideal": "Schools, colleges, coaching centres and training institutes.",
            },
        ],
    },
]

INDUSTRY_MAP = [
    ("Manufacturing and engineering", "Aasaan Enterprise, Speed Plus 9"),
    ("Plastic and polymer", "Aasaan Enterprise"),
    ("Retail and supermarkets", "Speed Plus 9"),
    ("Wholesale and distribution", "Speed Plus 9, Aasaan Lite"),
    ("Pharma and medical trading", "Speed Plus 9, Aasaan Lite"),
    ("IT and business services", "Aasaan Lite, Aasaan Enterprise"),
    ("Logistics and transport", "Aasaan Enterprise, Aasaan Lite"),
    ("Waste and recycling", "AWM, Aasaan Enterprise"),
    ("Construction and procurement", "Aasaan Enterprise, AasaanMart"),
    ("Restaurants and hotels", "Speed Plus 9"),
    ("Schools and colleges", "i-Genius 2.0"),
    ("Coaching and training institutes", "i-Genius 2.0"),
]

SERVICES = [
    {"name": "ERP consulting", "items": [
        ("Business process analysis", "We study how work flows today and point out what to improve."),
        ("ERP strategy and planning", "A clear strategy and an implementation roadmap."),
        ("ERP selection", "The right product for your needs and budget."),
        ("Digital transformation", "Guidance on adopting modern tools step by step."),
    ]},
    {"name": "ERP implementation", "items": [
        ("End-to-end deployment", "From planning to go-live."),
        ("System configuration", "ERP set up to match your processes."),
        ("Data migration", "Secure, accurate move of your critical data."),
        ("User acceptance testing", "Tested with your team before launch."),
        ("Go-live support", "On-site or remote help for a smooth switch."),
    ]},
    {"name": "ERP customisation", "items": [
        ("Custom modules", "Built around your unique requirements."),
        ("Workflow automation", "Fewer manual steps, faster approvals."),
        ("Business-specific enhancements", "Answers to industry-specific challenges."),
        ("Reports and dashboards", "Interactive reporting for better visibility."),
    ]},
    {"name": "Integration and support", "items": [
        ("Integrations", "CRM, accounting, HRMS, APIs and third-party apps."),
        ("Training", "Hands-on training for every user."),
        ("Maintenance and AMC", "Technical support, tuning and annual maintenance."),
    ]},
]

PROCESS = [
    "Business requirement analysis", "Solution design", "ERP implementation", "Customisation and integration",
    "Testing and quality assurance", "User training", "Go-live support", "Ongoing maintenance and optimisation",
]

WHY = [
    ("Experienced ERP consultants", "People who have run implementations, not just sold licences."),
    ("Tailor-made solutions", "We fit the software to your business, not the other way round."),
    ("Cost-effective delivery", "Clear scope and pricing before work starts."),
    ("Fast deployment", "A tested method that gets teams live sooner."),
    ("Reliable support", "Help after go-live through AMC and a support desk."),
    ("Scalable and future-ready", "Systems that grow with you."),
]

INDUSTRIES = ["Manufacturing", "Trading and distribution", "Retail", "Healthcare", "Education",
              "Construction", "Logistics and supply", "Professional services", "SMEs"]

# ---- PRICING: indicative placeholders. Edit these numbers to your real rates. ----
PRICING = {
    "note": "Prices are indicative starting points in INR, excluding 18% GST. The final quote follows a requirement analysis.",
    "plans": [
        {
            "name": "Starter",
            "for": "Small businesses on Aasaan ERP Lite or Speed Plus 9",
            "price": "25,000",
            "unit": "starting, one-time",
            "feats": ["Requirement discussion", "Standard configuration", "Master data setup", "Up to 5 users trained",
                      "2 weeks go-live support"],
            "highlight": False,
        },
        {
            "name": "Growth",
            "for": "Growing firms needing customisation and integrations",
            "price": "75,000",
            "unit": "starting, one-time",
            "feats": ["Business process analysis and BRD", "Configuration and workflow automation", "Data migration",
                      "Custom reports and dashboards", "Up to 20 users trained", "4 weeks go-live support"],
            "highlight": True,
        },
        {
            "name": "Enterprise",
            "for": "Multi-location and manufacturing organisations",
            "price": "Custom quote",
            "unit": "scoped to your project",
            "feats": ["Full consulting and fit-gap analysis", "Multi-company and multi-location setup", "Custom modules and API integrations",
                      "Staged rollout with UAT sign-off", "Role-based training", "Hypercare after go-live"],
            "highlight": False,
        },
    ],
    "addons": [
        ("Annual maintenance contract (AMC)", "Quoted per scope", "Support desk, updates, performance tuning."),
        ("Additional consulting or customisation", "Per hour or per task", "Billed against an agreed estimate."),
        ("Extra user training", "Per session", "On-site or remote, for new joiners."),
        ("Data migration (large volumes)", "Per project", "Priced after checking your data."),
    ],
    "billing": [
        "Billing follows project milestones, each confirmed by your sign-off.",
        "Software licences from Aasaan ERP or Solver Solutions are priced separately by those providers.",
        "Travel outside your city is charged at actuals.",
    ],
}

INDUSTRY_OPTIONS = [
    "Manufacturing", "Trading and distribution", "Retail", "Pharma and healthcare", "Education",
    "Construction", "Logistics and transport", "Waste and recycling", "IT and professional services",
    "Hospitality", "Other",
]
