import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TEMPLATE_FILE = ROOT / "template.leantemplate"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a Lean proof file from a statement.")
    parser.add_argument("--statement", required=True, help="Lean proposition to prove")
    parser.add_argument("--name", required=True, help="Lean theorem name")
    parser.add_argument("--output", required=True, type=Path, help="Output .lean file")
    parser.add_argument("--disprove", action="store_true", help="Generate a proof of the proposition's negation")
    parser.add_argument("--template", type=Path, default=TEMPLATE_FILE, help="Lean template file")
    args = parser.parse_args()

    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*", args.name):
        parser.error("--name must be a Lean identifier")

    text = args.template.read_text()
    text = text.replace("__STATEMENT__", args.statement)
    text = text.replace("__NAME__", args.name)
    text = text.replace("__PROOF_COMMAND__", "magic_disprove" if args.disprove else "magic_prove")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)


if __name__ == "__main__":
    main()
