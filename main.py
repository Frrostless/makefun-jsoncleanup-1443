"""JSON Cleanup Sprint entry program (revision 4, functional).

Writes the JavaScript program text below to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five implementation variants are committed as successive
revisions, champion last.
"""

import os

PROGRAM = """\
const { readFileSync } = require('node:fs');

function clean(records) {
  const firstById = records.reduce((byId, record) => {
    if (!byId.has(record.id)) byId.set(record.id, record);
    return byId;
  }, new Map());
  return [...firstById.values()]
    .sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
}

const records = JSON.parse(readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(clean(records)) + '\\n');
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)
    print(PROGRAM, end="")


if __name__ == "__main__":
    main()
