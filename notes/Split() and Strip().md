### 1. Splitting on a delimiter

python

text = "max-age=31536000; includeSubDomains"
parts = text.split(";")
# ['max-age=31536000', ' includeSubDomains']

`split(";")` cuts the string wherever it sees `;` and returns a list.

### 2. Removing leftover spaces with `.strip()`

Notice the second item has a leading space: `' includeSubDomains'`.

python

for part in parts:
    clean = part.strip()
    print(clean)

`strip()` removes spaces/tabs/newlines from both ends.

### 3. Splitting on whitespace (no argument)

python

csp = "default-src 'self'; img-src *.example.com"
tokens = csp.split()
# ['default-src', "'self';", 'img-src', '*.example.com']

`split()` with nothing inside splits on **any whitespace** (spaces, tabs, newlines) and returns a list of tokens.

_(Note: `"'self';"` still has the semicolon attached if you don't split by `;` first. Usually for CSP you split by `;` into directives first, then `.split()` each directive into tokens.)_

### 4. Splitting key=value

python

directive = "max-age=31536000"
key, value = directive.split("=", 1)
# key = 'max-age', value = '31536000'

`split("=", 1)` means split at most once (safe if the value itself contains `=`).