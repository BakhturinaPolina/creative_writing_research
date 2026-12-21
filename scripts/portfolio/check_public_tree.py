import ast, json, re, subprocess
from pathlib import Path
patterns = {
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    "GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b",
    "API token": r"\bsk-(?:proj-)?[A-Za-z0-9_-]{30,}\b",
    "AWS key": r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "local path": r"(?:/home/|/Users/|[A-Za-z]:\\Users\\)[A-Za-z0-9._-]+",
}
errors = 0
for name in subprocess.check_output(["git","ls-files","-z"]).decode().split("\0"):
    p = Path(name)
    if not name or not p.is_file() or name == __file__:
        continue
    if p.suffix.lower() not in {".py",".md",".csv",".json",".jsonl",".yaml",".yml",".html",".ipynb",".txt",".toml",".sh",".example"}:
        continue
    try:
        s = p.read_text(encoding="utf-8")
        if p.suffix == ".py": ast.parse(s)
        if p.suffix == ".ipynb":
            nb = json.loads(s)
            if any(c.get("outputs") for c in nb.get("cells", [])):
                print(f"REVIEW notebook outputs: {name}")
        for kind, pattern in patterns.items():
            n = sum(1 for _ in re.finditer(pattern,s))
            if n:
                print(f"REVIEW {kind}: {name} ({n}; values suppressed)")
                errors += int(kind not in {"email","local path"})
    except (UnicodeError, SyntaxError, ValueError) as e:
        print(f"REVIEW unreadable or invalid: {name} ({type(e).__name__})")
        errors += 1
raise SystemExit(bool(errors))
