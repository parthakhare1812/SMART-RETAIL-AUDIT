import json

def audit_shelf(detections, planogram_path):
    with open(planogram_path) as f:
        planogram = json.load(f)
    
    alerts = []
    # detections format: [[x_min, y_min, x_max, y_max, confidence, class_id], ...]
    
    for slot in planogram['expected_layout']:
        x_start, x_end = slot['x_range']
        # Find products within this slot's horizontal range
        products_in_slot = [d for d in detections if x_start <= (d[0] + d[2])/2 <= x_end]
        
        if not products_in_slot:
            alerts.append(f"OOS: {slot['product_name']} is missing from Slot {slot['slot']}!")
        else:
            # Check if any detected product in this slot is the WRONG type
            misplaced = [p for p in products_in_slot if int(p[5]) != slot['class_id']]
            if misplaced:
                alerts.append(f"MISPLACED: Found wrong item in {slot['product_name']}'s spot.")
                
    return alerts