SAFE_MODE = True

DANGEROUS = [
    "rm", "rm -rf", "del", "del /f",
    "shutdown", "reboot", "format", "mkfs"
]

def is_safe(cmd):
    if not SAFE_MODE:
        return True
    cmd = cmd.lower()
    return not any(d in cmd for d in DANGEROUS)

def toggle_safe_mode():
    global SAFE_MODE
    SAFE_MODE = not SAFE_MODE
    return SAFE_MODE
