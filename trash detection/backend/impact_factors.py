"""
Environmental Impact Factors for Underwater Trash
Maps trash categories to their environmental impact information
"""

# Impact factors for different trash categories
# Weights: Toxicity (40%), Decomposition (35%), Marine Risk (25%)
IMPACT_FACTORS = {
    "plastic_bottle": {
        "name": "Plastic Bottle",
        "decomposition_time": "450 years",
        "toxicity_score": 75,
        "decomposition_score": 90,
        "marine_risk_score": 80,
        "source": "Shoreline Litter / Tourism",
        "prevention": "Focus on Public Awareness Campaigns and Beach Waste Audits.",
        "description": "High-impact plastic posing a severe threat of microplastic fragmentation and marine life ingestion, with a 450-year estimated decomposition period.",
        "effects": ["Releases toxic chemicals", "Ingestion risk", "Microplastic pollution"]
    },
    "plastic_bag": {
        "name": "Plastic Bag",
        "decomposition_time": "20-1000 years",
        "toxicity_score": 60,
        "decomposition_score": 95,
        "marine_risk_score": 100,
        "source": "Shoreline Litter / Retail",
        "prevention": "Focus on Public Awareness Campaigns and biodegradable alternatives.",
        "description": "Critical threat to sea turtles due to high suffocation risk and resemblance to jellyfish.",
        "effects": ["Suffocation of marine mammals", "Ingestion leads to starvation", "Smothers coral reefs"]
    },
    "plastic_container": {
        "name": "Plastic Container",
        "decomposition_time": "50-80 years",
        "toxicity_score": 70,
        "decomposition_score": 60,
        "marine_risk_score": 75,
        "source": "Residential Runoff / Food Industry",
        "prevention": "Focus on Urban Waste Management Audits and storm drain filtration.",
        "description": "Moderate persistence but high chemical leaching potential; frequently breaks down into ingestible microplastics.",
        "effects": ["Chemical leaching (BPA)", "Microplastic generation", "Ingestion by fish"]
    },
    "metal_can": {
        "name": "Metal Can",
        "decomposition_time": "50-200 years",
        "toxicity_score": 40,
        "decomposition_score": 50,
        "marine_risk_score": 60,
        "source": "Shoreline Litter / Marine Traffic",
        "prevention": "Focus on Public Awareness Campaigns and localized recycling programs.",
        "description": "Poses physical injury risks to marine life through sharp edges and localized contamination.",
        "effects": ["Cuts and injuries", "Heavy metal contamination", "Entrapment"]
    },
    "glass_bottle": {
        "name": "Glass Bottle",
        "decomposition_time": "1 million years",
        "toxicity_score": 10,
        "decomposition_score": 100,
        "marine_risk_score": 40,
        "source": "Shoreline Litter / Tourism",
        "prevention": "Focus on Public Awareness Campaigns and container deposit schemes.",
        "description": "Biologically inert but persists indefinitely; fragmentation creates physical hazards.",
        "effects": ["Sharp fragments cause injuries", "Habitat disruption", "Physical hazard"]
    },
    "fishing_gear": {
        "name": "Fishing Gear",
        "decomposition_time": "600 years",
        "toxicity_score": 50,
        "decomposition_score": 95,
        "marine_risk_score": 100,
        "source": "Fishing Industry",
        "prevention": "Focus on Gear Tagging Policies and Ghost Net Retrieval Programs.",
        "description": "Critical 'Ghost Fishing' threat; actively traps and kills marine life for decades.",
        "effects": ["Entanglement and drowning", "Continuous ghost fishing", "Coral reef damage"]
    },
    "rubber": {
        "name": "Rubber Items",
        "decomposition_time": "50-80 years",
        "toxicity_score": 80,
        "decomposition_score": 60,
        "marine_risk_score": 50,
        "source": "Residential Runoff / Automotive",
        "prevention": "Focus on Storm Drain Filter Implementation and industrial recycling.",
        "description": "Releases toxic additives and heavy metals; potential ingestion hazard.",
        "effects": ["Chemical leaching", "Ingestion by marine life", "Smothers benthic organisms"]
    },
    "fabric": {
        "name": "Fabric/Cloth",
        "decomposition_time": "1-200 years",
        "toxicity_score": 40,
        "decomposition_score": 40,
        "marine_risk_score": 50,
        "source": "Residential Runoff / Wastewater",
        "prevention": "Focus on Storm Drain Filter Implementation and wastewater treatment upgrades.",
        "description": "Significant source of microfiber pollution; synthetic blends persist.",
        "effects": ["Microfiber pollution", "Entanglement hazard", "Dye contamination"]
    },
    "paper": {
        "name": "Paper/Cardboard",
        "decomposition_time": "2-6 weeks",
        "toxicity_score": 10,
        "decomposition_score": 5,
        "marine_risk_score": 10,
        "source": "Shoreline Litter / Urban Runoff",
        "prevention": "Focus on Public Awareness Campaigns and street cleaning.",
        "description": "Low-impact material that decomposes rapidly with minimal threat.",
        "effects": ["Minimal environmental harm", "Safe for most marine life"]
    },
    "styrofoam": {
        "name": "Styrofoam",
        "decomposition_time": "500+ years",
        "toxicity_score": 90,
        "decomposition_score": 95,
        "marine_risk_score": 90,
        "source": "Shoreline Litter / Food Service",
        "prevention": "Focus on Public Awareness Campaigns and biodegradable alternatives.",
        "description": "High-priority pollutant; fragments easily into toxic microplastics.",
        "effects": ["Easily ingested", "Toxic chemical release", "Blocks digestive systems"]
    },
    "cigarette": {
        "name": "Cigarette Butt",
        "decomposition_time": "1-5 years",
        "toxicity_score": 95,
        "decomposition_score": 20,
        "marine_risk_score": 70,
        "source": "Shoreline Litter / Urban Runoff",
        "prevention": "Focus on Public Awareness Campaigns and cigarette disposal infrastructure.",
        "description": "Extremely toxic point-source pollution; leaches concentrated chemicals.",
        "effects": ["Highly toxic", "Ingested by fish", "Chemical contamination"]
    },
    "unknown": {
        "name": "Unidentified Trash",
        "decomposition_time": "Variable",
        "toxicity_score": 50,
        "decomposition_score": 50,
        "marine_risk_score": 50,
        "source": "Unknown",
        "prevention": "Focus on Survey and Identification.",
        "description": "Unidentified debris poses unknown risks; further classification required.",
        "effects": ["Potential physical hazard", "Unknown chemical risks"]
    },
    "bio": {
        "name": "Biological Organism",
        "decomposition_time": "N/A",
        "toxicity_score": 0,
        "decomposition_score": 0,
        "marine_risk_score": 0,
        "source": "Natural Ecology",
        "prevention": "N/A (No intervention needed. Focus remains on human-generated debris.)",
        "description": "No Environmental Impact. Classified as a native biological organism. This object poses no threat of toxicity, entanglement, or long-term persistence in the marine environment.",
        "effects": ["None", "Part of ecosystem"]
    },
    "rov": {
        "name": "ROV (Non-Debris Man-Made Object)",
        "decomposition_time": "N/A",
        "toxicity_score": 0,
        "decomposition_score": 0,
        "marine_risk_score": 0,
        "source": "Scientific/Research Equipment / Infrastructure",
        "prevention": "N/A (No intervention needed. Focus remains solely on harmful marine debris.)",
        "description": "No Environmental Impact. Classified as a non-debris, man-made object (e.g., scientific equipment, sensor). It is intentionally placed in the environment and poses no threat of pollution.",
        "effects": ["None", "Scientific Purpose"]
    }
}

# Map YOLO class names (trash_*) to impact keys
CLASS_MAPPING = {
    "trash_bag": "plastic_bag",
    "trash_bottle": "plastic_bottle",
    "trash_can": "metal_can",
    "trash_cardboard": "paper",
    "trash_cloth": "fabric",
    "trash_container": "plastic_container",
    "trash_cup": "plastic_container",
    "trash_fabric": "fabric",
    "trash_fishing_gear": "fishing_gear",
    "trash_glass": "glass_bottle",
    "trash_metal": "metal_can",
    "trash_net": "fishing_gear",
    "trash_paper": "paper",
    "trash_plastic": "plastic_container", # Fallback for generic plastic
    "trash_rope": "fishing_gear",
    "trash_rubber": "rubber",
    "trash_snack_wrapper": "plastic_bag", # Similar impact
    "trash_straw": "plastic_container",
    "trash_styrofoam": "styrofoam",
    "trash_tire": "rubber",
    "trash_unknown_instance": "unknown",
    "trash_wreckage": "unknown",
    # Specific Overrides
    "plastic": "plastic_container",
    "rov": "rov",
    "bio": "bio"
}

def calculate_eis(toxicity, decomposition, risk):
    """
    Calculate Environmental Impact Score (0-100)
    Weighted Average: Tox(40%) + Decomp(35%) + Risk(25%)
    """
    score = (toxicity * 0.40) + (decomposition * 0.35) + (risk * 0.25)
    return round(score, 1)

def get_threat_level(eis_score):
    """Derive threat level from EIS score"""
    if eis_score >= 80: return "Critical"
    if eis_score >= 60: return "High"
    if eis_score >= 40: return "Moderate"
    return "Low"

def get_impact_factor(class_name):
    """
    Get impact factor information for a detected trash class
    """
    # Normalize class name
    class_key = class_name.lower().replace(" ", "_").replace("-", "_")
    
    # Resolve key
    data = IMPACT_FACTORS["unknown"]
    if class_key in CLASS_MAPPING:
        data = IMPACT_FACTORS[CLASS_MAPPING[class_key]]
    elif class_key in IMPACT_FACTORS:
        data = IMPACT_FACTORS[class_key]
    else:
        # Try partial matches
        for key in IMPACT_FACTORS:
            if key in class_key or class_key in key:
                data = IMPACT_FACTORS[key]
                break
    
    # Calculate derived metrics
    eis = calculate_eis(
        data.get("toxicity_score", 50),
        data.get("decomposition_score", 50),
        data.get("marine_risk_score", 50)
    )
    
    # Return enriched dictionary (maintaining compatibility)
    return {
        **data,
        "eis_score": eis,
        "impact_score": round(eis / 10, 1), # Backward compat (0-10)
        "threat_level": get_threat_level(eis), # Backward compat
        "sps_info": {
            "source": data.get("source", "Unknown"),
            "prevention": data.get("prevention", "Requires further analysis.")
        }
    }

def get_all_categories():
    """Get list of all trash categories"""
    return list(IMPACT_FACTORS.keys())

def get_impact_summary(detections):
    """
    Generate overall impact summary for multiple detections
    """
    if not detections:
        return {
            "total_items": 0,
            "average_eis": 0,
            "threat_level": "None",
            "message": "No trash detected"
        }
    
    total_eis = 0
    threat_levels = {"Critical": 0, "High": 0, "Moderate": 0, "Low": 0, "Unknown": 0}
    
    for detection in detections:
        # detection['impact_factor'] is already enriched by get_impact_factor in detector.py
        if 'impact_factor' in detection and 'eis_score' in detection['impact_factor']:
            eis = detection['impact_factor']['eis_score']
            threat = detection['impact_factor']['threat_level']
        else:
            impact = get_impact_factor(detection.get("class", "unknown"))
            eis = impact['eis_score']
            threat = impact['threat_level']
            
        total_eis += eis
        if threat in threat_levels:
            threat_levels[threat] += 1
        else:
            threat_levels["Unknown"] += 1
    
    avg_eis = round(total_eis / len(detections), 1)
    
    # Determine overall threat based on avg EIS
    overall_threat = get_threat_level(avg_eis)
    
    return {
        "total_items": len(detections),
        "average_eis": avg_eis,
        "threat_level": overall_threat,
        "breakdown": threat_levels,
        "message": f"Detected {len(detections)} items with {overall_threat.lower()} environmental threat (Avg EIS: {avg_eis})"
    }
