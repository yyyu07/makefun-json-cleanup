"""JSON Cleanup Sprint entry.

Writes a Node.js 22 program (stdlib only) to /output/entry.txt.
The program reads a JSON array of objects from stdin, keeps the
first record for each id, sorts survivors by ascending numeric id,
and writes the resulting JSON array to stdout.
"""

NODE_PROGRAM = """// JSON Cleanup Sprint
// Keep the first record for each id, then sort by numeric id.
// One pass with a Map dedupes in O(n); sorting survivors is O(k log k).
let input = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => { input += chunk; });
process.stdin.on('end', () => {
  const text = input.trim();
  const records = text ? JSON.parse(text) : [];
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }
  const survivors = [...firstById.values()];
  // Sign-safe numeric comparator: exact even for large safe integers.
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(survivors));
});
"""


def main() -> None:
    assert 1 <= len(NODE_PROGRAM) <= 1000, len(NODE_PROGRAM)
    print(NODE_PROGRAM, end="")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(NODE_PROGRAM)
    except OSError:
        pass


if __name__ == "__main__":
    main()
