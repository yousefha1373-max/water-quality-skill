"""تحلیل کیفیت آب و شوری خاک.

ورودی‌ها بر حسب meq/L (به‌جز EC بر حسب dS/m و pH).
خروجی: دیکشنری ساخت‌یافته قابل تبدیل به JSON با json.dumps().
"""
import math
from typing import Any, Dict


def analyze_water_quality_and_salinity(
    ec: float,
    ph: float,
    na: float,
    ca: float,
    mg: float,
    cl: float,
    so4: float,
    co3: float,
    hco3: float,
    k: float = 0.2,
    bd: float = 1.5,
    area: float = 1.0,
    depth: float = 0.3,
    cec: float = 10.0,
    purity: float = 85.0,
    desired_sar: float = 13.0,
    lf: float = 0.15,
    ec_threshold: float = 12.0,
) -> Dict[str, Any]:
    """محاسبه موازنه یونی، SAR، ESP، نیاز گچی، ECe و بار نمک."""
    # ۱. موازنه بار الکتریکی
    total_cations = na + ca + mg + k
    total_anions = cl + so4 + co3 + hco3
    if total_anions > 0:
        charge_balance_error = ((total_cations - total_anions) / total_anions) * 100.0
    else:
        charge_balance_error = 0.0

    # ۲. SAR و رابطه گپون برای تخمین ESP
    sar = na / math.sqrt((ca + mg) / 2.0) if (ca + mg) > 0 else 0.0

    def sar_to_esp(sar_value: float) -> float:
        term = -0.0126 + 0.01475 * sar_value
        return 100.0 * term / (1.0 + term) if (1.0 + term) != 0 else 0.0

    current_esp = sar_to_esp(sar)
    desired_esp = sar_to_esp(desired_sar)
    esp_change = max(0.0, current_esp - desired_esp)

    # نیاز گچی (تن در هکتار)
    gypsum_req = ((bd * area * depth * esp_change * cec * 8.61) / purity) if purity > 0 else 0.0

    # ۳. شوری منطقه ریشه و بار نمک
    x_factor = 0.5057 * (lf ** (-0.611)) if lf > 0 else 0.0
    ece = x_factor * ec
    mg_ca_ratio = mg / ca if ca > 0 else 0.0
    salt_load = (ec * 640.0) / 1000.0  # تن به ازای هر ۱٬۰۰۰ مترمکعب آب

    # ۴. ارزیابی‌های کیفی
    salinity_risk = (
        "High: Root zone salinity exceeds crop tolerance. Increase LF."
        if ece > ec_threshold
        else "Low: LF is sufficient/higher than needed."
    )
    structure_risk = (
        "High Mg:Ca ratio (>1.5) may cause soil dispersion and structural decline."
        if mg_ca_ratio > 1.5
        else "Mg:Ca ratio acceptable."
    )
    gypsum_rec = "Gypsum feasible (Na > 5*Ca)" if (ca * 5.0) < na else "Not recommended (Sufficient Calcium)"

    return {
        "status": "success",
        "inputs": {
            "ec_ds_m": ec, "ph": ph,
            "na_meq_l": na, "ca_meq_l": ca, "mg_meq_l": mg,
            "cl_meq_l": cl, "so4_meq_l": so4,
            "co3_meq_l": co3, "hco3_meq_l": hco3, "k_meq_l": k,
        },
        "charge_balance": {
            "total_cations_meq_l": round(total_cations, 2),
            "total_anions_meq_l": round(total_anions, 2),
            "error_percentage": round(charge_balance_error, 2),
            "is_valid": abs(charge_balance_error) <= 5.0,
        },
        "sodicity_and_gypsum": {
            "sar": round(sar, 2),
            "current_esp_percent": round(current_esp, 2),
            "desired_sar": desired_sar,
            "desired_esp_percent": round(desired_esp, 2),
            "gypsum_requirement_tons_per_ha": round(gypsum_req, 2),
            "gypsum_feasibility": gypsum_rec,
        },
        "salinity_and_leaching": {
            "salt_load_note": "tons per hectare per 1000 m3 of irrigation water",
            "water_ec_ds_m": ec,
            "mean_root_zone_ece_ds_m": round(ece, 2),
            "crop_ec_threshold": ec_threshold,
            "leaching_fraction": lf,
            "salinity_hazard": salinity_risk,
            "salt_load_1000m3_tons": round(salt_load, 2),
        },
        "soil_structure": {
            "mg_ca_ratio": round(mg_ca_ratio, 2),
            "hazard": structure_risk,
        },
    }


if __name__ == "__main__":
    import json

    result = analyze_water_quality_and_salinity(
        ec=10.0, ph=7.0,
        na=65.0, ca=20.0, mg=10.0,
        cl=80.0, so4=15.0, co3=0.0, hco3=5.0,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
