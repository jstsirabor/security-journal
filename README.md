# AI Security Engineer Roadmap – Learning Journal

**Progress: Month 4 of 31 in progress (Months 1–3 complete, Month 4 Weeks 1–2 complete)**

This repository documents my structured, 31-month journey from beginner to AI Security Engineer. It contains daily journal entries, lab write-ups, scripts, and notes from following a hands-on roadmap covering Linux, networking, Python, cloud, security, and AI/ML systems.

## 🎯 Purpose

* Track daily progress and reflections.
* Build a public record of hands-on skills (not just theory).
* Serve as a portfolio for future employers and collaborators.

## 🛠️ Projects

My best finished tools live in their own repositories:

* [**security-log-tools**](https://github.com/jstsirabor/security-log-tools) – Python tools that analyse SSH, web and API logs, flag suspicious activity and export reports.
* [**security-audit-tools**](https://github.com/jstsirabor/security-audit-tools) – Tools that check the configuration of systems I own. First tool: an HTTP security header checker with a local test server.

All of these run on fake or local data only.

## 🗂️ Repository Structure

* `journal/` – Daily entries (what I tried, what broke, what I learned).
* `labs/` – Structured lab reports and investigation write-ups, organized by month.
* `notes/` – Reference material.
* `python/` – Python drills and practice scripts.
* `tools/` – Scripts I wrote.
* `README.md` – This file.

## 📚 What I've Covered So Far

### Month 1 – Linux Fundamentals
* Linux Fundamentals: File system navigation, users, groups, permissions (`chmod`, numeric and symbolic), SUID, processes.
* Command-Line Tools: `grep`, `find`, `awk`, `sed`, `cut`, `sort`, `uniq`, `xargs`, `wc`, `tee`.
* Redirection & Pipes: `>`, `>>`, `<`, `|`, `2>/dev/null`, `2>&1`.
* Text Editors: `nano`, `vim` (completed `vimtutor`).
* Process Management: `ps aux`, `htop`, `kill`, `killall`.
* Network Investigation: `ss`, `netstat`, `lsof`.
* Security Concepts: Sticky bit, `$PATH` hijacking, reverse shells, log analysis, timestomping, alias persistence, binary integrity (`dpkg -V`).
* Wargames: OverTheWire Bandit levels 0–5.

### Month 2 – Linux Fundamentals II + Networking
* Privilege and accounts: `sudo`, `/etc/passwd`, `/etc/shadow`, `/etc/group`, password hash types, SUID and sudo escalation paths.
* Scheduling and scripting: `cron` syntax, writable-script escalation, Bash variables, control flow and a capstone analysis script.
* Networking: OSI model, TCP handshake, Wireshark, DNS, `dig`, `nmap`.
* Wargames: OverTheWire Bandit levels 6–15.

### Month 3 – Python Core
* Variables, types, strings, slicing, f-strings, lists, dictionaries, nested data, list comprehensions.
* Functions, `try/except/else/finally`, file I/O, `with open`, JSON (`dump`/`load`), `set`, `enumerate`.
* 23 drills and a cold test: log parsers for SSH, web and API logs, report builders and JSON exports.
* Method: write the spec, work out the expected answer by hand, build in phases, compare, test edge cases.

### Month 4 – Python for Security (in progress)
* **Week 1 – Regex:** `re.search`, `re.findall`, capture groups, quantifiers, character classes, anchors, word boundaries, lazy matching, optional groups, patterns for IPs, SSH log lines, MAC addresses and URLs.
* **Week 2 – HTTP and `requests`:** responses, status codes, headers, JSON, timeouts, `raise_for_status()`, error handling, and the four security headers (`X-Content-Type-Options`, `X-Frame-Options`, `Strict-Transport-Security`, `Content-Security-Policy`). Built the header checker and tested it against a local server I control.
* Also: Git and GitHub, writing READMEs, and spaced repetition with Anki (over 1,000 cards).

## 🔬 Labs

* Compromised Server Investigation — Log analysis, reverse shell detection, and incident response in a mock environment.

## 🔍 Key Takeaways

* **Consistency over intensity:** Showing up daily (even for 30 minutes) builds more skill than occasional marathon sessions.
* **Security is about connections:** Linking log entries to files (e.g., an attacking IP and a reverse shell) tells the real story.
* **Document everything:** Writing journal entries forces me to articulate why something works, which deepens understanding.
* **Verify, don't assume:** Reading about a command is not the same as running it, breaking it, and fixing it.
* **Write the expected answer first:** Working out the result by hand before running the code catches bugs that "it looks right" never does.
* **Test every branch:** A single passing run can hide a bug. My header checker had a typo that stayed invisible until I tested every case against a server I control.

## 🚧 What's Next

* **Month 4 (continued):** `argparse` and `subprocess`, and a port scanner.
* **Cloud Foundations (AWS):** IAM, S3, EC2, VPC, and AWS Cloud Practitioner preparation.
* **Web Fundamentals + Docker:** Burp Suite, DVWA, container security.
* **Later:** AI/ML security.

## 📖 Learning Resources

* Roadmap: Custom 31-month AI Security Engineer roadmap (Linux → Networking → Python → Cloud → Web → AI/ML Security).
* Labs: OverTheWire Bandit, deliberately vulnerable VMs (DVWA later), and local test servers I write myself.
* Environment: Linux Mint host, Ubuntu 22.04 VM in VirtualBox, Kali Linux VM.
* Primary tools so far: `grep`, `find`, `awk`, `sed`, `cut`, `sort`, `uniq`, `xargs`, `ss`, `lsof`, `nano`, `vim`, Python (`re`, `json`, `requests`), Git.

## 📬 Contact

* GitHub: [@jstsirabor](https://github.com/jstsirabor)
* LinkedIn: [Justus Irabor](https://www.linkedin.com/in/justus-irabor)

All work is conducted in authorized, controlled lab environments.
