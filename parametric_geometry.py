#!/usr/bin/env python3
"""
parametric_geometry.py
Lead Biomimetic Architect: Parametric CAD Math & Tolerancing Engine

This script verifies, models, and outputs mechanical metrics for Project Armadillo V3,
ensuring perfect mathematical alignment between Three.js visual simulation, 
physical CAD modeling (Fusion 360/SolidWorks), and CNC/3D-print manufacturing.
"""

import math
from typing import Dict, Any

# Non-negotiable constitutional and specifications baselines
SPEC_LIMITS = {
    "overlap_ratio_target": 0.30,
    "baseline_scale_depth_mm": 45.0,
    "expected_overlap_depth_mm": 13.5,
    "track_gauge_width_mm": 70.0,
    "max_self_locking_taper_deg": 8.5,
    "sweat_friction_coefficient": 0.15,
    "nominal_clearance_gap_mm": 0.50,
    "clearance_tolerance_mm": 0.05,
    "target_poissons_ratio": -0.42,
    "peak_g_force_deceleration": 275.0,
    "max_rotational_velocity_rad_sec": 24.0
}

def verify_kinematics_and_overlap(scale_depth: float, overlap_depth: float) -> Dict[str, Any]:
    """Validates scale overlap ratio matching concentric rolling limits."""
    actual_ratio = overlap_depth / scale_depth
    compliant = abs(actual_ratio - SPEC_LIMITS["overlap_ratio_target"]) < 1e-4
    return {
        "scale_depth_mm": scale_depth,
        "overlap_depth_mm": overlap_depth,
        "actual_ratio": round(actual_ratio, 4),
        "compliant": compliant,
        "status": "PASS" if compliant else "FAIL: Must be exactly 30% overlap ratio"
    }

def verify_self_locking_angle(taper_angle_deg: float, mu: float = None) -> Dict[str, Any]:
    """
    Enforces the lubrication boundary friction rule (θ <= tan^-1(μ)).
    Determines if the track chevron rails self-lock under dynamic oblique impact.
    """
    if mu is None:
        mu = SPEC_LIMITS["sweat_friction_coefficient"]
        
    # Boundary friction limit angle in radians, then converted to degrees
    max_theta_rad = math.atan(mu)
    max_theta_deg = math.degrees(max_theta_rad)
    
    compliant = taper_angle_deg <= max_theta_deg and taper_angle_deg <= SPEC_LIMITS["max_self_locking_taper_deg"]
    
    return {
        "taper_angle_deg": taper_angle_deg,
        "boundary_friction_coefficient_mu": mu,
        "friction_angle_limit_deg": round(max_theta_deg, 3),
        "compliant": compliant,
        "status": "PASS" if compliant else f"FAIL: Jamming angle exceeds friction limit of {max_theta_deg:.2f}°"
    }

def calculate_auxetic_track_contraction(longitudinal_strain: float) -> Dict[str, Any]:
    """
    Calculates transverse track gauge narrowing based on negative Poisson's ratio (v = -0.42).
    As the helmet rolls front-to-back (compression), the sagittal gauge contracts synclastically.
    """
    poissons_ratio = SPEC_LIMITS["target_poissons_ratio"]
    initial_gauge = SPEC_LIMITS["track_gauge_width_mm"]
    
    # Transverse strain (lateral contraction)
    # ε_transverse = -ν * ε_longitudinal
    # Under compression (negative strain), the auxetic core contracts (negative strain)
    transverse_strain = poissons_ratio * longitudinal_strain
    final_gauge = initial_gauge * (1.0 + transverse_strain)
    
    return {
        "longitudinal_compression_strain": longitudinal_strain,
        "target_poissons_ratio_nu": poissons_ratio,
        "initial_gauge_width_mm": initial_gauge,
        "calculated_transverse_strain": round(transverse_strain, 4),
        "final_gauge_width_mm": round(final_gauge, 3),
        "gauge_reduction_mm": round(initial_gauge - final_gauge, 3)
    }

def verify_clearance_tolerances(clearance_mm: float) -> Dict[str, Any]:
    """Ensures sliding carriage rails maintain precise macro-clearance under normal wear."""
    nominal = SPEC_LIMITS["nominal_clearance_gap_mm"]
    tol = SPEC_LIMITS["clearance_tolerance_mm"]
    
    compliant = (nominal - tol) <= clearance_mm <= (nominal + tol)
    
    return {
        "measured_clearance_mm": clearance_mm,
        "tolerance_band": f"{nominal - tol:.2f} mm to {nominal + tol:.2f} mm",
        "compliant": compliant,
        "status": "PASS" if compliant else "FAIL: Out of mechanical sliding tolerance bounds"
    }

def run_parametric_audit() -> Dict[str, Any]:
    """Runs a complete mathematical engineering sweep of the Project Armadillo V3 CAD parameters."""
    print("======================================================================")
    print("      PROJECT ARMADILLO V3: PARAMETRIC CAD SPECIFICATION AUDIT")
    print("======================================================================")
    
    overlap_audit = verify_kinematics_and_overlap(45.0, 13.5)
    print(f"1. Overlap Parameters: Ratio={overlap_audit['actual_ratio']*100}% | Status={overlap_audit['status']}")
    
    locking_audit = verify_self_locking_angle(8.0) # Evaluated at 8.0 degree design angle
    print(f"2. Self-Locking Angle: Angle={locking_audit['taper_angle_deg']}° | Friction Limit={locking_audit['friction_angle_limit_deg']}° | Status={locking_audit['status']}")
    
    tolerance_audit = verify_clearance_tolerances(0.52) # Simulated nominal wear measurement
    print(f"3. Sliding Clearance: Clear={tolerance_audit['measured_clearance_mm']}mm | Band={tolerance_audit['tolerance_band']} | Status={tolerance_audit['status']}")
    
    # Evaluate retracting auxetic gauge narrowing under 35% compression strain
    auxetic_audit = calculate_auxetic_track_contraction(0.35)
    print(f"4. Auxetic Contraction (35% compression):")
    print(f"   - Nominal Gauge: {auxetic_audit['initial_gauge_width_mm']} mm")
    print(f"   - Narrowed Gauge: {auxetic_audit['final_gauge_width_mm']} mm (Contraction = -{auxetic_audit['gauge_reduction_mm']} mm)")
    
    system_compliant = overlap_audit["compliant"] and locking_audit["compliant"] and tolerance_audit["compliant"]
    print("----------------------------------------------------------------------")
    if system_compliant:
        print("🟢 OVERALL GEOMETRIC SPECIFICATION STATUS: FULLY COMPLIANT 🟢")
    else:
        print("🚨 OVERALL GEOMETRIC SPECIFICATION STATUS: CONSTRAINTS BREACHED 🚨")
    print("======================================================================\n")
    
    return {
        "overlap": overlap_audit,
        "locking": locking_audit,
        "clearance": tolerance_audit,
        "auxetic": auxetic_audit,
        "overall_compliance": system_compliant
    }

if __name__ == "__main__":
    run_parametric_audit()
