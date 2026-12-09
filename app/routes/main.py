from flask import Blueprint, render_template,request, jsonify
from app.models import PACKAGES, PROJECTS, TESTIMONIALS

main_bp = Blueprint("main", __name__)

LENDING_PARTNER = {
    "name": "Corestep Microfinance Bank",
    "licence": "CBN-licensed microfinance bank",
    "min_amount": 150000,
    "max_amount": 15000000,
    "tenors": list((3, 6, 12, 18, 24)),
    "apr": 42,
    "min_deposit_pct": 25,
}

SOLAR_PACKAGES = [
    {"tag": "6kW", "name": "6kVA Solar Package", "price": 5000000, "slug": "6kva-solar-package"},
    {"tag": "12kW system", "name": "12kW + 32kWh", "price": 8907000, "monthly_from": 415998, "slug": "12kw-32kwh-system"},
    {"tag": "5kVA", "name": "Office 5kVA", "price": 3273500, "monthly_from": 152888, "slug": "office-5kva"},
    {"tag": "10kVA", "name": "Duplex 10kVA", "price": 7734000, "monthly_from": 361214, "slug": "duplex-10kva"},
    {"tag": "6kVA", "name": "Executive 6kVA Package", "price": 6800000, "monthly_from": 317591, "slug": "executive-6kva-package"},
    {"tag": "5kVA", "name": "Family 5kVA", "price": 3272500, "monthly_from": 152841, "slug": "family-5kva"},
    {"tag": "2.5kVA", "name": "Home Essential 2.5kVA", "price": 1658000, "monthly_from": 77436, "slug": "home-essential-2-5kva"},
]

HOW_IT_WORKS = [
    {"step": 1, "title": "Pick your system", "description": "Any order from ₦150,000. Choose Pay Small Small at checkout."},
    {"step": 2, "title": "Choose your plan", "description": "Select 3, 6, 12, 18 or 24 months with transparent quotes."},
    {"step": 3, "title": "Apply in 3 screens", "description": "Submit basic details, work, and income information."},
    {"step": 4, "title": "Pay the down payment", "description": "Set up direct debit, then receive delivery and installation."},
]

FAQS = [
    {"question": "Does applying affect my credit score?", "answer": "Lenders check credit bureaus upon submission; quotes do not."},
    {"question": "Can I pay off early?", "answer": "Yes, pay only interest up to your chosen payoff date."},
    {"question": "What do I need to apply?", "answer": "Name, phone, address, income details, and optional 6-month bank statement."},
    {"question": "What if I'm declined?", "answer": "We offer smaller system alternatives or flexible payment options."},
]

@main_bp.app_template_filter("naira")
def format_naira(value):
    return f"₦{int(round(value)):,}" if value is not None else ""

@main_bp.route("/")
def index():
    return render_template(
        "index.html",
        packages=PACKAGES,
        projects=PROJECTS,
        testimonials=TESTIMONIALS
    )

@main_bp.route("/packages")
def packages():
    return render_template("packages.html", packages=PACKAGES)

@main_bp.route("/calculator")
def calculator():
    return render_template("calculator.html", packages=PACKAGES)

@main_bp.route("/contact")
def contact():
    return render_template("contact.html", packages=PACKAGES)

@main_bp.route("/projects")
def projects():
    projects_data = [
        {
            "title": "High-Capacity Rooftop Solar Array",
            "category": "Commercial",
            "location": "Lagos, Nigeria",
            "image": "images/project-rooftop-array.jpg",
            "description": "Multi-panel monocrystalline rooftop array engineered for maximum daytime generation and zero generator reliance."
        },
        {
            "title": "Parallel Hybrid Inverter & Distribution Setup",
            "category": "Industrial / Hybrid",
            "location": "Lagos, Nigeria",
            "image": "images/project-dual-deye-dark.jpg",
            "description": "Heavy-duty dual hybrid inverter bank with neat trunking, AC/DC surge protection, and automatic load transfer."
        },
        {
            "title": "Dual Inverter System with Breaker Protection",
            "category": "Commercial Backup",
            "location": "Lagos, Nigeria",
            "image": "images/project-dual-inverters-wall.jpg",
            "description": "Symmetrical dual-inverter power wall built with dedicated distribution boxes and overload protection."
        },
        {
            "title": "Home Hybrid Inverter & Changeover",
            "category": "Residential",
            "location": "Lagos, Nigeria",
            "image": "images/project-restar-residential.jpg",
            "description": "Compact residential solar inverter charger paired with an automated distribution board for 24/7 home power."
        }
    ]

    return render_template("projects.html", projects=projects_data)

def compute_quote(price, tenor=12, deposit_pct=None):
    if deposit_pct is None:
        deposit_pct = LENDING_PARTNER.get("min_deposit_pct")
    apr = float(LENDING_PARTNER.get("apr")) / 100.0
    down_payment = price * (deposit_pct / 100.0)
    principal = price - down_payment
    monthly_rate = apr / 12.0

    monthly_payment = (
        principal * (monthly_rate * (1 + monthly_rate) ** tenor) / ((1 + monthly_rate) ** tenor - 1)
        if monthly_rate > 0 else principal / tenor
    )
    total_cost = down_payment + (monthly_payment * tenor)

    return {
        "down_payment": round(down_payment),
        "monthly_payment": round(monthly_payment),
        "total_cost": round(total_cost),
        "tenor": tenor,
        "apr": LENDING_PARTNER.get("apr"),
    }

# --- Pay Small Small Routes ---
@main_bp.route("/pay-small-small", methods=["GET"])
def pay_small_small():
    return render_template(
        "pay-small-small.html",
        brand="Zentrix Energy",
        partner=LENDING_PARTNER,
        packages=SOLAR_PACKAGES,
        default_pkg=next(iter(SOLAR_PACKAGES)),
        steps=HOW_IT_WORKS,
        faqs=FAQS,
    )

@main_bp.route("/api/calculate-instalment", methods=["POST"])
def calculate_instalment():
    data = request.get_json() or {}
    price = float(data.get("price", 2714500))
    tenor = int(data.get("tenor", 12))
    deposit_pct = float(data.get("deposit_pct", LENDING_PARTNER["min_deposit_pct"]))
    apr = float(LENDING_PARTNER["apr"]) / 100.0

    down_payment = price * (deposit_pct / 100.0)
    principal = price - down_payment
    monthly_rate = apr / 12.0

    monthly_payment = (
        principal * (monthly_rate * (1 + monthly_rate) ** tenor) / ((1 + monthly_rate) ** tenor - 1)
        if monthly_rate > 0 else principal / tenor
    )
    total_cost = down_payment + (monthly_payment * tenor)

    return jsonify({
        "down_payment": round(down_payment),
        "monthly_payment": round(monthly_payment),
        "total_cost": round(total_cost),
        "tenor": tenor,
        "apr": LENDING_PARTNER["apr"],
    })
