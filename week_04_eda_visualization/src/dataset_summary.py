from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "students.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} student attendance records.")
    avg_past = sum(float(r['past_attendance_pct']) for r in rows) / len(rows)
    print(f"Average Past Attendance: {avg_past:.1f}%")
    long_commutes = sum(1 for r in rows if float(r['commute_km']) > 15)
    print(f"Students with long commute (>15km): {long_commutes}")

if __name__ == '__main__':
    main()
