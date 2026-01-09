import subprocess
import os

# 🔹 Global persistent working directory
CURRENT_DIR = os.getcwd()

def translate_command(cmd):
    """
    Translate Linux-like commands to Windows equivalents
    """
    parts = cmd.strip().split()
    if not parts:
        return cmd

    base = parts[0]

    # ---- DIRECTORY ----
    if base == "pwd":
        return "cd"

    if base == "ls":
        return "dir"

    # ---- FILE ----
    if base == "clear":
        return "cls"

    if base == "touch" and len(parts) > 1:
        return f"type nul > {parts[1]}"

    if base == "rm" and len(parts) > 1:
        return f"del {parts[1]}"

    if base == "mv" and len(parts) > 2:
        return f"move {parts[1]} {parts[2]}"

    # ---- VIEW ----
    if base == "cat" and len(parts) > 1:
        return f"type {parts[1]}"

    # -------- VIEW FILE --------
    if base == "head":
    # head file.txt  OR  head -n 5 file.txt
        if len(parts) == 2:
            return f"powershell Get-Content {parts[1]} -TotalCount 10"
        if len(parts) == 4 and parts[1] == "-n":
            return f"powershell Get-Content {parts[3]} -TotalCount {parts[2]}"

    if base == "tail":
    # tail file.txt  OR  tail -n 5 file.txt
        if len(parts) == 2:
            return f"powershell Get-Content {parts[1]} -Tail 10"
        if len(parts) == 4 and parts[1] == "-n":
            return f"powershell Get-Content {parts[3]} -Tail {parts[2]}"


    # ---- OPEN FILE ----
    if base == "type" and len(parts) > 1:
        return f"notepad {parts[1]}"

    if base == "man":
        return "help"

    return cmd


def execute(cmd):
    """
    Execute command while preserving directory state
    """
    global CURRENT_DIR

    parts = cmd.strip().split()

    # ✅ Handle cd internally
    if parts and parts[0] == "cd":
        try:
            if len(parts) == 1:
                return CURRENT_DIR

            target = parts[1]

            if target == "..":
                CURRENT_DIR = os.path.dirname(CURRENT_DIR)
            else:
                CURRENT_DIR = os.path.abspath(os.path.join(CURRENT_DIR, target))

            os.chdir(CURRENT_DIR)
            return CURRENT_DIR

        except Exception as e:
            return f"Directory error: {e}"

    try:
        translated = translate_command(cmd)
        output = subprocess.check_output(
            translated,
            shell=True,
            cwd=CURRENT_DIR,
            stderr=subprocess.STDOUT,
            text=True
        )
        return output.strip() if output else "(no output)"

    except subprocess.CalledProcessError as e:
        return e.output.strip()
