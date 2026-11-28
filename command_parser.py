
def normalize_command(command):
    command = command.lower().strip()

    aliases = {
        "minimise": "minimize",
        "maximise": "maximize"
    }

    words = command.split()

    normalized = []

    for word in words:
        normalized.append(aliases.get(word, word))

    return " ".join(normalized)

def normalize_name(name):
    return "".join(name.lower().split())