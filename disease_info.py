# ============================================================
# disease_info.py
# ============================================================
# Purpose: Stores detailed information for every plant disease
#          class in our dataset. This acts as a simple database
#          without needing any real database system.
# ============================================================

# Dictionary mapping each class name to its disease information
DISEASE_INFO = {

    # ─── APPLE ────────────────────────────────────────────────
    "Apple_Scab_Leaf": {
        "plant": "Apple",
        "disease": "Apple Scab",
        "is_healthy": False,
        "description": (
            "Apple Scab is a fungal disease caused by Venturia inaequalis. "
            "It is one of the most common and serious diseases affecting apple trees worldwide, "
            "causing significant damage to both leaves and fruit."
        ),
        "symptoms": [
            "Olive-green to brown scab-like lesions on leaves",
            "Velvety or powdery spots on upper leaf surface",
            "Yellowing and early leaf drop",
            "Distorted or cracked fruit in severe cases",
            "Dark, corky spots on fruit skin"
        ],
        "treatment": [
            "Apply fungicides such as captan, mancozeb, or myclobutanil",
            "Begin fungicide applications at green tip stage in spring",
            "Repeat applications every 7–14 days during wet weather",
            "Remove and destroy all infected leaves and fruit",
            "Prune trees to improve air circulation"
        ],
        "prevention": [
            "Plant scab-resistant apple varieties",
            "Rake and destroy fallen leaves in autumn",
            "Avoid overhead irrigation to keep foliage dry",
            "Maintain proper tree spacing for good air flow",
            "Apply preventive fungicide spray program each spring"
        ]
    },

    "Apple_leaf": {
        "plant": "Apple",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This apple plant appears healthy with no signs of disease. "
            "Healthy apple leaves are bright green, firm, and free from spots or lesions."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves appear vibrant green and firm",
            "No discoloration or lesions visible"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue your current care routine"
        ],
        "prevention": [
            "Water at the base of the plant, not on leaves",
            "Fertilize regularly with balanced NPK fertilizer",
            "Inspect plants weekly for early signs of pests or disease",
            "Prune dead or weak branches each season",
            "Maintain good air circulation around the plant"
        ]
    },

    "Apple_rust_leaf": {
        "plant": "Apple",
        "disease": "Apple Rust (Cedar-Apple Rust)",
        "is_healthy": False,
        "description": (
            "Cedar-Apple Rust is a fungal disease caused by Gymnosporangium juniperi-virginianae. "
            "It requires two hosts — apple trees and eastern red cedar — to complete its life cycle."
        ),
        "symptoms": [
            "Bright orange-yellow spots on upper leaf surface",
            "Tube-like structures (aecia) on the underside of leaves",
            "Premature yellowing and leaf drop",
            "Stunted fruit development",
            "Orange, gelatinous galls on nearby cedar trees"
        ],
        "treatment": [
            "Apply fungicides containing myclobutanil or propiconazole",
            "Spray preventively when orange cedar galls are visible in spring",
            "Remove nearby eastern red cedar or juniper trees if possible",
            "Repeat fungicide applications every 7–10 days during wet weather",
            "Remove heavily infected apple leaves"
        ],
        "prevention": [
            "Plant rust-resistant apple varieties",
            "Remove eastern red cedar trees near the orchard",
            "Apply preventive fungicide sprays from bud break",
            "Monitor cedar trees in early spring for orange galls",
            "Ensure good air circulation through proper pruning"
        ]
    },

    # ─── BELL PEPPER ──────────────────────────────────────────
    "Bell_pepper_leaf": {
        "plant": "Bell Pepper",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This bell pepper plant looks healthy. Healthy pepper leaves are dark green, "
            "smooth, and free from spots or wilting."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves are dark green and smooth",
            "Plant appears vigorous and upright"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue regular watering and feeding"
        ],
        "prevention": [
            "Water consistently to prevent blossom drop",
            "Use mulch to retain moisture and prevent soil splash",
            "Avoid overwatering — bell peppers prefer well-drained soil",
            "Feed with a balanced vegetable fertilizer every 2–3 weeks",
            "Check regularly for aphids and spider mites"
        ]
    },

    "Bell_pepper_leaf_spot": {
        "plant": "Bell Pepper",
        "disease": "Bacterial Leaf Spot",
        "is_healthy": False,
        "description": (
            "Bacterial Leaf Spot of bell pepper is caused by Xanthomonas campestris pv. vesicatoria. "
            "It is one of the most destructive diseases of peppers in warm, humid climates."
        ),
        "symptoms": [
            "Small, water-soaked spots on leaves that turn brown",
            "Spots surrounded by yellow halo",
            "Spots may merge to form large necrotic areas",
            "Severe defoliation in wet conditions",
            "Lesions on fruit in advanced stages"
        ],
        "treatment": [
            "Apply copper-based bactericides (copper hydroxide or copper sulfate)",
            "Remove and destroy heavily infected plant material",
            "Avoid working in the field when plants are wet",
            "Use streptomycin-based sprays where permitted",
            "Improve drainage to reduce leaf wetness"
        ],
        "prevention": [
            "Use certified disease-free seed and transplants",
            "Plant resistant or tolerant pepper varieties",
            "Rotate crops — avoid planting peppers in the same area for 2–3 years",
            "Avoid overhead irrigation; use drip irrigation",
            "Disinfect tools and equipment regularly"
        ]
    },

    # ─── BLUEBERRY ────────────────────────────────────────────
    "Blueberry_leaf": {
        "plant": "Blueberry",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This blueberry plant appears healthy. Healthy blueberry leaves are oval, "
            "dark green in summer, and turn brilliant red in autumn."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves are dark green and oval-shaped",
            "Plant appears healthy and vigorous"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Maintain your current blueberry care routine"
        ],
        "prevention": [
            "Maintain soil pH between 4.5 and 5.5 for optimal blueberry health",
            "Mulch with pine bark or wood chips to retain moisture",
            "Fertilize with acid-forming fertilizer (e.g., ammonium sulfate)",
            "Prune old canes annually to encourage new growth",
            "Protect bushes with bird netting during fruiting season"
        ]
    },

    # ─── CHERRY ───────────────────────────────────────────────
    "Cherry_leaf": {
        "plant": "Cherry",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This cherry plant appears healthy. Healthy cherry leaves are glossy green "
            "with serrated edges, and the tree produces beautiful blossoms in spring."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves are glossy green with fine serrations",
            "Plant structure appears strong and healthy"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue your regular orchard care routine"
        ],
        "prevention": [
            "Prune trees in dry weather to minimize disease entry",
            "Apply dormant oil spray in late winter for pest control",
            "Ensure good drainage as cherries dislike waterlogged soil",
            "Fertilize lightly in spring with balanced fertilizer",
            "Net trees to protect fruit from birds"
        ]
    },

    # ─── CORN (MAIZE) ─────────────────────────────────────────
    "Corn_Gray_leaf_spot": {
        "plant": "Corn (Maize)",
        "disease": "Gray Leaf Spot",
        "is_healthy": False,
        "description": (
            "Gray Leaf Spot is a fungal disease caused by Cercospora zeae-maydis. "
            "It is one of the most yield-limiting diseases of corn in humid growing regions worldwide."
        ),
        "symptoms": [
            "Long, rectangular, pale brown to gray lesions on leaves",
            "Lesions parallel to leaf veins",
            "Affected tissue may die and turn tan or gray",
            "Lesions may merge causing large dead areas",
            "Premature death of leaves in severe infections"
        ],
        "treatment": [
            "Apply foliar fungicides (strobilurin or triazole-based) at VT/R1 growth stage",
            "Remove and destroy heavily infected crop debris after harvest",
            "Consider fungicide applications if disease appears early",
            "Use balanced fertilization to maintain plant health"
        ],
        "prevention": [
            "Plant resistant corn hybrids",
            "Rotate corn with non-host crops (soybean, wheat)",
            "Till soil to reduce surface crop residue",
            "Avoid continuous corn planting in the same field",
            "Ensure adequate plant spacing for good air circulation"
        ]
    },

    "Corn_leaf_blight": {
        "plant": "Corn (Maize)",
        "disease": "Northern Corn Leaf Blight",
        "is_healthy": False,
        "description": (
            "Northern Corn Leaf Blight (NCLB) is caused by the fungus Exserohilum turcicum. "
            "It causes significant yield losses by reducing the photosynthetic area of the plant."
        ),
        "symptoms": [
            "Large, cigar-shaped, tan or grayish lesions on leaves",
            "Lesions typically 2.5 to 15 cm long",
            "Lesions may have dark green or yellow borders initially",
            "Dark olive-green sporulation visible inside lesions",
            "Blighted leaves give plant a 'fired' or scorched appearance"
        ],
        "treatment": [
            "Apply foliar fungicides (azoxystrobin, propiconazole) if disease is severe",
            "Foliar sprays are most effective before tasseling",
            "Remove infected plant debris after harvest",
            "Ensure proper plant nutrition to support resistance"
        ],
        "prevention": [
            "Plant NCLB-resistant corn hybrids",
            "Rotate with non-host crops like soybean or small grains",
            "Plow under crop residue to reduce inoculum",
            "Avoid planting in fields with history of severe NCLB",
            "Scout fields regularly starting at V6 growth stage"
        ]
    },

    "Corn_rust_leaf": {
        "plant": "Corn (Maize)",
        "disease": "Common Corn Rust",
        "is_healthy": False,
        "description": (
            "Common Corn Rust is caused by the fungus Puccinia sorghi. "
            "It spreads rapidly under cool, humid conditions and can cause significant yield losses "
            "if it develops early in the season."
        ),
        "symptoms": [
            "Small, oval to elongated, cinnamon-brown pustules on both leaf surfaces",
            "Pustules may appear on husks and sheaths",
            "Pustules turn dark brown-black as they mature",
            "Affected leaves turn yellow then die",
            "Heavy infection causes premature plant death"
        ],
        "treatment": [
            "Apply foliar fungicides (triazoles, strobilurins) at first sign of disease",
            "Fungicides are most effective before pustules fully develop",
            "Spray both upper and lower leaf surfaces for best coverage",
            "Repeat application after heavy rainfall"
        ],
        "prevention": [
            "Plant rust-resistant corn hybrids",
            "Plant early-maturing varieties to avoid peak rust season",
            "Monitor fields regularly, especially in cool, humid weather",
            "Rotate crops to break the disease cycle",
            "Apply preventive fungicides in high-risk environments"
        ]
    },

    # ─── PEACH ────────────────────────────────────────────────
    "Peach_leaf": {
        "plant": "Peach",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This peach plant appears healthy. Healthy peach leaves are long, "
            "lance-shaped, and bright green with a glossy surface."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves are bright green and lance-shaped",
            "Plant shows vigorous healthy growth"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue your regular peach orchard care"
        ],
        "prevention": [
            "Apply dormant copper spray in late winter before bud swell",
            "Thin fruit to 15–20 cm apart for better size and disease control",
            "Keep the area under trees clear of fallen leaves and fruit",
            "Prune to open tree canopy for sunlight and air circulation",
            "Monitor for peach leaf curl and brown rot regularly"
        ]
    },

    # ─── POTATO ───────────────────────────────────────────────
    "Potato_leaf_early_blight": {
        "plant": "Potato",
        "disease": "Early Blight",
        "is_healthy": False,
        "description": (
            "Early Blight of potato is caused by the fungus Alternaria solani. "
            "Despite its name, it often appears mid-season on older, stressed plants "
            "and is favored by warm, wet weather."
        ),
        "symptoms": [
            "Dark brown to black circular spots with concentric rings (target-board pattern)",
            "Spots first appear on older lower leaves",
            "Yellow halo surrounding the lesions",
            "Leaves turn yellow and die from the bottom up",
            "Lesions may also appear on stems and tubers"
        ],
        "treatment": [
            "Apply fungicides containing chlorothalonil, mancozeb, or azoxystrobin",
            "Begin applications when first symptoms appear",
            "Repeat every 7–14 days depending on weather conditions",
            "Remove and destroy infected plant material",
            "Avoid overhead irrigation"
        ],
        "prevention": [
            "Plant certified disease-free seed potatoes",
            "Plant resistant potato varieties",
            "Practice crop rotation (3–4 year cycle)",
            "Maintain adequate plant nutrition, especially nitrogen",
            "Apply mulch to reduce soil splash onto lower leaves"
        ]
    },

    "Potato_leaf_late_blight": {
        "plant": "Potato",
        "disease": "Late Blight",
        "is_healthy": False,
        "description": (
            "Late Blight is caused by the water mold Phytophthora infestans. "
            "It is historically the most devastating plant disease, responsible for the Irish Potato Famine. "
            "It spreads very rapidly in cool, moist conditions."
        ),
        "symptoms": [
            "Water-soaked, pale green lesions on leaves that turn dark brown",
            "White, cottony fungal growth on underside of leaves in humid conditions",
            "Lesions spread rapidly, killing entire leaves and stems",
            "Dark, rotten areas on tubers (brown internal discoloration)",
            "Infected tissue has a distinctive musty smell"
        ],
        "treatment": [
            "Apply fungicides containing mancozeb, chlorothalonil, or cymoxanil immediately",
            "Use systemic fungicides (metalaxyl) for severe infections",
            "Remove and destroy all infected plant material — do NOT compost",
            "Harvest tubers before severe infection reaches them",
            "Do not allow infected tubers to remain in the ground"
        ],
        "prevention": [
            "Plant certified late-blight-free seed potatoes",
            "Plant resistant varieties",
            "Avoid planting near tomatoes (which are also susceptible)",
            "Hill soil over potato rows to protect tubers",
            "Monitor weather forecasts — apply preventive fungicides before infection periods"
        ]
    },

    # ─── RASPBERRY ────────────────────────────────────────────
    "Raspberry_leaf": {
        "plant": "Raspberry",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This raspberry plant appears healthy. Healthy raspberry leaves are "
            "compound with 3–5 leaflets, bright to deep green, with serrated edges."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves are green and compound with serrated leaflets",
            "Plant appears vigorous with healthy cane growth"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue your current raspberry care routine"
        ],
        "prevention": [
            "Prune out old fruited canes (floricanes) after harvest",
            "Tie new canes to support wires to improve air circulation",
            "Water at the base — avoid wetting foliage",
            "Mulch around plants to retain moisture and suppress weeds",
            "Fertilize in early spring with balanced fertilizer"
        ]
    },

    # ─── SOYBEAN ──────────────────────────────────────────────
    "Soyabean_leaf": {
        "plant": "Soybean",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This soybean plant appears healthy. Healthy soybean leaves are trifoliate, "
            "dark green, and oval-shaped with smooth to slightly wavy margins."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Trifoliate leaves are dark green and smooth",
            "Plant canopy looks dense and healthy"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue monitoring for soybean pests and diseases"
        ],
        "prevention": [
            "Rotate with non-legume crops to maintain soil health",
            "Use certified, treated soybean seed",
            "Scout fields regularly for soybean cyst nematode and aphids",
            "Apply inoculant (Bradyrhizobium) at planting for nitrogen fixation",
            "Monitor fields during reproductive stages for sudden death syndrome"
        ]
    },

    # ─── SQUASH ───────────────────────────────────────────────
    "Squash_Powdery_mildew_leaf": {
        "plant": "Squash",
        "disease": "Powdery Mildew",
        "is_healthy": False,
        "description": (
            "Powdery Mildew on squash is caused by the fungi Podosphaera xanthii or Erysiphe cichoracearum. "
            "Unlike most fungal diseases, it thrives in warm, dry conditions with low humidity "
            "and does not require free water on leaves to spread."
        ),
        "symptoms": [
            "White to gray powdery fungal coating on upper leaf surface",
            "Powdery patches may also appear on stems and petioles",
            "Affected leaves turn yellow, then brown",
            "Distorted or stunted new growth",
            "Premature leaf drop in severe cases"
        ],
        "treatment": [
            "Apply fungicides (sulfur, potassium bicarbonate, or neem oil)",
            "Use systemic fungicides (myclobutanil, trifloxystrobin) for severe cases",
            "Remove and dispose of heavily infected leaves",
            "Spray both upper and lower leaf surfaces thoroughly",
            "Apply spray in early morning or late evening to avoid leaf burn"
        ],
        "prevention": [
            "Plant powdery mildew-resistant squash varieties",
            "Ensure adequate plant spacing for good air circulation",
            "Avoid excessive nitrogen fertilization (promotes susceptible growth)",
            "Apply preventive neem oil or sulfur spray from early season",
            "Rotate crops and remove old plant debris after harvest"
        ]
    },

    # ─── STRAWBERRY ───────────────────────────────────────────
    "Strawberry_leaf": {
        "plant": "Strawberry",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This strawberry plant appears healthy. Healthy strawberry leaves are "
            "trifoliate, bright green, and slightly glossy with serrated margins."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Trifoliate leaves are bright green and glossy",
            "Plant shows healthy runner and crown development"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue your current strawberry care"
        ],
        "prevention": [
            "Renovate strawberry beds after harvest by mowing and thinning",
            "Water in the morning so foliage dries quickly",
            "Use straw or pine needle mulch under plants",
            "Replace plants every 3 years to maintain productivity",
            "Inspect for gray mold (botrytis) during wet fruiting weather"
        ]
    },

    # ─── TOMATO ───────────────────────────────────────────────
    "Tomato_Early_blight_leaf": {
        "plant": "Tomato",
        "disease": "Early Blight",
        "is_healthy": False,
        "description": (
            "Early Blight of tomato is caused by Alternaria solani. "
            "It is one of the most common tomato diseases, typically beginning on older lower leaves "
            "and moving upward through the plant."
        ),
        "symptoms": [
            "Brown to black spots with concentric rings creating a 'bulls-eye' pattern",
            "Spots appear first on older lower leaves",
            "Yellow tissue surrounding the lesions",
            "Leaves turn yellow and die, starting from the bottom up",
            "Stem lesions (collar rot) may occur near the soil line"
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, mancozeb, copper-based)",
            "Begin treatment at first sign of disease",
            "Repeat applications every 7–10 days",
            "Remove infected leaves and destroy them",
            "Stake plants to keep foliage off the ground"
        ],
        "prevention": [
            "Use disease-free certified seeds or transplants",
            "Plant resistant tomato varieties",
            "Rotate crops — do not plant tomatoes in the same spot for 2–3 years",
            "Mulch around plants to prevent soil splash",
            "Maintain adequate fertilization, especially calcium and potassium"
        ]
    },

    "Tomato_Septoria_leaf_spot": {
        "plant": "Tomato",
        "disease": "Septoria Leaf Spot",
        "is_healthy": False,
        "description": (
            "Septoria Leaf Spot is caused by the fungus Septoria lycopersici. "
            "It is one of the most common causes of defoliation in tomatoes and "
            "spreads rapidly in wet weather."
        ),
        "symptoms": [
            "Numerous small, circular spots (3–5mm) on leaves",
            "Spots have dark brown borders with gray-white centers",
            "Small dark specks (pycnidia) visible in center of spots",
            "Lower leaves affected first, disease moves upward",
            "Severe defoliation leaving plants bare"
        ],
        "treatment": [
            "Apply fungicides containing chlorothalonil, mancozeb, or copper",
            "Remove infected lower leaves and destroy them",
            "Avoid working with plants when wet to prevent spreading",
            "Repeat fungicide applications every 7–14 days"
        ],
        "prevention": [
            "Use disease-free seeds and certified transplants",
            "Practice 3-year crop rotation",
            "Stake or cage plants to improve air circulation",
            "Use drip irrigation instead of overhead watering",
            "Remove all plant debris at the end of the season"
        ]
    },

    "Tomato_leaf": {
        "plant": "Tomato",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This tomato plant appears healthy! Healthy tomato leaves are "
            "compound, deep green, and slightly hairy (pubescent). "
            "A healthy plant is a productive plant."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves are deep green and compound",
            "Plant structure is strong and upright"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Keep up the great gardening work!"
        ],
        "prevention": [
            "Water deeply but infrequently — tomatoes prefer consistent moisture",
            "Use mulch to prevent soil splash and retain moisture",
            "Support plants with cages or stakes early on",
            "Remove suckers for indeterminate varieties to focus energy on fruit",
            "Fertilize with tomato-specific fertilizer every 2–3 weeks"
        ]
    },

    "Tomato_leaf_bacterial_spot": {
        "plant": "Tomato",
        "disease": "Bacterial Spot",
        "is_healthy": False,
        "description": (
            "Bacterial Spot of tomato is caused by Xanthomonas vesicatoria. "
            "It is a serious disease in warm, rainy climates and can affect "
            "all above-ground parts of the plant including fruit."
        ),
        "symptoms": [
            "Small, water-soaked spots that turn dark brown with yellow halos",
            "Spots may have a greasy appearance on young leaves",
            "Lesions on fruit appear as raised, scab-like spots",
            "Severe defoliation in wet conditions",
            "Leaf spots may merge creating large necrotic areas"
        ],
        "treatment": [
            "Apply copper-based bactericides at first sign of disease",
            "Combine copper with mancozeb for improved effectiveness",
            "Remove and destroy severely infected plant parts",
            "Avoid working among wet plants",
            "Apply streptomycin if copper resistance is suspected"
        ],
        "prevention": [
            "Use certified disease-free seed and transplants",
            "Treat seed with hot water (52°C for 30 minutes) before planting",
            "Plant resistant tomato varieties where available",
            "Rotate crops — wait 2–3 years before planting tomatoes in same area",
            "Disinfect all tools and equipment with bleach solution"
        ]
    },

    "Tomato_leaf_late_blight": {
        "plant": "Tomato",
        "disease": "Late Blight",
        "is_healthy": False,
        "description": (
            "Late Blight of tomato is caused by Phytophthora infestans — the same pathogen "
            "responsible for the Irish Potato Famine. It is among the most destructive "
            "plant diseases and can destroy an entire crop within days under ideal conditions."
        ),
        "symptoms": [
            "Large, irregular, water-soaked, dark green to black lesions on leaves",
            "White, cottony mold on the underside of leaves in humid conditions",
            "Brown, greasy-looking lesions on stems",
            "Rapidly spreading — can kill the entire plant within a week",
            "Musty, rotting smell from infected tissue"
        ],
        "treatment": [
            "Apply fungicides immediately: mancozeb, chlorothalonil, or cymoxanil",
            "Use systemic fungicides (metalaxyl, dimethomorph) for active infection",
            "Remove and bag all infected plant parts — do NOT compost",
            "Destroy nearby infected potato plants as well",
            "Harvest green tomatoes if late blight is advancing rapidly"
        ],
        "prevention": [
            "Plant late-blight-resistant tomato varieties",
            "Avoid planting tomatoes near potatoes",
            "Apply preventive fungicides during cool, wet weather",
            "Use drip irrigation to keep foliage dry",
            "Remove all plant debris thoroughly at end of season"
        ]
    },

    "Tomato_leaf_mosaic_virus": {
        "plant": "Tomato",
        "disease": "Tomato Mosaic Virus (ToMV)",
        "is_healthy": False,
        "description": (
            "Tomato Mosaic Virus (ToMV) is a highly stable virus that can survive "
            "in soil and plant debris for years. It is mechanically transmitted through "
            "contact with infected plant sap on tools, hands, and clothing."
        ),
        "symptoms": [
            "Mosaic pattern of light and dark green on leaves",
            "Leaf distortion, curling, and 'fernleaf' malformation",
            "Stunted plant growth",
            "Mottled, misshapen, or discolored fruit",
            "Streaking on stems in severe cases"
        ],
        "treatment": [
            "There is NO chemical cure for viral diseases",
            "Remove and destroy infected plants immediately",
            "Do not compost infected material",
            "Control aphids and thrips which may spread other viruses",
            "Wash hands thoroughly before handling plants"
        ],
        "prevention": [
            "Use certified virus-free seeds and transplants",
            "Plant ToMV-resistant tomato varieties (look for 'ToM' resistance codes)",
            "Disinfect all tools with 10% bleach or 70% alcohol between plants",
            "Do not smoke near tomato plants (tobacco can carry the virus)",
            "Remove and destroy infected plants at first sign of mosaic symptoms"
        ]
    },

    "Tomato_leaf_yellow_virus": {
        "plant": "Tomato",
        "disease": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "is_healthy": False,
        "description": (
            "Tomato Yellow Leaf Curl Virus (TYLCV) is transmitted by the silverleaf whitefly "
            "(Bemisia tabaci). It is a major disease in tropical and subtropical regions "
            "and can cause complete crop loss if infection occurs early."
        ),
        "symptoms": [
            "Upward curling and cupping of leaves",
            "Yellowing (chlorosis) of leaf margins and between veins",
            "Stunted and bushy plant growth ('bunchy top' appearance)",
            "Flowers drop before setting fruit",
            "Severely infected plants produce little or no fruit"
        ],
        "treatment": [
            "No chemical cure for viral disease",
            "Control silverleaf whitefly populations immediately with insecticides",
            "Use systemic insecticides (imidacloprid, thiamethoxam) for whitefly control",
            "Remove and destroy severely infected plants",
            "Apply insecticidal soap or neem oil for organic whitefly control"
        ],
        "prevention": [
            "Plant TYLCV-resistant or tolerant tomato varieties",
            "Use reflective silver mulch to repel whiteflies",
            "Cover young transplants with insect-proof mesh (50-mesh)",
            "Remove weeds that serve as whitefly reservoirs",
            "Plant away from infected fields; monitor whitefly populations regularly"
        ]
    },

    "Tomato_mold_leaf": {
        "plant": "Tomato",
        "disease": "Leaf Mold (Tomato Leaf Mold)",
        "is_healthy": False,
        "description": (
            "Tomato Leaf Mold is caused by the fungus Passalora fulva (formerly Fulvia fulva). "
            "It primarily affects greenhouse tomatoes and thrives in high humidity (above 85%) "
            "and moderate temperatures."
        ),
        "symptoms": [
            "Pale green to yellow patches on upper leaf surface",
            "Olive-green to grayish-purple fuzzy mold on underside of leaves",
            "Affected leaves curl upward, then turn brown and die",
            "Disease starts on lower leaves and moves upward",
            "Reduced fruit set in heavily infected plants"
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, mancozeb, copper-based)",
            "Reduce greenhouse humidity below 85%",
            "Improve ventilation in greenhouses and polytunnels",
            "Remove infected leaves and dispose of them outside",
            "Apply fungicide sprays to both upper and lower leaf surfaces"
        ],
        "prevention": [
            "Plant leaf mold-resistant tomato varieties",
            "Maintain greenhouse relative humidity below 80%",
            "Space plants adequately and prune lower leaves for air flow",
            "Avoid overhead irrigation; use drip irrigation",
            "Disinfect greenhouse structures between growing seasons"
        ]
    },

    "Tomato_two_spotted_spider_mites_leaf": {
        "plant": "Tomato",
        "disease": "Two-Spotted Spider Mite Damage",
        "is_healthy": False,
        "description": (
            "Two-spotted spider mites (Tetranychus urticae) are tiny arachnids "
            "that feed on plant cells. They thrive in hot, dry conditions and can "
            "build up enormous populations very quickly, causing severe leaf damage."
        ),
        "symptoms": [
            "Tiny yellow or white stippling dots on upper leaf surface",
            "Leaves appear bronze, silvery, or bleached",
            "Fine webbing on leaf undersides and between leaves",
            "Leaves turn yellow, brown, and drop in severe infestations",
            "Tiny moving dots visible on leaf undersides with magnifying glass"
        ],
        "treatment": [
            "Apply miticides (abamectin, bifenazate, spiromesifen)",
            "Use insecticidal soap or neem oil for organic control",
            "Spray leaf undersides thoroughly where mites congregate",
            "Introduce predatory mites (Phytoseiulus persimilis) for biological control",
            "Strong water sprays on leaf undersides can dislodge mites"
        ],
        "prevention": [
            "Maintain adequate soil moisture — mites thrive in drought-stressed plants",
            "Avoid excessive nitrogen fertilization which promotes mite-favorable growth",
            "Inspect plants weekly, especially in hot, dry weather",
            "Eliminate dusty conditions around plants",
            "Avoid broad-spectrum insecticides that kill natural mite predators"
        ]
    },

    # ─── GRAPE ────────────────────────────────────────────────
    "grape_leaf": {
        "plant": "Grape",
        "disease": "Healthy",
        "is_healthy": True,
        "description": (
            "This grape plant appears healthy! Healthy grapevine leaves are large, "
            "palmately lobed, and deep green with distinctive veining. "
            "A healthy vine produces quality fruit."
        ),
        "symptoms": [
            "No disease symptoms detected",
            "Leaves are large, lobed, and deep green",
            "Vine shows vigorous healthy growth"
        ],
        "treatment": [
            "No treatment needed — plant is healthy!",
            "Continue your regular vineyard management practices"
        ],
        "prevention": [
            "Prune vines in late winter to manage canopy density",
            "Train vines on a trellis system for good sun exposure and air flow",
            "Apply dormant spray (lime sulfur or copper) in late winter",
            "Monitor for powdery mildew and downy mildew during the growing season",
            "Harvest grapes promptly when ripe to prevent botrytis"
        ]
    },

    "grape_leaf_black_rot": {
        "plant": "Grape",
        "disease": "Black Rot",
        "is_healthy": False,
        "description": (
            "Grape Black Rot is caused by the fungus Guignardia bidwellii. "
            "It is one of the most destructive diseases of grapes in the eastern United States, "
            "causing raisin-like mummified berries."
        ),
        "symptoms": [
            "Small, light brown circular spots on leaves with dark borders",
            "Tiny black fruiting bodies (pycnidia) visible inside leaf spots",
            "Brown lesions on young shoots and tendrils",
            "Infected berries turn brown, shrivel, and turn into hard black mummies",
            "Infected berries remain attached to cluster"
        ],
        "treatment": [
            "Apply fungicides (myclobutanil, mancozeb, captan) starting at bud break",
            "Critical spray period is from bud break through 4–6 weeks after bloom",
            "Remove and destroy mummified berries before they produce spores",
            "Prune out infected canes and shoots",
            "Improve canopy management to reduce humidity"
        ],
        "prevention": [
            "Plant black rot-resistant grape varieties",
            "Remove all mummified berries and infected debris in winter",
            "Train vines to promote good air circulation and quick drying",
            "Apply protective fungicide spray program from early spring",
            "Avoid planting in low-lying, frost-prone areas with poor air drainage"
        ]
    }
}


def get_disease_info(class_name):
    """
    Look up disease information for a given class name.

    Args:
        class_name (str): The predicted class name from the model
                          (e.g., 'Tomato_Early_blight_leaf')

    Returns:
        dict: Disease information dictionary with all details,
              or a default 'unknown' dict if class not found
    """
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]

    # ── If class is not found, return a generic response ──
    return {
        "plant": class_name.replace("_", " "),
        "disease": "Unknown",
        "is_healthy": False,
        "description": (
            "No specific information is available for this plant condition. "
            "Please consult a local agricultural extension officer or plant pathologist."
        ),
        "symptoms": ["Symptoms information not available for this class."],
        "treatment": ["Please consult an agricultural expert for treatment advice."],
        "prevention": ["Follow general good agricultural practices for disease prevention."]
    }


def get_all_class_names():
    """Return a list of all class names in the database."""
    return list(DISEASE_INFO.keys())


if __name__ == "__main__":
    # Quick test — print info for one disease
    info = get_disease_info("Tomato_Early_blight_leaf")
    print(f"Plant  : {info['plant']}")
    print(f"Disease: {info['disease']}")
    print(f"Healthy: {info['is_healthy']}")
    print(f"\nDescription:\n{info['description']}")
    print(f"\nSymptoms:")
    for s in info["symptoms"]:
        print(f"  - {s}")
