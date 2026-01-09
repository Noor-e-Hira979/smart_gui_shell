from command_executor import execute
from history import save_history
from analytics import record_usage
from safe_mode import is_safe
from error_corrector import correct
from macros import expand_macro, define_macro

def run_command(cmd):
    cmd = cmd.strip()
    if not cmd:
        return ""

    # Save history & analytics
    save_history(cmd)
    record_usage(cmd)

    # 📌 Define macro
    if cmd.startswith("macro"):
        return define_macro(cmd)

    # 🔁 Expand macro (if exists)
    cmd = expand_macro(cmd)

    # 🧠 Auto-correct
    corrected = correct(cmd)

    # 🛡 Safe Mode check
    if not is_safe(corrected):
        return "❌ Blocked by Safe Mode"

    # ⚙ Execute command
    return execute(corrected)