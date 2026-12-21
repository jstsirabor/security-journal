# 🧰 The Complete Regex Note (Security Edition)

## 0. Python’s Two Main Tools

| Function | What it returns | When to use |
|---|---|---|
| `re.search(pattern, text)` | First **Match object** anywhere in text, or `None` | “Does this exist? Give me the first one + groups.” |
| `re.findall(pattern, text)` | List of **all non-overlapping matches** (empty list if none) | “Grab every matching thing.” |

**Getting data from `search`:**
```python
m = re.search(r"user=(\S+)", "login user=alice")
if m:
    print(m.group(0))  # full match: "user=alice"
    print(m.group(1))  # Group 1:     "alice"
```
⚠️ Always check `if m:` before calling `.group()` — if there's no match, `m` is `None` and `.group()` crashes with `AttributeError`.

**The `re.findall` capture-group trap:**
```python
# 0 groups → list of full matches
re.findall(r"\d+", "ports 80 and 443")                 # ['80', '443']

# 1 group  → list of group 1 strings
re.findall(r"user=(\S+)", "user=alice user=bob")       # ['alice', 'bob']

# 2+ groups → list of tuples of groups
re.findall(r"(\w+)=(\w+)", "user=alice ip=10")         # [('user', 'alice'), ('ip', '10')]
```
If you only want full matches, make internal groups **non-capturing**: `(?:...)`.

---

## 1. Level 1: Literals & Shorthands

Ordinary characters match themselves.

| Pattern | Matches | Example match |
|---|---|---|
| `admin` | exact literal text `admin` | `admin` (not `administrator`, not `root`) |
| `\d` | one digit `0-9` | `5` (not `55`) |
| `\w` | one word char: `a-z`, `A-Z`, `0-9`, `_` | `a`, `Z`, `7`, `_` |
| `\s` | one whitespace: space, tab, newline | ` `, `\t` |
| `.` | **any single character** (except newline by default) | `a`, `9`, `!`, `.` |

**Escape when you mean literal:**
- `\.` = literal dot (otherwise `.` = any char)
- `\[` `\]` = literal brackets (otherwise `[]` = character class)
- `\(` `\)` = literal parentheses
- `\\` = literal backslash

⚠️ **Spaces are literal characters.** Regex does not ignore spaces like human eyes do:
- `Failed password` matches one space.
- `Failed  password` (two spaces) does **not** match it.
- To allow flexible whitespace: `\s+`.
- ⚠️ Caveat: `\s` includes newlines. If you want only horizontal space on one line, use `[ \t]+`.

---

## 2. Level 2: Alternation & Groups

### OR `|`
```regex
Failed|Accepted
```
Matches `Failed` or `Accepted`.

### ⚠️ The Selfish Pipe (Precedence Trap)
`Failed|Accepted password` is parsed as:
`(Failed)` OR `(Accepted password)`
— so it matches the lone word `Failed` without `password`.

Fix by grouping:
```regex
(Failed|Accepted) password
```

Same trap with anchors:
- `^Failed|Accepted$` = `(^Failed)` OR `(Accepted$)` ❌
- `^(?:Failed|Accepted)$` = whole line is either word ✅

### Capture vs Non-Capture

| Syntax | Purpose | Saves a group? |
|---|---|---|
| `(...)` | Group + **capture** | Yes (Group 1, 2, …) |
| `(?:...)` | Group only | No |

Example:
```regex
(Failed|Accepted) password
```
Group 1 = `Failed` or `Accepted`.

Cleaner if you don’t need the word:
```regex
(?:Failed|Accepted) password
```

### Case-Insensitive Flag
Put `(?i)` at the very start:
```regex
(?i)(?:failed|accepted) password
```
Matches `Failed`, `FAILED`, `failed`, etc.

---

## 3. Level 3: Quantifiers (Repetition)

Quantifiers attach to **the thing immediately before them**.

| Quantifier | Meaning |
|---|---|
| `+` | 1 or more |
| `*` | 0 or more |
| `?` | 0 or 1 (optional) |
| `{3}` | exactly 3 |
| `{1,3}` | between 1 and 3 |
| `{2,}` | 2 or more |

Examples:
- `\d+` → `5`, `22`, `443`, `9999`
- `\d{3}` → `443`, `808` (not `44`, not `4433`)
- `\d{1,3}` → `5`, `50`, `255`
- `colou?r` → `color` or `colour`

### Optional Capture Group: `None` vs `""`
Compare:
```regex
((?::\d+)?)
```
Outer capture group **always participates** → when port is missing, Group 1 = `""` (empty string).

```regex
(?::(\d+))?
```
Whole non-capturing wrapper is optional → when port is missing, Group 1 = `None` (unmatched).
Also, the colon is outside the capture, so port present = Group 1 = `"8080"` (digits only), not `":8080"`.

**Rule:** If an optional field should be `None` when absent, put `?` on a wrapper around the capturing group: `(?::(\d+))?`.

### Greedy vs Lazy
By default, `*` and `+` are **greedy** — they grab as much as possible.

Line:
```text
user=admin, ip=10.0.0.5, role=root
```
- `user=(.*),` → captures `admin, ip=10.0.0.5` (stops at **last** comma) 🐍
- `user=(.*?),` → captures `admin` (stops at **first** comma) ✅

Lazy forms: `*?`, `+?`, `??`.

Even better for delimiter-bounded fields: **negated class**:
```regex
user=([^,]+),
```
Means “one or more characters that are not commas.” Clearer and doesn’t need backtracking.

---

## 4. Level 4: Character Classes

`[...]` = exactly one character from the set.

| Pattern | Matches exactly one… |
|---|---|
| `[abc]` | `a`, `b`, or `c` |
| `[a-z]` | lowercase letter |
| `[A-Z]` | uppercase letter |
| `[0-9]` | digit |
| `[A-Za-z0-9]` | letter or digit |
| `[0-9a-fA-F]` | hexadecimal digit |
| `[^0-9]` | any character **except** digit |

⚠️ **ASCII gap bug:** `[A-z]` includes `[ \ ] ^ _ \`` between `Z` and `a`. Always write `[A-Za-z]`.

⚠️ **`^` negation only works at the very start** of the class:
- `[^0-9]` = not a digit
- `[0-9^]` = digit or literal `^`

⚠️ **Inside `[]`, most metacharacters become literal** (`.`, `*`, `+`, `?`, `()`), except `\`, `]`, `^`, `-`:
- `[\w\.-]` = word char, dot, or hyphen. (Dot is already literal inside `[]`; escaping it is harmless.)
- If `-` is at the end (`[a-z-]`), it’s literal.

---

## 5. Level 5: Boundaries & Anchors

| Symbol | Meaning |
|---|---|
| `^` | start of string/line |
| `$` | end of string/line |
| `\b` | word boundary (between word char and non-word char) |

### `\b` in practice
IPv4:
```regex
\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}
```
On text `1234.5.6.7`, it matches `234.5.6.7` — wrong partial grab.

With boundaries:
```regex
\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b
```
Now it only grabs standalone IP-shaped strings.

⚠️ What `\b` does **not** do:
- It does not validate numbers (`999.999.999.999` still matches).
- On `999.1.2.3.4`, it can still match `999.1.2.3` (because `.` before `4` is a non-word char → boundary). Real octet validation must be done in code or stricter regex.

### Anchors: entire line vs substring
- `^Failed` = line **starts with** `Failed`
- `Failed$` = line **ends with** `Failed`
- `^Failed$` = line is **exactly** `Failed`

Only add `$` when the task says “whole line / nothing after.” Adding unnecessary anchors breaks substring matching.

---

## 6. Level 6: Real-World Security Patterns

### A. Standard IPv4 (with boundaries)
```regex
\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b
```
- `\d{1,3}` = octet 1–3 digits
- `\.` = literal dot
- `\b` = no glued digits/letters around it

### B. Hex Byte & MAC Address
- One hex digit: `[0-9a-fA-F]`
- One byte: `[0-9a-fA-F]{2}`
- Two bytes with colon: `[0-9a-fA-F]{2}:[0-9a-fA-F]{2}`
- Full MAC:
```regex
^(?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}$
```
`(?:...){5}` = five “byte + colon” chunks, plus final byte without trailing colon.

### C. Bracket Log Prefix
Line starts with literal `[ERROR]` + whitespace + `Failed`:
```regex
^\[ERROR\]\s+Failed
```
- `\[` `\]` escape brackets so they aren’t character class delimiters.
- No `$` because the line continues after `Failed`.

### D. The “invalid user” SSH Log Trap
Lines:
```text
Failed password for admin from 10.0.0.5
Failed password for invalid user admin from 10.0.0.5
```
Naive `Failed password for (\w+) from` breaks on line 2 because `(\w+)` grabs `invalid`, then expects `from` but sees `user`.

Fix with optional non-capturing phrase:
```regex
Failed password for (?:invalid user )?(\S+) from (\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)
```
- `(?:invalid user )?` = optional, not captured, includes trailing space.
- `(\S+)` = Group 1 username (stops at whitespace).
- `( ... )` = Group 2 IP with boundaries.

### E. Space-Delimited Optional Fields (`None` vs `""`)
Lines:
```text
login ok user=alice
login ok user=alice mfa=123456
```
Pattern:
```regex
^login ok user=(\S+)(?: mfa=(\d+))?$
```
- `[^,]+` would be wrong here: no comma exists, so it would eat `alice mfa=123456`.
- `\S+` stops at the space.
- Group 2 = `123456` or `None`.

### F. Optional Port, Digits Only
```regex
connect (\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)(?::(\d+))?
```
- Port present: `connect 10.0.0.5:8080` → G1 = `10.0.0.5`, G2 = `8080`
- Port absent: `connect 10.0.0.5` → G1 = `10.0.0.5`, G2 = `None`

### G. The URL Pattern from the Screenshot
```python
url = re.findall(r"https?://[\w\.-]+(?::\d+)?(?:/[\w\.-]*)*(?:\?[\w=&]*)?", text)
```
Broken into 5 blocks:

1. `https?://` — `http://` or `https://`
2. `[\w\.-]+` — host: letters, digits, underscore, dot, hyphen
3. `(?::\d+)?` — optional port `:8080`
4. `(?:/[\w\.-]*)*` — zero or more path chunks like `/v3/users`
5. `(?:\?[\w=&]*)?` — optional query like `?user=admin`

**What it gets right:**
- Uses non-capturing groups, so `re.findall` returns URLs (strings), not tuples.
- Handles scheme, host, port, path, and query in order.

**The trailing-period bug:**
On:
```text
Check out http://example.com.
```
Block 2 `[\w\.-]+` allows `.`, so it swallows the sentence period → `http://example.com.`

On:
```text
http://192.168.1.50/login?user=admin.
```
Block 5 `[\w=&]*` does **not** allow `.`, so it stops before the period. That was accidental, not fixed by design.

**Why regex alone struggles here:** a `.` is valid inside a domain (`example.com`) and filename (`/index.html`), but a `.` at the very end can be sentence punctuation. Regex has no grammar understanding.

**Practical fixes:**
1. **Strip trailing punctuation in code after matching:**
   ```python
   url.rstrip(".,;:!?)")
   ```
   Usually the cleanest for log parsing.
2. **Regex lookbehind at the end** (fixed-width, works in Python `re`):
   ```regex
   https?://[\w\.-]+(?::\d+)?(?:/[\w\.-]*)*(?:\?[\w=&]*)?(?<![.,;:!?])
   ```
   `(?<![.,;:!?])` says: the character immediately before the end of the match must **not** be one of those punctuation marks. If the host greedy grabbed `example.com.`, the lookbehind fails and regex backtracks one char to end at `example.com`.
3. **Exclude whitespace and punctuation cleanly for general URLs:**
   ```regex
   https?://[^\s"'<>]+(?<![.,;:!?])
   ```
   Broader and simpler for messy text, still needs care with parentheses/brackets in prose.

---

## 7. Common Traps Checklist (Your Personal Bug List)

1. `\w+` matches **any** word (`root`, `12345`) — not the exact word `admin`.
2. `.` matches any character — use `\.` for literal dot.
3. `Failed|Accepted password` — pipe is selfish; wrap with `(?:Failed|Accepted)`.
4. `^Failed|Accepted$` — anchors only apply to one branch; use `^(?:Failed|Accepted)$`.
5. `[A-z]` includes `[ \ ] ^ _ \`` — write `[A-Za-z]`.
6. Spaces are literal — don’t add/remove them accidentally.
7. Don’t overbuild: add `\b`, `^`, `$`, `\s+`, or extra context only when the task asks.
8. `$` only when the whole line must end there — not for “starts with.”
9. `[^,]+` stops at comma; `\S+` stops at whitespace. Match the actual delimiter.
10. `((?::\d+)?)` gives `""` when missing; `(?::(\d+))?` gives digits or `None`.
11. `(?::\d+)?` is non-capturing — no Group 2 exists if you need the port saved.
12. `\s+` can match newlines — use `[ \t]+` for same-line spaces/tabs.
13. `re.findall` with 1 group returns group contents; with 2+ groups returns tuples.
14. Greedy `.*` gobbles to the last delimiter — use lazy `.*?` or negated `[^x]+`.
15. Always guard `re.search` before `.group()`.

---

## 8. Quick Reference Cheat Sheet

```regex
\d          digit 0-9
\w          word char: A-Za-z0-9_
\s          whitespace (space, tab, newline)
.           any char (except newline by default)
\.          literal dot
\b          word boundary
^  $        start / end anchor
+  *  ?     one+ / zero+ / optional
{3} {1,3}   exact 3 / 1 to 3
|           OR (selfish unless grouped)
(...)       capture group
(?:...)     non-capturing group
(?i)        case-insensitive flag (at start)
[abc]       one of a, b, c
[a-z]       one lowercase
[^0-9]      one non-digit
.*?         lazy any-char repetition
[^,]+       one+ non-comma chars
```
