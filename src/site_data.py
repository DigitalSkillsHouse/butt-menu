"""Single source of truth for the Butt Karahi Baku website.

Every page is generated from this file by build.py, so a price or a fact
changed here changes everywhere (EN + AZ, schema, sitemap).

LOCKED facts come from the build brief (2026-12-12). PENDING facts are
switched off until the client confirms them — see brief §11. Do not fill a
pending value with a guess.
"""

# ---------------------------------------------------------------------------
# LOCKED — identity (brief §1). Do not change without the client.
# ---------------------------------------------------------------------------
BUSINESS = {
    "name": "Butt Karahi",
    "cuisine_line": "Pakistani • Indian • Arabic",
    "cuisines": ["Pakistani", "Indian", "Arabic"],
    # NAP must be identical everywhere (website, GBP, Wolt, Bolt).
    # Confirm exact format with the client before launch (brief §1, §11).
    "street": "156 Lev Tolstoy Street",
    "area": "Nizami Street area",
    "city": "Baku",
    "postal_code": "1005",
    "country": "Azerbaijan",
    "country_code": "AZ",
    "phone_display": "+994 10 519 91 49",
    "phone_e164": "+994105199149",
    "price_range": "₼₼",
}
BUSINESS["address_full"] = (
    f'{BUSINESS["street"]}, {BUSINESS["area"]}, {BUSINESS["city"]} '
    f'{BUSINESS["postal_code"]}, {BUSINESS["country"]}'
)
MAPS_QUERY = "156 Lev Tolstoy Street, Baku 1005, Azerbaijan"

# ---------------------------------------------------------------------------
# PENDING — client confirmations (brief §11). Leave as None/False until the
# client confirms in writing. The build hides everything that depends on them.
# ---------------------------------------------------------------------------
PENDING = {
    # Domain not chosen yet (brief §4). Used for canonical/hreflang/sitemap.
    # Change this to the approved domain before launch.
    "site_url": "https://buttkarahi.az",
    # "100% Halal" statements, the /halal/ page and the halal blog post.
    "halal_confirmed": False,
    # Halal supplier/certificate text (only with the real document).
    "halal_certificate_note": None,
    # WhatsApp click-to-chat on the same number.
    "whatsapp_confirmed": False,
    # Opening hours, e.g. [("Mo-Su", "12:00", "23:00")] → schema + display.
    "hours": None,
    # Display text for hours per language, e.g. {"en": "Daily 12:00–23:00", "az": "Hər gün 12:00–23:00"}
    "hours_display": None,
    # Ordering platforms — URLs only once the listings are live.
    "wolt_url": None,
    "bolt_url": None,
    # Social profiles — only real handles supplied by the client.
    "instagram_url": None,
    "facebook_url": None,
    # Google Maps coordinates (from the confirmed GBP pin).
    "geo": None,  # e.g. (40.3777, 49.8460)
    # Reservations accepted (by phone/WhatsApp)?
    "accepts_reservations": None,
    # Google Analytics 4 measurement ID, e.g. "G-XXXXXXX".
    "ga4_id": None,
}

# ---------------------------------------------------------------------------
# MENU — source: Butt-Karahi-Baku-Menu-Final-v9.pdf (129 items, ₼).
# Same names, same order, same prices as the printed menu (brief §8).
# price: int  → single price
# price: (m, l) → Medium / Large (Signature Karahi only)
# price: {"half": 18, "full": 25} → Tandoori Chicken
# "az": verified Azerbaijani name (brief §6 glossary) shown as a subtitle.
# ---------------------------------------------------------------------------
MENU = [
    {
        "id": "signature-karahi",
        "en": "Chef's Specials — Signature Karahi",
        "az": "Şefin Təklifi — İmza Karahi",
        "sizes": True,
        "items": [
            {"name": "Chicken Karahi", "price": (25, 40)},
            {"name": "Desi Chicken Karahi", "price": (30, 50)},
            {"name": "Chicken Chilli Karahi", "price": (25, 40)},
            {"name": "Chicken Tomato Karahi", "price": 18},
            {"name": "Mutton Karahi", "price": (40, 70), "az": "Quzu Karahi"},
            {"name": "Mutton Chilli Karahi", "price": (40, 70)},
            {"name": "Mutton Tomato Karahi", "price": (40, 70)},
            {"name": "Beef Karahi", "price": 20},
        ],
    },
    {
        "id": "curries",
        "en": "Chicken & Mutton Curries",
        "az": "Toyuq və Qoyun Əti Kariləri",
        "items": [
            {"name": "Chicken Achari", "price": 18},
            {"name": "Chicken Makhni", "price": 18},
            {"name": "Chicken Black Pepper", "price": 18},
            {"name": "Chicken Boneless", "price": 18},
            {"name": "Chicken Jalfrezi", "price": 18},
            {"name": "Butter Chicken", "price": 19, "az": "Butter Çikən"},
            {"name": "Chicken Tikka Masala", "price": 20, "az": "Toyuq Əti ilə Tikka Masala"},
            {"name": "Mutton Achari", "price": 22},
            {"name": "Mutton Rogan Josh", "price": 22},
            {"name": "Mutton Black Pepper", "price": 22},
            {"name": "Mutton Masala Boneless", "price": 24},
            {"name": "Mutton Keema Matar", "price": 22},
            {"name": "Tawa Qeema", "price": 22},
            {"name": "Beef Curry", "price": 20},
            {"name": "Beef Masala", "price": 20},
            {"name": "Beef Achari", "price": 20},
            {"name": "Chicken Keema", "price": 20},
            {"name": "Chicken Aloo Keema", "price": 19},
            {"name": "Aloo Qeema Chicken", "price": 18},
            {"name": "Aloo Qeema Mutton", "price": 20},
        ],
    },
    {
        "id": "nihari-paya",
        "en": "Nihari & Paya",
        "az": "Nihari və Paya",
        "items": [
            {"name": "Chicken Nihari", "price": 18},
            {"name": "Beef Nihari", "price": 22},
            {"name": "Mutton Paya", "price": 20},
        ],
    },
    {
        "id": "bbq-tandoori",
        "en": "BBQ & Tandoori",
        "az": "BBQ və Tandir",
        "items": [
            {"name": "Chicken Tikka Boti", "price": 16},
            {"name": "Chicken Malai Boti", "price": 18},
            {"name": "Chicken Tikka Piece", "price": 16},
            {"name": "Chicken Kebab Mix", "price": 18},
            {"name": "Tandoori Prawns", "price": 22},
            {"name": "Tandoori Chicken", "price": {"half": 18, "full": 25}},
            {"name": "Fish Fry", "price": 20},
        ],
    },
    {
        "id": "rice-biryani",
        "en": "Rice, Biryani & Pulao",
        "az": "Düyü, Biryani və Plov",
        "items": [
            {"name": "Chicken Biryani", "price": 18, "az": "Toyuqlu Biryani"},
            {"name": "Mutton Biryani", "price": 20},
            {"name": "Beef Biryani", "price": 20},
            {"name": "Fish Biryani", "price": 22},
            {"name": "Prawn Biryani", "price": 24},
            {"name": "Chicken Tikka Biryani", "price": 20},
            {"name": "Vegetable Biryani", "price": 14},
            {"name": "Biryani Rice", "price": 8},
            {"name": "Mutton Pulao", "price": 19},
            {"name": "Plain Rice", "price": 4},
            {"name": "Saffron Rice", "price": 6},
            {"name": "Zeera Rice", "price": 6},
            {"name": "Egg Fried Rice", "price": 10},
            {"name": "Vegetable Fried Rice", "price": 10},
            {"name": "Chicken Fried Rice", "price": 12},
            {"name": "Mix Fried Rice", "price": 14},
            # Name UNVERIFIED — kept verbatim from the menu. Ask the client.
            {"name": "Lic Fry", "price": 17},
        ],
    },
    {
        "id": "vegetarian",
        "en": "Vegetarian, Dal & Paneer",
        "az": "Vegetarian, Dal və Pendir (Paneer)",
        "items": [
            {"name": "Mix Vegetable", "price": 12},
            {"name": "Dal Mash", "price": 13},
            {"name": "Dal Chana", "price": 13},
            {"name": "Dal Makhni", "price": 14},
            {"name": "Palak Chicken", "price": 18},
            {"name": "Dal Tarka", "price": 10},
            {"name": "Butter Paneer Masala", "price": 15},
            {"name": "Shahi Paneer", "price": 15},
            {"name": "Palak Paneer", "price": 17},
            {"name": "Aloo Palak", "price": 12},
            {"name": "Rajma Masala", "price": 12},
            {"name": "Aloo Matar", "price": 12},
            {"name": "Aloo Gobi", "price": 12},
            {"name": "Dal Palak", "price": 14},
        ],
    },
    {
        "id": "starters",
        "en": "Starters",
        "az": "Qəlyanaltılar",
        "items": [
            {"name": "Chicken Wings / Lollipop", "price": 15},
            {"name": "Chicken Chilli Wings", "price": 16},
            {"name": "French Fries", "price": 8},
            {"name": "Nuggets", "price": 14},
            {"name": "Finger Fish", "price": 14},
            {"name": "Papadam Roasted", "price": 1},
            {"name": "Samosa (4 pc)", "price": 8},
            {"name": "Onion Bhajiya", "price": 7},
            {"name": "Vegetable Pakora (250 g)", "price": 7},
            {"name": "Chicken Pakora", "price": 10},
        ],
    },
    {
        "id": "soups",
        "en": "Soups",
        "az": "Şorbalar",
        "items": [
            {"name": "Creamy Mix Veg Soup", "price": 6},
            {"name": "Hot & Sour Veg", "price": 6},
            {"name": "Hot & Sour Chicken", "price": 7},
            {"name": "Corn Soup", "price": 6},
            {"name": "Vegetable Clear Soup", "price": 6},
            {"name": "Lentil Soup", "price": 5},
            {"name": "Seafood Soup", "price": 10},
        ],
    },
    {
        "id": "salads-raita",
        "en": "Salads & Raita",
        "az": "Salatlar və Raita",
        "items": [
            {"name": "Zeera Raita", "price": 3},
            {"name": "Mint Raita", "price": 3},
            {"name": "Fresh Green Salad", "price": 6},
            {"name": "Kachumber Salad", "price": 6},
            {"name": "Special Butt Raita", "price": 4},
            {"name": "Special Butt Salad", "price": 6},
            {"name": "Onion Salad", "price": 4},
            {"name": "Fattoush Salad", "price": 6},
            {"name": "Greek Salad", "price": 7},
        ],
    },
    {
        "id": "breads",
        "en": "Breads — Naan, Roti & Paratha",
        "az": "Çörəklər — Naan, Roti və Paratha",
        "items": [
            {"name": "Butter Naan", "price": 3},
            {"name": "Naan", "price": 2},
            {"name": "Roti", "price": 2},
            {"name": "Khameri Roti", "price": 3},
            {"name": "Garlic Butter Naan", "price": 4},
            {"name": "Lacha Paratha", "price": 4},
            {"name": "Garlic Naan", "price": 3, "az": "Sarımsaqlı Naan"},
            {"name": "Cheese Naan", "price": 4},
            {"name": "Paratha", "price": 3},
            {"name": "Aloo Wala Paratha", "price": 5},
        ],
    },
    {
        "id": "indo-chinese",
        "en": "Indo-Chinese",
        "az": "Hind-Çin Mətbəxi",
        "items": [
            {"name": "Chicken Manchurian", "price": 18, "az": "Toyuq Mançuriya"},
            {"name": "Veg Manchurian", "price": 16},
            {"name": "Chilli Chicken", "price": 18},
            {"name": "Chicken 65", "price": 18},
            {"name": "Chilli Prawns", "price": 22},
            {"name": "Paneer Chilli", "price": 16},
            {"name": "Prawns Fry with Fries", "price": 22},
            {"name": "Prawn Garlic Fry", "price": 22},
        ],
    },
    {
        "id": "breakfast",
        "en": "Breakfast & Eggs",
        "az": "Səhər Yeməyi və Yumurta",
        "items": [
            {"name": "Lahori Chana", "price": 12},
            {"name": "Fry Egg", "price": 6},
            {"name": "Omelette", "price": 6},
            {"name": "Cheese Omelette", "price": 8},
        ],
    },
    {
        "id": "desserts",
        "en": "Desserts",
        "az": "Desertlər",
        "items": [
            {"name": "Ras Malai", "price": 8},
            {"name": "Gulab Jamun", "price": 8},
            {"name": "Kheer", "price": 8},
        ],
    },
    {
        "id": "drinks",
        "en": "Drinks, Lassi & Chai",
        "az": "İçkilər, Lassi və Çay",
        "items": [
            {"name": "Cola / Sprite / Fanta", "price": 3},
            {"name": "Mint Lemonade", "price": 5},
            {"name": "Sweet Lassi", "price": 6},
            {"name": "Namkeen Lassi", "price": 5},
            {"name": "Plain Lassi", "price": 4},
            {"name": "Mango Lassi", "price": 6},
            {"name": "Doodh Patti", "price": 3},
            {"name": "Green Tea", "price": 3},
            {"name": "Chai", "price": 3},
        ],
    },
]

# Homepage signatures (brief §7.1).
SIGNATURES = [
    "Chicken Karahi",
    "Mutton Karahi",
    "Chicken Biryani",
    "Butter Chicken",
    "Chicken Tikka Boti",
    "Mango Lassi",
]


def find_item(name):
    for section in MENU:
        for item in section["items"]:
            if item["name"] == name:
                return item
    raise KeyError(name)


def section(section_id):
    for s in MENU:
        if s["id"] == section_id:
            return s
    raise KeyError(section_id)


assert sum(len(s["items"]) for s in MENU) == 129, "menu must have 129 items"
