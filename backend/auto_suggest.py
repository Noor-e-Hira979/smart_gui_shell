COMMANDS = [
    "pwd", "ls", "dir", "cd", "mkdir", "touch",
    "rm", "clear", "echo", "type"
]

def suggest(q):
    return [c for c in COMMANDS if c.startswith(q)]
