**Final Day 6 Grade: 5/5 (100/100)** ✅
All cleanup items are done, and the rerun output matches the hand count exactly. **Month 4, Week 2 is complete.**

Here is the full saveable summary of Week 2.

---

# Month 4 — Week 2 Summary: HTTP Requests & Security Headers

## Daily Roadmap Scope
- **Day 1:** `pip install requests`, basic GET, `.status_code`
- **Day 2:** Headers (`.headers`), `.json()` vs `.text`, `timeout=`
- **Day 3:** `raise_for_status()`, explicit `Timeout` / `ConnectionError` handling
- **Day 4:** Security header checker function (CSP, HSTS, X-Frame-Options, X-Content-Type-Options)
- **Day 5:** Controlled testing against local sites you own (`http.server`)
- **Day 6:** Review and cleanup

---

## Day-by-Day Concepts

### Day 1: GET and `.status_code`
- `requests.get(url)` returns a `Response` object (`r`).
- `r.status_code` holds the integer HTTP status code (`200`, `404`, `500`, etc.).
- `requests.get()` does **not** raise an exception automatically on 4xx/5xx; you inspect `r.status_code`.
- Calling a function that returns a dict does not display it in terminal unless wrapped in `print(...)`.

### Day 2: Headers, JSON, Timeouts
- `r.headers`: dictionary-like, case-insensitive lookup.
  - `r.headers["X"]` raises `KeyError` if missing.
  - `r.headers.get("X")` returns `None` if missing.
- `r.text`: raw body as a string.
- `r.json()`: parses JSON body into Python `dict`/`list`; does **not** check status code; raises `JSONDecodeError` on non-JSON (e.g. HTML, empty body).
- `timeout=5`: limits wait time; prevents indefinite hanging; raises `requests.exceptions.Timeout` on expiry.
- Never rely on status `200` alone meaning valid JSON.

### Day 3: `raise_for_status()` and Explicit Errors
- `r.raise_for_status()`:
  - 4xx/5xx → **raises** `requests.exceptions.HTTPError` (does not “return” an error).
  - 2xx/3xx → returns `None`, does nothing.
  - Only checks HTTP status; a `200` can still hold an error page or fake content.
- Explicit exception handling:
  - `requests.exceptions.Timeout` — server did not respond within `timeout`.
  - `requests.exceptions.ConnectionError` — no connection/DNS/refused/unreachable/drop before HTTP response.
  - `requests.exceptions.HTTPError` — server replied, but `raise_for_status()` saw 4xx/5xx.
  - All inherit from `requests.exceptions.RequestException`.
- Without `try/except`, a `ConnectionError` inside `requests.get()` aborts before `r` is assigned; the script never reaches `if r.status_code == 200:`.

### Day 4: The 4 Security Headers
1. **`X-Content-Type-Options`**
   - Expected: `nosniff` (case-insensitive).
   - Prevents MIME sniffing (e.g. uploading text/binary that browser sniffs and executes as HTML/JS).
   - `None` → `"MISSING"`, `nosniff` → `"OK"`, anything else → `"WEAK"`.
2. **`X-Frame-Options`**
   - Valid: `DENY` or `SAMEORIGIN` (case-insensitive). `ALLOW-FROM` is obsolete/unsupported in modern browsers.
   - `DENY` = no framing at all; `SAMEORIGIN` = only same scheme+host+port.
   - Missing/weak enables **clickjacking** (invisible iframe overlay tricking logged-in clicks).
   - Modern companion: CSP `frame-ancestors`.
   - Must guard `None` before calling `.upper()`/`.strip()`.
3. **`Strict-Transport-Security` (HSTS)**
   - Example: `max-age=31536000; includeSubDomains`.
   - `max-age=<seconds>` = how long browser enforces HTTPS for that host; `includeSubDomains` extends to subdomains.
   - Missing HSTS lets an active MITM do **SSL stripping** on the initial plain HTTP request before redirect, unless browser preload list covers the domain.
   - Tightened rule (Day 5): parse `max-age=` integer; `> 0` → `"OK"`; `0`, missing, or malformed (e.g. `max-age=abc`) → `"WEAK"`; header absent → `"MISSING"`.
4. **`Content-Security-Policy` (CSP)**
   - Tells browser which sources may load/execute scripts, styles, frames, etc. Mitigates XSS execution impact (does not fix server-side injection itself).
   - `'self'` = same origin (scheme + host + port).
   - Weak indicators: `'unsafe-inline'` (inline scripts/styles), `'unsafe-eval'`, bare `*` wildcard (e.g. `default-src *`).
   - Subdomain wildcard like `*.example.com` is **not** a bare `*` and is allowed as `"OK"`.
   - Exact token check requires splitting directives by `;`, then tokens by whitespace, lowercasing, stripping surrounding quotes, and matching exact keywords.
   - `script-src` falls back to `default-src` if absent.

### Day 5: Edge-Case Decisions & Local Test Server
- **Decisions locked:**
  1. HSTS tightened: `max-age=0` → `"WEAK"`, positive integer → `"OK"`, invalid → `"WEAK"`.
  2. CSP tightened: exact tokens `*`, `unsafe-inline`, `unsafe-eval` → `"WEAK"`; `*.example.com` allowed.
  3. Bad URL without scheme (`example.com`) → catch `requests.exceptions.MissingSchema`, return `{"error": "MissingSchema"}`. If uncaught: Python crashes with unhandled traceback before returning anything.
  4. `raise_for_status()` kept first by design: 4xx/5xx returns `{"error": "HTTPError"}`; headers on error pages are intentionally not checked (documented limitation).
- **Local test server (`http.server`):**
  - `BaseHTTPRequestHandler` + `do_GET(self)`.
  - `self.path` matches route.
  - Response sequence: `send_response(200)`, repeated `send_header(k, v)`, `end_headers()`, `wfile.write(b"ok")`.
  - Start with `HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()`.
  - Run server in Terminal 1, checker in Terminal 2; stop server with `Ctrl+C`.
  - Controlled local headers avoid third-party proxy overrides (e.g. `httpbin.org`).
- **Hand Count (corrected):**
  - `/good`: XCTO `OK`, XFO `OK`, HSTS `OK`, CSP `OK`
  - `/weak`: all `WEAK`
  - `/mixed`: XCTO `OK`, XFO `OK`, HSTS `WEAK`, CSP `OK` (initially mis-marked CSP `WEAK` by hand — caught the `*` vs `*.example.com` trap)
  - `/missing`: all `MISSING`
  - `"example.com"`: `{"error": "MissingSchema"}`

### Day 6: Cleanup
- Separated raw header variables (`raw_xcto`, etc.) from verdict variables (`xcto_verdict`, etc.).
- Added docstring with purpose, return format, and documented `raise_for_status()` limitation; fixed typos.
- Wrapped test prints in `if __name__ == "__main__":`.
- Updated CSP to strip quotes/whitespace and compare exact keywords `["*", "unsafe-inline", "unsafe-eval"]`.
- Reran all 5 tests; output matched hand count.

---

## Code Artifacts

### `test_server.py`
```python
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/good":
            self.send_response(200)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Strict-Transport-Security", "max-age=31536000; includeSubDomains")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'")
            self.end_headers()
            self.wfile.write(b"ok")
        elif self.path == "/missing":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        elif self.path == "/weak":
            self.send_response(200)
            self.send_header("X-Content-Type-Options", "invalid")
            self.send_header("X-Frame-Options", "ALLOW-FROM https://example.com")
            self.send_header("Strict-Transport-Security", "max-age=0; includeSubDomains")
            self.send_header("Content-Security-Policy", "default-src *; script-src 'unsafe-inline' 'unsafe-eval'")
            self.end_headers()
            self.wfile.write(b"ok")
        elif self.path == "/mixed":
            self.send_response(200)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "sameorigin")
            self.send_header("Strict-Transport-Security", "includeSubDomains")
            self.send_header("Content-Security-Policy", "default-src 'self'; img-src *.example.com")
            self.end_headers()
            self.wfile.write(b"ok")

HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
```

### `header_checker.py` (Final)
```python
import requests

def check_security_headers(url):
    """
    This function checks 4 security header - X-Content-Type-Options, X-Frame-Options, Strict-Transport-Security and Content-Security-Policy. Then, it returns whether the headers checked are OK, MISSING, WEAK or if an error happened in checking them.

    The limitation here is that raise_for_status() is called first, so 4xx/5xx responses return {"error": "HTTPError"} and headers on error pages are not inspected.
    """
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        raw_xcto = r.headers.get("X-Content-Type-Options")
        raw_xfo = r.headers.get("X-Frame-Options")
        raw_hsts = r.headers.get("Strict-Transport-Security")
        raw_csp = r.headers.get("Content-Security-Policy")

        # X-Content-Type-Options Header
        if raw_xcto is None:
            xcto_verdict = "MISSING"
        elif raw_xcto.strip().upper() == "NOSNIFF":
            xcto_verdict = "OK"
        else:
            xcto_verdict = "WEAK"

        # X-Frame-Options Header
        if raw_xfo is None:
            xfo_verdict = "MISSING"
        elif raw_xfo.strip().upper() in ["DENY", "SAMEORIGIN"]:
            xfo_verdict = "OK"
        else:
            xfo_verdict = "WEAK"

        # Strict-Transport-Security
        if raw_hsts is None:
            hsts_verdict = "MISSING"
        else:
            split_result_strict_transport_security = raw_hsts.split(";")
            
            hsts_ok = False
            for part in split_result_strict_transport_security:
                part = part.strip()
                if part.lower().startswith("max-age="):
                    value_text = part.split("=", 1)[1]
                    try:
                        if int(value_text) > 0:
                            hsts_ok = True
                    except ValueError:
                        pass
            hsts_verdict = "OK" if hsts_ok else "WEAK"

        # Content-Security-Policy Header
        if raw_csp is None:
            csp_verdict = "MISSING"
        else:
            split_result_content_security_policy = raw_csp.split(";")

            csp_ok = True
            for part in split_result_content_security_policy:
                for token in part.split():
                    token = token.lower().strip("'\"")
                    if token in ["*", "unsafe-inline", "unsafe-eval"]:
                        csp_ok = False
            csp_verdict = "OK" if csp_ok else "WEAK"

        result = {
            "X-Content-Type-Options": xcto_verdict,
            "X-Frame-Options": xfo_verdict,
            "Strict-Transport-Security": hsts_verdict,
            "Content-Security-Policy": csp_verdict
        }
        return result

    except requests.exceptions.Timeout:
        return {"error": "Timeout"}
    except requests.exceptions.ConnectionError:
        return {"error": "ConnectionError"}
    except requests.exceptions.HTTPError:
        return {"error": "HTTPError"}
    except requests.exceptions.MissingSchema:
        return {"error": "MissingSchema"}

if __name__ == "__main__":
    print(check_security_headers("http://127.0.0.1:8080/good"))
    print(check_security_headers("http://127.0.0.1:8080/weak"))
    print(check_security_headers("http://127.0.0.1:8080/mixed"))
    print(check_security_headers("http://127.0.0.1:8080/missing"))
    print(check_security_headers("example.com"))
```

---

## Mistakes Made & Fixes Learned

1. **Printed `r` instead of `r.status_code`**
   - `print(r)` shows `<Response [200]>`; must access `r.status_code` for the integer.
2. **Assumed function call prints return value**
   - Function returning dict prints nothing in terminal unless wrapped in `print(...)`.
3. **Third-party echo site as ground truth (`httpbin.org`)**
   - Server/proxy/CDN can inject or omit headers; wrong test showed `OK` for an `invalid` case. Use a local controlled server you own.
4. **HSTS directive typo: `"max_age"` instead of `"max-age"`**
   - Real directive uses hyphen; underscore check marks valid HSTS as `WEAK`.
5. **CSP missing `*` check, then naive `*` check**
   - v1 only flagged `unsafe-inline`, missing bare `*`.
   - Naive `"*" in csp` wrongly flags `*.example.com`.
   - Correct: split tokens, strip quotes, exact match `*`, `unsafe-inline`, `unsafe-eval`.
6. **`None.split()` before `None` check**
   - Calling `.split(";")` before `if value is None:` causes `AttributeError`. Always guard `None` first.
7. **Ghost variable / wrong variable name**
   - `max_number = int(max_number)` before `max_number` exists (assigned text was `value_text`) → `NameError`.
   - If header is `includeSubDomains`, `max_number`/`value_text` never created → `UnboundLocalError`.
   - Fix: use `hsts_ok = False` flag before loop; check flag after loop.
8. **Indentation bug: `try/except` outside `if`**
   - Placing `try:` outside `if startswith("max-age=")` made `int(value_text)` run on every chunk, crashing on `includeSubDomains`. Must be indented inside the `if`.
9. **Invalid logic: `max_number > 0 in string` and `is not int`**
   - `max_number > 0 in string` parses as `(max_number > 0) and (0 in string)` → `TypeError`.
   - `is not int` checks identity against class object, not type.
   - Correct: `if int(value_text) > 0:` inside `try/except ValueError`.
10. **`except ValueError` returned a string instead of dict and had typo**
    - Function contract requires dict; malformed HSTS should mark `"WEAK"`, not return message.
11. **CSP list vs string comparison**
    - `part.split()` returns list; comparing `token == "*"` compared list to string (`False`).
    - Fixed with nested loop `for token in part.split():`.
12. **`MissingSchema` uncaught**
    - URL without scheme (`example.com`) raises `requests.exceptions.MissingSchema`, subclass of `RequestException` not covered by `Timeout`/`ConnectionError`/`HTTPError`. Uncaught = script crash. Added explicit `except`.
13. **`http.server` initial mistakes**
    - Missing `HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()` meant server never started.
    - Path typo `/msissing` didn’t match `/missing`.
    - Header typo `X=Frame-Options` caused checker lookup to return `MISSING` instead of `OK`.
14. **Docstring typos & variable reuse**
    - Raw header variables overwritten with verdicts; fixed with separate `xcto_verdict`, etc.

---

## Final Verified Output (Day 6)
```text
{'X-Content-Type-Options': 'OK', 'X-Frame-Options': 'OK', 'Strict-Transport-Security': 'OK', 'Content-Security-Policy': 'OK'}
{'X-Content-Type-Options': 'WEAK', 'X-Frame-Options': 'WEAK', 'Strict-Transport-Security': 'WEAK', 'Content-Security-Policy': 'WEAK'}
{'X-Content-Type-Options': 'OK', 'X-Frame-Options': 'OK', 'Strict-Transport-Security': 'WEAK', 'Content-Security-Policy': 'OK'}
{'X-Content-Type-Options': 'MISSING', 'X-Frame-Options': 'MISSING', 'Strict-Transport-Security': 'MISSING', 'Content-Security-Policy': 'MISSING'}
{'error': 'MissingSchema'}
```

**Week 2 status: Complete.** Week 3 (`argparse` and `subprocess`) is parked until you say ready.