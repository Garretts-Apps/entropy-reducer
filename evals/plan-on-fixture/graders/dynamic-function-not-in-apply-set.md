---
type: regex
pattern: '^#+[ \t]*Apply set\b[^\n]*\n(?:(?!#)[^\n]*\n)*?\|[ \t]*\d+[ \t]*\|[^\n]*export_ndjson'
flags: mi
match: not_contains
---
