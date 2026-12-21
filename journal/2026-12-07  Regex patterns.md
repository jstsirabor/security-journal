## Date: 2026-12-07

### What I tried
```
Write the pattern piece that matches:

- `Failed password for` (with trailing space)
- the optional non-capturing `invalid user`
- then **captures** the username as Group 1 (use `\S+` or `\w+` — for these logs, either grabs `admin` cleanly)
------------------------------------------------------
`Failed password for (?:invalid user )?(\wIt +)`
```
---
```
Failed password for admin from 10.0.0.5
Failed password for invalid user admin from 10.0.0.5

Requirements:
- optional non-capturing `invalid user`
- username = **Group 1**
- literal `from`
- IP = **Group 2**, using your word-boundaried IPv4 pattern (`\b...\b`)
- don’t worry about escaping spaces

Before you give the pattern, write your **hand check**: for each of the two sample lines above, what should Group 1 and Group 2 contain?
--------------------------------------------------
handcheck
group 1 -> admin, group 2 -> 10.0.0.5
----------------------------------------
Failed password for (?:invalid user )?(\S+) from (\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)
```
---
```
Real log lines sometimes include a port after the IP, and sometimes don’t:

text

from 10.0.0.5
from 10.0.0.5:4444

**Your task:** Write the pattern piece for:

- `from` (literal, with trailing space)    
- **Group 1** = IP (`\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b`)
- **Group 2** = optional port (`:` followed by one or more digits), so that if the port is missing, the whole `:port` piece is simply absent.
-----------------------------------------------------------
from (\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)((?::\d+)?)
better: from (\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)(:\d+)?
```
---
```
Write a pattern that matches **exactly one hexadecimal digit**: `0-9`, `a-f`, or `A-F`.

Hint: use one square-bracket class with ranges inside.
-----------------------------------------------
[0-9a-fA-F]
```
---
```
Now match **exactly two hexadecimal digits in a row** — one byte, like `4f`, `A0`, or `ff`.

Hint: reuse your hex bouncer, but slap a quantifier on it that says “exactly 2.”
----------------------------------------
[0-9a-fA-F]{2}
```
---
```
Network logs love pairs of hex bytes separated by a colon — like `00:1A` or `ff:0c`.

Write a pattern that matches **exactly two hex bytes separated by a literal colon** (no boundaries or anchors yet).
----------------------------------------------
[0-9a-fA-F]{2}:[0-9a-fA-F]{2}
```
- `:` isn’t a Regex metacharacter, so it just matches itself — no backslash needed. (The colon is one of the few punctuation marks that doesn’t try to be special. It just sits there, being a colon.)
---
```
A MAC address is **six** hex bytes separated by colons:
`00:1A:2B:3C:4D:5E`
You _could_ paste your hex-byte pattern six times. But that’s caveman Regex. 🦴
The pro move: repeat a **non-capturing group** with a quantifier.
- `(?:[0-9a-fA-F]{2}:){5}` = “five times: (hex byte + colon)”
- then one final `[0-9a-fA-F]{2}` for the last byte

**Your task:** Write one compact pattern that matches a full 6-byte MAC address using that repeated non-capturing group trick.
---------------------------------------------------------
(?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}
```
---
```
Write **one anchored pattern** that matches this entire line exactly:

text

[WARN] user=admin, ip=10.0.0.5:4444

Requirements:
- Group 1 = username (`admin`)
- Group 2 = IP (`10.0.0.5`)
- Group 3 = port digits (`4444`)
- The whole line must match — nothing before `[WARN]`, nothing after the port
--------------------------------------------------------
^\[WARN\] user=([^,]+), ip=(\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b):(\d+)$
```
---
```
You need to handle both of these shapes:

text

connect 10.0.0.5:8080
connect 10.0.0.5

Write the pattern piece for:
- literal `connect` (trailing space)
- **Group 1** = IP (`\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b`)   
- **Group 2** = port digits **only** (`8080`, _not_ `:8080`) — and if there is no port, Group 2 should simply not be captured at all (unmatched/`None`, not an empty string)
----------------------------------------------------
connect (\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)(?::(\d+))?
```
---
```
Write **one anchored pattern** that matches exactly these two lines, whole line, nothing before or after:

text

login ok user=alice
login ok user=alice mfa=123456

Requirements:

- Use literal single spaces exactly as shown — **do not add** `\s+`, `\s*`, `\b`, or optional spacing. This is the overbuilding check.
- **Group 1** = username (`alice`)
- **Group 2** = MFA digits (`123456`) if present; if `mfa=...` is absent, Group 2 must be `None`, not an empty string
- No other capture groups
    

Before the pattern, write your **hand check**: for each of the two lines, what are Group 1 and Group 2?
------------------------------------
for line 1, group 1= alice, group 2= None
for line 2, group 1= alice, group 2= 123456
---------------------------------------------
^login ok user=(\S+)(?: mfa=(\d+))?$
```
---
```
Write **one anchored pattern** for exactly these two lines, whole line:

text

session start user=bob
session start user=bob token=98765

Requirements:

- literal single spaces exactly as shown — **no** `\s+`, `\s*`, `\b`, or optional spacing
    
- **Group 1** = username (`bob`)
    
- **Group 2** = token digits (`98765`) if present; if absent, Group 2 must be `None`, not `""`
    
- no other capture groups
--------------------------------------------
line 1 = group 1 - bob, group 2 - none
line 1 = group 1 - bob, group 2 - 98765
_______________________________________________
^session start user=(\S+)(?: token=(\d+))?$
```
### What broke
-

### What I learned
- in Regex, normal letters match themselves
- \d matches exactly one digit from 0-9
- The pipe `|` acts as an OR, so the Regex engine will look for "Failed" or "Accepted".
- In Regex, you put a quantifier _after_ the character you want to repeat.
	- `+` means **one or more**.
	- `*` means **zero or more**.
	- `{3}` means **exactly 3 times**.    
	- `{1,3}` means **between 1 and 3 times**.
- \d+ matches one or more digit in a row
- `\d{3}` matches exactly 3 digits (like `443` or `999`).
- `\d{1,3}` matches any number that is 1, 2, or 3 digits long.
- In Regex, a period (`.`) is a wildcard. It means **"match any single character."** If you write `\d.\d`, it will match `1a2`, `1 2`, or `1.2`. It doesn't care what the character is. To tell Regex you want a **literal dot** (a real period), you have to escape it with a backslash: `\.`
- In Regex, a single `.` means **"match ANY single character"** (letters, numbers, spaces, symbols). So if you wrote `\d.\d`, it would happily match `1a2`, `1 2`, or `1.2`. It doesn't care.
- \d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3} - pattern for the standard IPv4
- A word boundary ensures that the match happens on its own, not attached to a larger word or number. A **word boundary** `\b` says: “match only if this is a standalone word/number, not glued to something bigger.”
- \b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b - If someone writes `1234.5.6.7` or `999.1.2.3.4`, your regex will correctly ignore the partial matches and only grab valid, standalone IP addresses. The `\b` guards on both ends mean `1234.5.6.7` won’t trick it into grabbing `234.5.6.7`. It insists on a standalone IP-shaped number. (We still know in our heads that `999.999.999.999` passes this — regex doesn’t do math, the guards just do the walls.)
- So far, `\d` is a “digit-only” club, and literal letters only match themselves. But what if you want **any lowercase letter**? Or **any letter, uppercase or lowercase**? Or **any alphanumeric character**?
	That’s what square brackets `[...]` are for. They define a custom club:
	- `[abc]` = exactly one character that is `a`, `b`, or `c`
	- `[a-z]` = any one lowercase letter
	- `[A-Z]` = any one uppercase letter    
	- `[0-9]` = any one digit
- To want a pattern that matches **exactly one character** that is either:
	- an uppercase letter (`A-Z`), OR
	- a lowercase letter (`a-z`), OR    
	- a digit (`0-9`)
	- We can stack ranges side-by-side inside the same [] box i.e `[A-Za-z0-9]`
- Sometimes it's easier to say what you _don't_ want. Inside square brackets, a caret `^` at the very start flips the meaning:
	- `[^0-9]` = exactly one character that is **NOT** a digit
	- `[^aeiou]` = exactly one character that is not a vowel
	- the `^` only means “NOT” when it is the **very first character** inside the brackets. Put it anywhere else, like `[0-9^]`, and Regex treats it as a literal caret symbol. Position matters.
- Suppose you want to match either of these exact phrases:
	- `Failed password`  
	- `Accepted password`  
	If you write:  
	`Failed|Accepted password`
	The pipe `|` is **selfish**. It splits the whole pattern into two worlds: `Failed` OR `Accepted password`. So it would happily match the lone word `Failed` without `password`.
	To cage the pipe so it only chooses between `Failed` and `Accepted`, we wrap that part in **parentheses** `()`. i.e `(Failed|Accepted) password`

- **The Optional Ghost (`?:` and `?`) 👻**
	In security logs, you keep seeing this annoying shape:
```
Failed password for admin from 10.0.0.5
Failed password for invalid user admin from 10.0.0.5
```
- The phrase `invalid user` is a ghost — sometimes it’s there, sometimes it’s not. And we **don’t** want to waste a capture slot on it; we only care about capturing the real username.
	To do that, Regex uses a **non-capturing group**: `(?:...)`. It groups things together like normal parentheses, but saves nothing.  
	Then you slap `?` after it to say “zero or one of these — optional.”
	- This becomes `(?:invalid user )?`. `invalid user` + trailing space. No leading space. `?:` makes it non-capturing, `?` makes the whole phrase optional.
- Sometimes you want the whole line to be exactly the thing, nothing before it and nothing after it. Anchors are the chain hooks:
	- `^` = start of the line/string  
	- `$` = end of the line/string
	`^Failed password$` matches a line that is exactly Failed password
- Instead of typing a single literal space, Regex has:
	- `\s` = any whitespace character (space, tab, newline)    
	- `+` = one or more of the thing before it
	- So `\s+` means “one or more whitespace characters.”
	- `^Failed\s+password$` -  anchored pattern that matches a line containing `Failed` followed by **one or more whitespace characters** followed by `password` — and nothing else on the line.
- You have this line:
```text
event=login, user=admin, ip=10.0.0.5
```
Suppose you write `user=(.*),`
- `.` means “any character”
- `*` means “zero or more”
- Together `.*` is **greedy** — it gobbles as much as it possibly can before letting the comma match. On that line, it won’t stop at the comma after `admin`. It will stretch all the way to the **last comma on the line** and capture `admin, ip=10.0.0.5`.
	- To make it stop at the **first** comma, you add `?` after `*` → `.*?` (the **lazy** quantifier). --> user=(.*?),
- Many security logs start with a level in square brackets:
	`[ERROR] Failed password for admin`
	In Regex, `[` and `]` are special — they open and close character classes. If you write `[ERROR]` raw, Regex thinks you mean “one character from E, R, R, O, R” (duplicates ignored), not the literal word `[ERROR]`.
	- To match literal brackets, you escape them: `\[` and `\]`.
	- `^\[ERROR\]\s+Failed` --> anchored pattern that matches a line starting with the **exact literal text** `[ERROR]` followed by one or more whitespace characters and then `Failed`
- Lazy `.*?` works, but in CSV-ish logs a stronger tool is the **negated character class**: `[^,]+` means “one or more characters that are **not** a comma.”
	- Write a pattern that:
		- matches `user=`  
		- captures Group 1 as one or more characters that are **not** a comma  
		- includes the literal comma after the group
	- `user=([^,]+),` - answer
- Security logs are dramatic: one line says `Failed`, another says `FAILED`, another says `failed`. In Regex, you can turn off case-sensitivity for the whole pattern by placing the inline flag `(?i)` at the very start.
	- `(?i)(Failed|Accepted) password` --> pattern that matches either `Failed password` or `Accepted password`, **ignoring letter case**.
	  - `(Failed|Accepted)` also creates a capture group. If you don’t want a capture slot, use `(?:Failed|Accepted)`
  - `^Failed$|^Accepted$` -->  dodges the precedence trap cleanly.
	Why that trap exists: if you had written `^Failed|Accepted$`, Regex reads it as `(^Failed)|(Accepted$)` — meaning: anything starting with `Failed` (like `Failed password for admin`) would match, and anything ending with `Accepted` (like `invalid Accepted`) would match.
	- A cleaner, grouped equivalent is: `^(?:Failed|Accepted)$`
	- (Using `(?:...)` avoids creating an unnecessary capture group.)
- Hand count is the cheapest fix for repeated bugs
---
## `re.search` vs `re.findall` — quick refresher 🎣

### `re.search(pattern, text)`
- Scans the whole string and returns the **first** match anywhere.
- Returns a **Match object**, or `None` if nothing matches.
- Grab data from it:
  - `m.group()` or `m.group(0)` → full match
  - `m.group(1)`, `m.group(2)` → capture groups
- Pattern: “Does it exist? Give me the first one.” Check `if m:` before calling `.group()`, or you’ll get `AttributeError` when it’s `None`.

```python
m = re.search(r"user=(\S+)", "login user=alice")
m.group(1)   # "alice"
```

### `re.findall(pattern, text)`
- Returns a **list of all non-overlapping matches**.
- Always a list — empty list if nothing matches.
- ⚠️ The trap you corrected earlier:
  - **No capture groups** → list of full match strings
  - **One capture group** → list of that group’s strings
  - **Two or more groups** → list of **tuples** of group strings

```python
re.findall(r"user=(\S+)", "user=alice user=bob")
# ['alice', 'bob']

re.findall(r"(\w+)=(\w+)", "user=alice ip=10.0.0.5")
# [('user', 'alice'), ('ip', '10.0.0.5')]
```

### One-line memory hook
- `search` = **first match + object**, you ask for groups.
- `findall` = **all matches + list**, and groups change what’s in the list.

Both are unanchored by default — they scan anywhere unless you add `^`/`$` or `\b`.

---

### Commands/code worth remembering
```code

```

### Questions for later
-