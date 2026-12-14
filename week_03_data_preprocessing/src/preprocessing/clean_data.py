from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "students.csv")
    cleaned = []
    for r in raw:
        past = max(0.0, min(100.0, float(r["past_attendance_pct"])))
        study = max(0.0, float(r["study_hours"]))
        assign = max(0.0, min(100.0, float(r["assignment_pct"])))
        commute = max(0.0, float(r["commute_km"]))
        score = max(0.0, min(100.0, float(r["internal_score"])))

        cleaned.append({
            "student_id": r["student_id"].strip(),
            "name": r["name"].strip(),
            "past_attendance_pct": f"{past:.1f}",
            "study_hours": f"{study:.1f}",
            "assignment_pct": f"{assign:.1f}",
            "commute_km": f"{commute:.1f}",
            "internal_score": f"{score:.1f}",
        })
    write_csv(BASE / "data" / "processed" / "students_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/students_clean.csv")

if __name__ == "__main__":
    clean_data()
