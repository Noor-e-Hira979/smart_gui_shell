# macros.py
import json
import os

MACRO_FILE = "../data/macros.json"

def load_macros():
    if not os.path.exists(MACRO_FILE):
        return {}
    with open(MACRO_FILE, "r") as f:
        return json.load(f)

def save_macros(macros):
    os.makedirs("data", exist_ok=True)
    with open(MACRO_FILE, "w") as f:
        json.dump(macros, f, indent=4)

def define_macro(cmd):
    # macro name = command
    try:
        _, rest = cmd.split("macro", 1)
        name, value = rest.split("=", 1)
        name = name.strip()
        value = value.strip()

        macros = load_macros()
        macros[name] = value
        save_macros(macros)

        return f"Macro '{name}' defined"
    except:
        return "❌ Usage: macro name = command"

def expand_macro(cmd):
    macros = load_macros()
    return macros.get(cmd, cmd)
