import argparse
import re
from pathlib import Path
import json
import random

ROOT = Path(__file__).resolve().parent
TEMPLATE_FILE = ROOT / "bug.leantemplate"

def replace_names(template: str) -> str:
    # read in JSON file with replacements
    replacements = json.loads(Path("bindings.json").read_text())

    placeholders = {}
    for prefix, number in re.findall(r"\$([A-Z])(\d+)\$", template):
        placeholders.setdefault(prefix, set()).add(int(number))

    for prefix, indices in placeholders.items():
        if prefix == "N":
            for index in indices:
                if index == 1:
                    template = template.replace(f"$N{index}$", "78670")
                elif index == 2:
                    template = template.replace(f"$N{index}$", f"24083")
            continue
        if prefix not in replacements:
            raise ValueError(f"No replacements found for placeholder prefix '{prefix}'")
        # shuffle replacements[prefix]

        options = list(replacements[prefix])
        if (len(options) < max(indices)):
            raise ValueError(f"Not enough replacements for placeholder prefix '{prefix}': "
                            f"found {len(options)}, needed {max(indices)}")
        random.shuffle(options)
        for index in indices:
            template = template.replace(f"${prefix}{index}$", options[index - 1])
    return template


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a Lean proof file from a statement.")
    parser.add_argument("--statement", required=True, help="Lean proposition to prove")
    parser.add_argument("--name", required=True, help="Lean theorem name")
    parser.add_argument("--imports", required=False, help="Comma-separated list of Lean imports")
    parser.add_argument("--preamble", required=False, type=Path, help="File including the preamble to include in the generated Lean file")
    parser.add_argument("--output", required=True, type=Path, help="Output .lean file")
    parser.add_argument("--disprove", action="store_true", help="Generate a proof of the proposition's negation")
    parser.add_argument("--template", type=Path, default=TEMPLATE_FILE, help="Lean template file")
    args = parser.parse_args()

    
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*", args.name):
        parser.error("--name must be a Lean identifier")

    text = args.template.read_text()
    
    if args.disprove:
        statement = f"¬({args.statement})"
        name = f"not_{args.name}"
    else:
        statement = args.statement
        name = args.name
    text = text.replace("__STATEMENT__", statement)
    text = text.replace("__NAME__", name)
    text = replace_names(text)

    if args.imports:
        imports = [imp.strip() for imp in args.imports.split(",")]
        imports_text = "\n".join(imports)
        text = text.replace("__IMPORTS__", imports_text)
    else:
        text = text.replace("__IMPORTS__", "")

    if args.preamble:
        preamble_text = args.preamble.read_text()
        text = text.replace("__PREAMBLE__", preamble_text)
    else:
        text = text.replace("__PREAMBLE__", "")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)


if __name__ == "__main__":
    main()
