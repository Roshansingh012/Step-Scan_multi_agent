import numpy as np
import matplotlib.pyplot as plt
import io
import base64
from typing import Dict, Any

def generate_foot_pressure_data() -> Dict[str, Any]:
    """Simulate foot pressure data from sensors."""
    pressure_map = np.zeros((10, 10))
    # Heel region
    pressure_map[7:10, 3:7] = np.random.uniform(70, 95, (3,4))
    # Forefoot region
    pressure_map[0:4, 2:8] = np.random.uniform(60, 85, (4,6))
    # Arch region - low pressure
    pressure_map[4:7, 3:7] = np.random.uniform(15, 35, (3,4))
    # Add noise
    pressure_map += np.random.normal(0, 3, (10,10))
    pressure_map = np.clip(pressure_map, 0, 100)
    
    return {
        "pressure_map": pressure_map.tolist(),
        "max_pressure": float(np.max(pressure_map)),
        "avg_pressure": float(np.mean(pressure_map)),
        "left_right_balance": float(np.mean(pressure_map[:, :5]) - np.mean(pressure_map[:, 5:])),
        "arch_pressure": float(np.mean(pressure_map[4:7, 3:7])),
        "timestamp": "2025-04-08T10:00:00Z"
    }

def generate_heatmap_image(pressure_data: Dict[str, Any]) -> str:
    """Generate base64 encoded heatmap image."""
    pressure_map = np.array(pressure_data["pressure_map"])
    plt.figure(figsize=(8, 6))
    plt.imshow(pressure_map, cmap='hot', interpolation='bilinear', aspect='auto')
    plt.colorbar(label='Pressure (arbitrary units)')
    plt.title('StepScan - Foot Pressure Distribution Heatmap')
    plt.xlabel('Lateral -> Medial')
    plt.ylabel('Heel -> Toe')
    plt.contour(pressure_map, colors='white', alpha=0.5)
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    return img_base64

def detect_foot_imbalance(pressure_data: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze pressure data for flat foot and imbalance."""
    arch_pressure = pressure_data["arch_pressure"]
    left_right_balance = pressure_data["left_right_balance"]
    
    is_flat_foot = arch_pressure > 45
    if arch_pressure <= 45:
        flat_foot_severity = "none"
    elif arch_pressure <= 60:
        flat_foot_severity = "mild"
    elif arch_pressure <= 75:
        flat_foot_severity = "moderate"
    else:
        flat_foot_severity = "severe"
    
    is_imbalanced = abs(left_right_balance) > 10
    if left_right_balance > 10:
        imbalance_direction = "left"
    elif left_right_balance < -10:
        imbalance_direction = "right"
    else:
        imbalance_direction = "balanced"
    
    diagnosis = {
        "flat_foot": is_flat_foot,
        "flat_foot_severity": flat_foot_severity,
        "imbalance_detected": is_imbalanced,
        "imbalance_direction": imbalance_direction,
        "arch_pressure": arch_pressure,
        "balance_score": left_right_balance,
        "recommendations": []
    }
    
    if is_flat_foot:
        diagnosis["recommendations"].append(f"Flat foot detected ({flat_foot_severity}). Consider arch support insoles.")
    if is_imbalanced:
        diagnosis["recommendations"].append(f"Pressure imbalance toward {imbalance_direction} side. Focus on strengthening opposite leg.")
    
    return diagnosis

def get_exercise_recommendations(diagnosis: Dict[str, Any]) -> list:
    """Generate exercise suggestions based on diagnosis."""
    exercises = []
    if diagnosis["flat_foot"]:
        exercises.extend([
            {"name": "Short Foot Exercise", "description": "While sitting, draw ball of foot toward heel without curling toes. Hold 5 sec, repeat 10x.", "duration": "2 minutes"},
            {"name": "Towel Curls", "description": "Place towel on floor, curl it toward you using only your toes.", "duration": "3 minutes"},
            {"name": "Heel Raises", "description": "Stand, slowly raise heels off ground, hold 2 sec, lower slowly.", "duration": "3 minutes"}
        ])
    if diagnosis["imbalance_detected"]:
        opposite = "right" if diagnosis["imbalance_direction"] == "left" else "left"
        exercises.extend([
            {"name": f"Single-Leg Stance on {opposite.capitalize()} Foot", "description": f"Stand on {opposite} foot for 30 seconds.", "duration": "2 minutes"},
            {"name": "Calf Raises (Uneven)", "description": f"Perform calf raises with more weight on {opposite} side.", "duration": "3 minutes"}
        ])
    if not exercises:
        exercises.append({"name": "Maintenance Routine", "description": "Regular walking and toe yoga to maintain foot health.", "duration": "5 minutes"})
    return exercises