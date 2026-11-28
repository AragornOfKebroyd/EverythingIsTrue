TEMPLATE_FILE = "template.leantemplate"
STATEMENT_PLACEHOLDER = "__STATEMENT__"
STATEMENT_NAME_PLACEHOLDER = "__NAME__"
OUTPUT_FILE = "out.lean"

statement = input("Enter statement: ")
name = input("Enter statement name: ")

with open(TEMPLATE_FILE, "r") as f:
    text = f.read()

text = text.replace(STATEMENT_PLACEHOLDER, statement)
text = text.replace(STATEMENT_NAME_PLACEHOLDER, name)

# TODO obfuscation, etc

with open(OUTPUT_FILE, "w") as f:
    f.write(text)
