---
name: Template-Engine
description: Use when building or fixing a template engine, string interpolation, mustache or Jinja style tags, code generation from text, or output escaping (şablon motoru). Not for frontend components with state, nor for just using an existing template library.
---

# Template Engine

## Core model

A template is a program written inside out: **text is the default and code is the exception.** Split it into text and tags, check the nesting, then either walk the tree or compile it to a host function. Compile once, render many times.

Two dangers never go away. Template text is code, so it must not come from users. Values are data, so they must be escaped for the place they land in.

## Build order

1. **Tokenise** with a non-greedy split that keeps the tags. Prove: joining the tokens gives the template back; two tags on one line are two tokens.
2. **Substitute names.** Prove: quotes, backslashes, newlines and braces in plain text come out byte for byte.
3. **Escape by default,** with an explicit raw marker. Prove: `<script>` in a value is inert.
4. **Dotted access and filters.** Prove: works for an attribute, a key and a missing name.
5. **Blocks with a stack:** if, else, for. Prove: each wrong nesting raises an error with its line.
6. **Compile to a function,** if speed matters. Prove: same output as the tree walk.
7. **Includes, inheritance, whitespace control.** Prove: an include cycle is an error.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| Generated code breaks on `"` or `\` | Text pasted into source | Emit it with the host's literal encoder (`repr`, `JSON.stringify`) |
| Output in the wrong order | Buffered text not flushed before a block | Flush before each control tag |
| `{{ format(x) }}` treated as a `for` | Statements guessed by keyword | Different tags for statements and expressions |
| Tag with `%` or `>` in it is not found | Tag pattern forbids those characters | Non-greedy match up to the closing tag |
| Expression over two lines missed | Matching line by line | Let the dot match newlines |
| A variable named like an internal one breaks | Shared names in generated code | Prefix the names from the context |
| Loop variable demanded from the context | All names unpacked at the top | Resolve names by scope: a loop name hides the context value only inside its loop |
| Unclosed `if` accepted | Stack not checked at the end | Check at the end, and on each closing tag |
| Missing name gives a raw host error | Lookup errors not wrapped | One template error with name and line |
| Value runs as script | No escaping, or HTML escaping inside a script, URL or attribute | Escape for the context; quote attributes |
| Double-escaped `&amp;amp;` | Escaped twice | Mark safe strings with a type |

### Safety

Compiling a user's template gives the user your process. If users must write templates, offer a small language without calls or attribute access, and limit loops and output size. Never put parameter names into generated source without checking them against an identifier pattern that covers the full name.

## Invariants

- The block stack is empty after compiling.
- Rendering never changes the context.
- Same template and data give the same bytes.

## Prove it

- [ ] Literal text with quotes, backslashes, braces, CRLF and non-English letters
- [ ] Every syntax error, with its line number
- [ ] Hostile values in text, attribute, URL and script positions
- [ ] Same result as an established engine on the shared subset
- [ ] Empty list, nested loops, missing keys

## Beyond templates

- Decide early what depends only on syntax, late what depends on data.
- When you generate code, let one builder own indentation and quoting. Joining strings by hand is how injection starts, in SQL and shell too.

Worked examples by language: [references/tutorials.md](references/tutorials.md).
