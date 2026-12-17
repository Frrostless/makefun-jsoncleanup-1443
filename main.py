"""JSON Cleanup Sprint entry program (revision 3, streaming stdin).

Writes the JavaScript program text below to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Five implementation variants are committed as successive
revisions, champion last.
"""

import os

PROGRAM = """\
// JSON cleanup: first record per id wins, then sort by numeric id.
let input = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => { input += chunk; });
process.stdin.on('end', () => {
  const records = JSON.parse(input);
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const cleaned = [...firstById.values()]
    .sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(cleaned) + '\\n');
});
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)
    print(PROGRAM, end="")


if __name__ == "__main__":
    main()
