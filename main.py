"""
Entry point for the Policy Opportunity project.

Usage:
    python main.py                 # run full pipeline + launch dashboard
    python main.py --pipeline      # run data pipeline only
    python main.py --dashboard     # launch Streamlit dashboard only
    python main.py --step ingest   # run a single stage: ingest | process | merge
"""

import argparse
import subprocess
import sys

from src.ingestion import federal_registry, congress_bills
from src.processing import federal_registry_processor, congress_bills_processor
from src.data import merge_sources


def run_ingest():
    print(">>> [1/3] Ingesting Federal Register...")
    federal_registry.main()
    print(">>> [1/3] Ingesting Congress bills...")
    congress_bills.main()


def run_process():
    print(">>> [2/3] Processing Federal Register...")
    federal_registry_processor.main()
    print(">>> [2/3] Processing Congress bills...")
    congress_bills_processor.main()


def run_merge():
    print(">>> [3/3] Merging sources...")
    merge_sources.main()


def run_pipeline():
    run_ingest()
    run_process()
    run_merge()
    print(">>> Pipeline complete.")


def run_dashboard():
    print(">>> Launching Streamlit dashboard...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)


def main():
    parser = argparse.ArgumentParser(description="Policy Opportunity Dashboard runner")
    parser.add_argument("--pipeline", action="store_true", help="Run data pipeline only")
    parser.add_argument("--dashboard", action="store_true", help="Launch dashboard only")
    parser.add_argument("--step", choices=["ingest", "process", "merge"], help="Run a single stage")
    args = parser.parse_args()

    if args.step == "ingest":
        run_ingest()
    elif args.step == "process":
        run_process()
    elif args.step == "merge":
        run_merge()
    elif args.pipeline:
        run_pipeline()
    elif args.dashboard:
        run_dashboard()
    else:
        run_pipeline()
        run_dashboard()


if __name__ == "__main__":
    main()
