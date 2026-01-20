import sys
from pathlib import Path

from agent.graph import run_concall_graph


def main():
    if len(sys.argv) < 2:
        print("Usage: python run_agent.py <path_to_concall_pdf>")
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    if not pdf_path.exists():
        print(f"Error: file not found: {pdf_path}")
        sys.exit(1)

    print("[LangGraph] Running concall analysis...")
    report = run_concall_graph(str(pdf_path), model="gemma:2b")

    print("\n===== FINAL ANALYSIS =====\n")
    print(report)


if __name__ == "__main__":
    main()
