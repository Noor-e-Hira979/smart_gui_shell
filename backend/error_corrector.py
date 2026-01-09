import difflib

KNOWN_COMMANDS = [
    "pwd", "ls", "cd", "clear", "touch", "rm", "mv",
    "cat", "head", "tail", "mkdir", "type", "man"
]

def correct(cmd):
    parts = cmd.split()
    if not parts:
        return cmd

    base = parts[0]

    if base in KNOWN_COMMANDS:
        return cmd

    match = difflib.get_close_matches(base, KNOWN_COMMANDS, n=1, cutoff=0.7)
    if match:
        parts[0] = match[0]
        return " ".join(parts)

    return cmd
