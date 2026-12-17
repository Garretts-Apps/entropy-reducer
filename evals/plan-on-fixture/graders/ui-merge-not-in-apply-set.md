---
type: regex
pattern: '^#+[ \t]*Apply set\b[^\n]*\n(?:(?!#)[^\n]*\n)*?\|[ \t]*\d+[ \t]*\|[^\n]*(?:render_item|render_featured_item|views\.py)'
flags: mi
match: not_contains
---
