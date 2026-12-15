"""Quick Fix, Three Days Later — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 280 characters).

Escalation is the whole gag: patch to config to migration to rewrite, each step a familiar trapdoor. 'The migration has opinions' personifies the moment the codebase fights back. Ending on 'Send snacks' turns a status update into a distress flare, which is exactly the voice of day three.
"""
import os

# Why this status update is built the way it is:
# - It is dated day three, so the quick fix has already
#   outlived its name before the sentence even starts.
# - Each clause escalates one trapdoor deeper: patch,
#   then config, then migration, then full rewrite.
# - Giving the migration opinions personifies the exact
#   moment a codebase starts fighting back.
# - The snack request converts a dry status post into
#   a distress flare the whole team can rally behind.
# - Short clauses keep the rhythm of bad news arriving
#   one surprise at a time.
LINE = "Day 3 of the 'quick fix': the one-line patch needed a new config, the config needed a migration, and the migration has opinions. We are now rewriting the module. Send snacks."
# Gate from the competition rules: entry.txt, 1-280 characters, UTF-8.
GATE = 280


def write_entry(line, out_dir):
    """Validate the status line against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 280-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
