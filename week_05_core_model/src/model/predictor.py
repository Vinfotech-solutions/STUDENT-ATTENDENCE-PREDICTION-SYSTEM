from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))

def predict_attendance(past_att: float, study_hrs: float, assign_pct: float, commute: float, internal: float):
    pred = (0.50 * past_att) + (2.0 * study_hrs) + (0.25 * assign_pct) - (0.40 * commute) + (0.15 * internal)
    pred = max(10.0, min(100.0, round(pred, 1)))

    if pred >= 80.0:
        status = "Safe"
        badge = "badge-success"
    elif pred >= 75.0:
        status = "Warning"
        badge = "badge-warning"
    else:
        status = "Critical At-Risk"
        badge = "badge-danger"

    return {
        "predicted_attendance": pred,
        "status": status,
        "badge": badge,
        "recommendation": "Eligible for examinations." if pred >= 75.0 else "Mandatory faculty counseling advised."
    }

def main():
    print("=== Student Attendance Prediction CLI ===")
    past = float(input("Enter past attendance % (e.g. 78): ") or 78)
    study = float(input("Enter daily study hours (e.g. 3): ") or 3)
    assign = float(input("Enter assignment completion % (e.g. 70): ") or 70)
    commute = float(input("Enter commute distance in km (e.g. 15): ") or 15)
    internal = float(input("Enter internal marks (e.g. 65): ") or 65)

    res = predict_attendance(past, study, assign, commute, internal)
    print(f"\nResult: Predicted Attendance = {res['predicted_attendance']}% | Status = {res['status']}")
    print(f"Action: {res['recommendation']}")

if __name__ == "__main__":
    main()
