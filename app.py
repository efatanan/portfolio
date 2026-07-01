from pathlib import Path

from flask import Flask, render_template, send_from_directory


app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent


PROFILE = {
    "name": "Efat Anan Shekh",
    "role": "AI & Systems Architect",
    "location": "Dhaka, Bangladesh",
    "email": "efatanan@gmail.com",
    "phone": "+880 1410 278024",
    "summary": (
        "Computer Science & Engineering undergraduate building production-grade "
        "systems across AI, automation, telephony, data workflows, and infrastructure. "
        "Focused on reliability, state transitions, failure handling, and practical "
        "software that survives real operational pressure."
    ),
    "links": [
        {"label": "LinkedIn", "url": "https://www.linkedin.com/in/efatananshekh/"},
        {"label": "GitHub", "url": "https://github.com/efatananshekh"},
        {"label": "Portfolio", "url": "https://efatanan.me"},
        {"label": "AetherBD", "url": "https://aetherbd.com"},
    ],
}


HIGHLIGHTS = [
    "Built AI voice systems with STT, LLM, and TTS orchestration",
    "Created automation pipelines for social and business workflows",
    "Worked in high-volume support across voice, chat, and email",
    "Built multi-source refund tracking and query systems",
    "Reverse engineered and modified locked GPON router firmware",
    "Co-founded AetherBD as DevOps / MLOps engineer",
]


SYSTEMS = [
    {
        "name": "AI Voice Calling Platform",
        "type": "Production systems / telephony / conversational AI",
        "stack": "Asterisk, WebRTC, SIP, STT, LLM, TTS, Redis, REST APIs",
        "points": [
            "Built a real-time voice AI system with a full STT -> LLM -> TTS pipeline.",
            "Integrated telephony and browser calling through Asterisk, SIP, and WebRTC.",
            "Designed call-flow orchestration, session state handling, and low-latency execution.",
            "Worked under real infrastructure constraints and failure-prone audio/call environments.",
        ],
    },
    {
        "name": "Social Media Automation Engine",
        "type": "Webhook-driven engagement / lead routing",
        "stack": "n8n, Facebook Webhooks, NLP moderation, WhatsApp, Messenger, Redis, LLM agents",
        "points": [
            "Designed automation flows for comments, inbox messages, lead qualification, and routing.",
            "Built moderation logic, profanity filtering, and AI-assisted message decisions.",
            "Implemented lead extraction and escalation workflows into WhatsApp notification pipelines.",
            "Structured the system for noisy messages and high-volume page operations.",
        ],
    },
    {
        "name": "Refund Intelligence System",
        "type": "Multi-source financial lookup / normalization / caching",
        "stack": "Flask, Python, CSV normalization, cache-first architecture, retry/backoff, query detection",
        "points": [
            "Built a refund lookup engine that aggregates and normalizes multiple payment sources.",
            "Unified inconsistent CSV sources into a clean schema.",
            "Added cache-first loading, retry logic, background refresh, and fallback behavior.",
            "Developed smart query detection for phone numbers, order IDs, and seller codes.",
        ],
    },
    {
        "name": "Embedded Firmware & Low-Level Recovery",
        "type": "Router / boot recovery / MIPS experimentation",
        "stack": "Firmware extraction, boot recovery, embedded control, custom binaries",
        "points": [
            "Worked on locked embedded hardware firmware and recovery workflows at a low level.",
            "Explored boot recovery behavior, control-path modification, and binary-level experimentation.",
            "Built hands-on familiarity with constrained hardware, recovery loops, and system debugging.",
        ],
    },
]


PRODUCTS = [
    {"name": "RosterBhai", "description": "Roster and shift management SaaS for scheduling, updates, and operational clarity."},
    {"name": "Rancour AI Assistant", "description": "Voice-enabled AI assistant with contextual memory, speech pipelines, and agentic task handling."},
    {"name": "FraudChecker", "description": "Real-time fraud detection platform using multi-parameter checks, alerting, and scoring logic."},
    {"name": "DocSaaS", "description": "Cloud ePrescription platform for healthcare workflows, structured output, and QR-based exports."},
]


EXPERIENCE = [
    {
        "company": "Cartup (US-Bangla Group)",
        "role": "Executive - Customer Experience",
        "period": "Feb 2025 - 31 March 2026",
        "meta": "Voice support, live chat, email support, CRM operations",
        "points": [
            "Handled high-volume multi-channel customer operations across voice, live chat, and email.",
            "Resolved issues through structured troubleshooting, escalation, and documentation.",
            "Worked with operations and quality teams to uphold SLAs and service continuity.",
        ],
    },
    {
        "company": "Daraz Bangladesh Ltd.",
        "role": "CxP Live Chat Agent",
        "period": "Feb 2023 - Oct 2023",
        "meta": "High-volume e-commerce support, SLA-based workflows",
        "points": [
            "Managed customer interactions involving orders, payments, accounts, and operational issues.",
            "Handled up to roughly 150 chats per day during high-load periods.",
            "Built resilience under concurrency pressure while maintaining accuracy and tone.",
        ],
    },
    {
        "company": "Shikho",
        "role": "LRA Typist & Data Operations",
        "period": "Jan 2024 - Jun 2024",
        "meta": "Structured content processing, document conversion, educational data handling",
        "points": [
            "Converted handwritten and sourced educational material into clean digital documents.",
            "Prepared mathematical equations, MCQs, bilingual content, and tables with formatting accuracy.",
            "Maintained Excel and Google Sheets tracking for progress, quality, and content organization.",
        ],
    },
    {
        "company": "Upwork / BigCommerce Admin",
        "role": "Administrative Support, Freelance",
        "period": "May 2019 - Dec 2019",
        "meta": "E-commerce backend support, product operations",
        "points": [
            "Managed product uploads, pricing, stock updates, and backend data accuracy.",
            "Supported e-commerce admin operations requiring careful data hygiene.",
        ],
    },
]


EDUCATION = [
    {
        "school": "Southeast University",
        "period": "2023 - Present",
        "degree": "Bachelor of Science in Computer Science & Engineering",
    },
    {
        "school": "Dhaka Commerce College",
        "period": "2022",
        "degree": "Higher Secondary Certificate, Science - GPA 5.00",
    },
    {
        "school": "Govt. Mohammadpur Model School & College",
        "period": "2020",
        "degree": "Secondary School Certificate, Science - GPA 4.78",
    },
]


SKILLS = {
    "Systems & Architecture": ["Automation workflows", "Event-driven design", "Service flows", "Reliability thinking"],
    "AI & NLP": ["LLMs", "STT/TTS pipelines", "RAG", "Conversational systems"],
    "Backend": ["Python", "Node.js", "APIs", "Flask services", "Data processing"],
    "Infrastructure": ["Linux", "VPS", "Cloud deployment", "Caching", "Retries", "State handling"],
    "Data & Tools": ["CSV pipelines", "Normalization", "Spreadsheet automation", "Git/GitHub", "n8n", "CRM tools"],
}


@app.route("/")
def index():
    return render_template(
        "index.html",
        profile=PROFILE,
        highlights=HIGHLIGHTS,
        systems=SYSTEMS,
        products=PRODUCTS,
        experience=EXPERIENCE,
        education=EDUCATION,
        skills=SKILLS,
    )


@app.route("/cv")
def cv():
    return send_from_directory(BASE_DIR, "CV Updated March 2026.pdf", as_attachment=False)


@app.route("/download-cv")
def download_cv():
    return send_from_directory(BASE_DIR, "CV Updated March 2026.pdf", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
