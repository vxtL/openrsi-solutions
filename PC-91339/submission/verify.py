"""Run the local exact calculations using Python 3.9+ and the standard library."""
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    names = (
        "construction", "denominators", "reduction", "rows", "seams",
        "valuation_check", "geometry_regular", "geometry_special",
        "geometry_kernel", "length9",
    )
    if sys.version_info < (3, 9):
        raise SystemExit("Use Python 3.9 or later.")
    for name in names:
        print(f"\n=== {name} ===", flush=True)
        subprocess.run(
            [sys.executable, "-E", "-B", "-s", str(root / "checks" / (name + ".py"))],
            cwd=root / "checks", check=True,
        )
    print("\nAll ten computations passed. See CHECKS.md for their scope.")


if __name__ == "__main__":
    main()
