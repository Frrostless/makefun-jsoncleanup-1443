"""JSON Cleanup Sprint entry program (revision 1, Set + filter).

Writes the JavaScript program text below to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five implementation variants are committed as successive
revisions, champion last.
"""

import os

PROGRAM = """\
const fs = require('node:fs');

const records = JSON.parse(fs.readFileSync(0, 'utf8'));
const seen = new Set();
const kept = records.filter((record) => {
  if (seen.has(record.id)) return false;
  seen.add(record.id);
  return true;
});
kept.sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(kept) + '\\n');
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)
    print(PROGRAM, end="")


if __name__ == "__main__":
    main()
