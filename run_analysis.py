
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    "check_data.py",
    "eda.py",
    "evidence.py",
    "verify_hypotheses.py",
    "update_findings_log.py",
    "holdout_check.py",
    "investigate_previous_cancellations.py",
    "plot_previous_cancellation_shift.py",
    "update_h4_assessment.py",
]


def main():
    print("=" * 70)
    print("CANCELSCOPE - COMPLETE ANALYSIS PIPELINE")
    print("=" * 70)

    data_file = PROJECT_DIR / "data" / "hotels.csv"

    if not data_file.exists():
        print("\nERROR: Dataset not found:")
        print(data_file)
        print("\nDownload hotels.csv into the data folder first.")
        sys.exit(1)

    (PROJECT_DIR / "figures").mkdir(exist_ok=True)

    for index, script in enumerate(SCRIPTS, start=1):
        script_path = PROJECT_DIR / script

        if not script_path.exists():
            print(f"\nERROR: Missing script: {script}")
            sys.exit(1)

        print("\n" + "=" * 70)
        print(f"STEP {index}/{len(SCRIPTS)}: {script}")
        print("=" * 70)

        result = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=PROJECT_DIR
        )

        if result.returncode != 0:
            print(f"\nPIPELINE FAILED at: {script}")
            print(f"Exit code: {result.returncode}")
            sys.exit(result.returncode)

    print("\n" + "=" * 70)
    print("CANCELSCOPE PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 70)

    print("\nGenerated outputs:")
    print("- Data quality audit")
    print("- Exploratory analysis and figures")
    print("- Statistical evidence")
    print("- AI hypothesis verification")
    print("- 2017 holdout evaluation")
    print("- Previous-cancellation investigation")
    print("- Updated findings log")

    print("\nCheck the figures/ directory and EDA_REPORT.md.")


if __name__ == "__main__":
    main()
