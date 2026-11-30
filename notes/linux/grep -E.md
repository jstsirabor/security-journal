Use **`grep -E`** to search text using **Extended Regular Expressions (ERE)**, which lets you use advanced pattern symbols like `|`, `+`, `?`, and `()` without needing backslashes.

_(Note: `grep -E` is the modern replacement for the deprecated `egrep` command)._

Basic Syntax

bash

```
grep -E "pattern" filename
```

Use code with caution.

Most Useful `grep -E` Patterns

|Symbol|Meaning|Example|What It Matches|
|---|---|---|---|
|**`\|`**|**OR** (match either word)|`grep -E "error\|fail" app.log`|Lines containing `error` **or** `fail`|
|**`+`**|**One or more** of the previous character|`grep -E "[0-9]+" data.txt`|Any number (`1`, `42`, `999`)|
|**`?`**|**Zero or one** (makes something optional)|`grep -E "colou?r" file.txt`|Both `color` and `colour`|
|**`()`**|**Group** patterns together|`grep -E "(admin\|root)_user" users.txt`|`admin_user` or `root_user`|
|**`{n,m}`**|**Exact repeat** count|`grep -E "[0-9]{1,3}\.[0-9]{1,3}" log.txt`|Parts of an IP address|

---

Real-World Examples

**1. Search for multiple keywords in a log file (Case-Insensitive)**  
Combine `-E` with `-i` (ignore case) to catch any warning or error:

bash

```
grep -Ei "error|warning|critical" /var/log/syslog
```

Use code with caution.

**2. Filter output from another command (Piping)**  
Find only `LISTEN` or `ESTABLISHED` network connections:

bash

```
netstat -tulnp | grep -E "LISTEN|ESTABLISHED"
```

Use code with caution.

**3. Match lines starting with a specific word (`^`) or ending with one (`$`)**  
Find lines that start with `root` OR `admin`:

bash

```
grep -E "^(root|admin)" /etc/passwd
```

Use code with caution.