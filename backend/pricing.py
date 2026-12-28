
MACHINING_COST = 8.00
SETUP_FEE = 50.00

MATERIALS = {
    "aluminium-6061": 0.12,
    "stainless-304": 0.30,
    "brass-c360": 0.25,
    "pom": 0.06
}

LEAD_TIMES = {
    "Economy": {"multiplier": 0.9, "days": 10},
    "Standard": {"multiplier": 1.0, "days": 5},
    "Expedited": {"multiplier": 1.5, "days": 2}
}


def calculate_price(material, length, width, height, quantity):

    # Step 1: Calculate volume in cubic centimetres
    volume = (length * width * height) / 1000

    # Step 2: Calculate material cost per part
    material_cost = volume * MATERIALS[material]

    # Step 3: Calculate machining cost per part
    per_part_cost = material_cost + MACHINING_COST

    # Step 4: Calculate quantity discount
    if quantity >= 100:
        discount_rate = 0.20
    elif quantity >= 10:
        discount_rate = 0.10
    else:
        discount_rate = 0.00

    # Step 5: Calculate total parts cost
    parts_cost = per_part_cost * quantity

    # Step 6: Calculate discount amount
    discount_amount = parts_cost * discount_rate

    # Step 7: Calculate subtotal including setup fee
    discounted_parts_cost = parts_cost - discount_amount
    subtotal = discounted_parts_cost + SETUP_FEE

    # Step 8: Calculate prices for all delivery options
    results = {}

    for option, details in LEAD_TIMES.items():

        multiplier = details["multiplier"]

        total = subtotal * multiplier
        unit_price = total / quantity

        results[option] = {
            "breakdown": {
                "volume_cm3": round(volume, 2),
                "material_cost_per_part": round(material_cost, 2),
                "machining_cost_per_part": MACHINING_COST,
                "per_part_cost": round(per_part_cost, 2),
                "parts_cost": round(parts_cost, 2),
                "discount_percentage": discount_rate * 100,
                "discount_amount": round(discount_amount, 2),
                "setup_fee": SETUP_FEE,
                "subtotal": round(subtotal, 2),
                "delivery_multiplier": multiplier
            },
            "total": round(total, 2),
            "unit_price": round(unit_price, 2),
            "delivery_days": details["days"]
        }

    return results
