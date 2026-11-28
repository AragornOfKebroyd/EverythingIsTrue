from pathlib import Path
import json
import random
import re

template = Path("bug.leantemplate").read_text()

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


Path("Generated.lean").write_text(template)