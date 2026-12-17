"""JSON Cleanup Sprint entry program (revision 5, champion).

Writes the JavaScript program text below to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five implementation variants are committed as successive
revisions, champion last: one pass, first record per id,
explicit numeric comparator, every field preserved.
"""

import os

PROGRAM = """\
// JSON cleanup: keep the first record for each id, sort the
// survivors by ascending numeric id, preserve every field.
const fs = require('node:fs');

const input = fs.readFileSync(0, 'utf8').trim();
const records = input === '' ? [] : JSON.parse(input);

// One pass: index the first record seen for each id. Later
// duplicates are dropped whole, whatever data they carry.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids numerically, never as strings, so negatives and
// large safe integers order correctly.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0);

process.stdout.write(JSON.stringify(cleaned) + '\\n');
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)
    print(PROGRAM, end="")


if __name__ == "__main__":
    main()
