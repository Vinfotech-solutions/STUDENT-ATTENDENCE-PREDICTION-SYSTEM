from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv

BASE = Path(__file__).resolve().parents[2]

def main():
    rows = read_csv(BASE / "data" / "processed" / "students_clean.csv")
    attendances = [float(r["past_attendance_pct"]) for r in rows]
    commutes = [float(r["commute_km"]) for r in rows]

    print("=== STUDENT ATTENDANCE EXPLORATORY DATA ANALYSIS ===")
    print(f"Total Cohort Size : {len(rows)}")
    print(f"Mean Attendance   : {sum(attendances)/len(attendances):.2f}%")
    print(f"Min Attendance    : {min(attendances):.2f}%")
    print(f"Max Attendance    : {max(attendances):.2f}%")
    print(f"Mean Commute Dist : {sum(commutes)/len(commutes):.2f} km")

    at_risk = sum(1 for a in attendances if a < 75.0)
    print(f"Currently At-Risk (<75%) : {at_risk} ({at_risk/len(rows)*100:.1f}%)")

if __name__ == "__main__":
    main()
