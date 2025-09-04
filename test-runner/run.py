import argparse
import os
import sys
import time
import requests


BACKEND_URL = os.getenv("VITE_API_BASE", os.getenv("BACKEND_URL", "http://backend:8000"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", choices=["api", "ui", "integration", "robotics"], required=True)
    parser.add_argument("--filter", default="")
    args = parser.parse_args()

    run_id = int(os.getenv("RUN_ID", "0"))

    # Build pytest command
    tests_path = "tests/api_tests" if args.suite == "api" else "tests/ui_tests"
    pytest_args = [
        "-q",
        tests_path,
        "-n",
        "auto",
        "--maxfail=1",
    ]
    if args.filter:
        pytest_args += ["-k", args.filter]

    print(f"[runner] Starting pytest with args: {pytest_args}")
    start = time.time()
    code = os.system(f"pytest {' '.join(pytest_args)}")
    duration_ms = int((time.time() - start) * 1000)

    if run_id:
        # Minimal callback to backend with synthetic run-level result
        try:
            requests.post(
                f"{BACKEND_URL}/api/v1/internal/results",
                params={
                    "run_id": run_id,
                    "case_id": None,
                    "status": "passed" if code == 0 else "failed",
                    "duration_ms": duration_ms,
                    "raw_log_path": f"/logs/{args.suite}/run_{run_id}.log",
                },
                timeout=10,
            )
        except Exception as e:
            print(f"[runner] Callback error: {e}")

    return 0 if code == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

