import json
import os
import re
import subprocess
import sys
from pathlib import Path

PLAIN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:\[\]-]{0,79}$")
CLAUDE_VARS = [
    "ANTHROPIC_MODEL", "ANTHROPIC_DEFAULT_MODEL", "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL",
    "CLAUDE_CODE_SUBAGENT_MODEL", "CLAUDE_CODE_SUBAGENT_MODEL_FORCE", "CLAUDE_CODE_DISABLE_ADVISOR_TOOL",
]
CLAUDE_FLAGS = ["--model", "--settings", "--managed-settings", "--advisor", "--setting-sources"]
CODEX_FLAGS = ["-m", "--model", "-c", "--config", "-p", "--profile"]
CODEX_KEYS = ["model", "model_reasoning_effort", "plan_mode_reasoning_effort", "profile"]


def show(value):
    if value is None:
        return "unset"
    if isinstance(value, str) and PLAIN.match(value):
        return value
    return "set, not a plain name"


def load_json(path):
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return "none", None
    except OSError:
        return "unreadable", None
    try:
        data = json.loads(text)
    except ValueError:
        return "not valid JSON", None
    if not isinstance(data, dict):
        return "not a JSON object", None
    return "read", data


def frontmatter(path):
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    if not lines or lines[0].strip() != "---":
        return {}
    found = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return found
        m = re.match(r"^(name|model|effort):(.*)$", line)
        if m:
            raw = m.group(2).strip()
            if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
                raw = raw[1:-1]
            found[m.group(1)] = raw
    return None


def launch_flags(names, program):
    pid, seen = os.getppid(), set()
    for _ in range(12):
        try:
            out = subprocess.run(["ps", "-o", "ppid=", "-o", "args=", "-p", str(pid)],
                                 capture_output=True, text=True, timeout=5).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            return None
        if not out:
            return None
        ppid, _, args = out.partition(" ")
        words = args.split()
        if words and program in Path(words[0]).name or any(Path(w).name == program for w in words[:2]):
            for w in words[1:]:
                flag = w.split("=", 1)[0]
                if flag in names:
                    seen.add(flag)
            return sorted(seen)
        if not ppid.strip().isdigit() or int(ppid) <= 1:
            return None
        pid = int(ppid)
    return None


def agents_report(folder, label):
    for f in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        fm = frontmatter(f)
        if fm is None:
            print(f"{label} {f.name}: frontmatter not readable")
            continue
        print(f"{label} {f.name}: model {show(fm.get('model'))}, effort {show(fm.get('effort'))}")


def claude():
    home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    managed = Path("/Library/Application Support/ClaudeCode/managed-settings.json") if sys.platform == "darwin" \
        else Path("/etc/claude-code/managed-settings.json")
    layers = [("managed", managed), ("local", Path(".claude/settings.local.json")),
              ("project", Path(".claude/settings.json")), ("user", home / "settings.json")]
    winner, env_model = None, False
    for label, path in layers:
        state, data = load_json(path)
        if data is None:
            print(f"{label} {path}: {state}")
            continue
        env = data.get("env") if isinstance(data.get("env"), dict) else {}
        names = [n for n in CLAUDE_VARS if n in env]
        env_model = env_model or "ANTHROPIC_MODEL" in names
        print(f"{label} {path}: model {show(data.get('model'))}, advisorModel {show(data.get('advisorModel'))}, "
              f"model variables set {names or 'none'}")
        if winner is None and "model" in data:
            winner = label
    mdm = Path("/Library/Managed Preferences/com.anthropic.claudecode.plist")
    print(f"MDM policy file: {'present' if mdm.exists() else 'none'}")
    print("server-managed settings: not visible from files; /status lists them")
    shell = [n for n in CLAUDE_VARS if n in os.environ]
    print(f"shell sets {shell or 'none'}")
    flags = launch_flags(CLAUDE_FLAGS, "claude")
    print(f"this session's launch flags: {flags if flags is not None else 'unknown'}")
    if flags is None or "--model" in flags or "--settings" in flags:
        print("model decided by: cannot tell from files (launch flags unknown or set); ask for /status")
    elif env_model or "ANTHROPIC_MODEL" in shell:
        print("model decided by: ANTHROPIC_MODEL, which beats every file")
    else:
        print(f"model decided by: {winner + ' settings file' if winner else 'no file sets it'}")
    agents_report(Path(".claude/agents"), "project agent")
    agents_report(home / "agents", "user agent")


def load_toml(path):
    import tomllib
    try:
        with path.open("rb") as fh:
            return "read", tomllib.load(fh)
    except FileNotFoundError:
        return "none", None
    except (OSError, tomllib.TOMLDecodeError):
        return "not valid TOML", None


def codex_layer(label, path, trusted=None):
    state, data = load_toml(path)
    note = "" if trusted is None else (", trusted" if trusted else ", not trusted so Codex skips it")
    if data is None:
        print(f"{label} {path}: {state}")
        return
    keys = ", ".join(f"{k} {show(data.get(k))}" for k in CODEX_KEYS)
    profiles = data.get("profiles") if isinstance(data.get("profiles"), dict) else {}
    print(f"{label} {path}: {keys}, profiles {len(profiles)}{note}")
    for name, body in profiles.items():
        if isinstance(body, dict) and PLAIN.match(str(name)):
            print(f"  profile {name}: " + ", ".join(f"{k} {show(body.get(k))}" for k in CODEX_KEYS[:3]))
    agents = path.parent / "agents"
    for f in sorted(agents.glob("*.toml")) if agents.is_dir() else []:
        st, a = load_toml(f)
        if a is None:
            print(f"  agent {f.name}: {st}")
        else:
            print(f"  agent {f.name}: model {show(a.get('model'))}, effort {show(a.get('model_reasoning_effort'))}")


def codex():
    if sys.version_info < (3, 11):
        print("stop: Python 3.11 or later is needed to read Codex config safely; ask the user for the model line of /status in Codex")
        return
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    state, user = load_toml(home / "config.toml")
    projects = user.get("projects") if isinstance(user, dict) and isinstance(user.get("projects"), dict) else {}
    print("managed: /etc/codex/managed_config.toml " + ("present" if Path("/etc/codex/managed_config.toml").exists() else "none")
          + "; MDM and cloud-managed config are not visible from files")
    codex_layer("system", Path("/etc/codex/config.toml"))
    codex_layer("user", home / "config.toml")
    cwd = Path.cwd().resolve()
    try:
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        top = ""
    root = Path(top).resolve() if top else cwd
    chain = [root] + [p for p in reversed(cwd.parents) if root in p.parents] + ([cwd] if cwd != root else [])
    for d in chain:
        entry = projects.get(str(d)) if isinstance(projects.get(str(d)), dict) else {}
        trusted = entry.get("trust_level") == "trusted" or any(
            isinstance(v, dict) and v.get("trust_level") == "trusted" and Path(k) in d.parents for k, v in projects.items())
        codex_layer("project", d / ".codex" / "config.toml", trusted)
    shell = [n for n in ["CODEX_HOME"] if n in os.environ]
    print(f"shell sets {shell or 'none'}")
    flags = launch_flags(CODEX_FLAGS, "codex")
    print(f"this session's launch flags: {flags if flags is not None else 'unknown'}")


FIXED = [
    "Untrusted project-local configuration is disabled",
    "Ignoring malformed agent role definition",
    "Error loading config.toml",
]


def codex_check():
    try:
        p = subprocess.run(["codex", "exec", "--strict-config", "--sandbox", "read-only", "--ephemeral", "reply ok"],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=180)
    except (OSError, subprocess.SubprocessError):
        print("codex check: could not run")
        return
    out = p.stdout + p.stderr
    for phrase in FIXED:
        if phrase in out:
            print(f"codex check: {phrase}")
    for where in sorted(set(re.findall(r"(/[A-Za-z0-9._/ -]{1,200}?\.toml):(\d+):(\d+)", out))):
        print(f"codex check: problem at {where[0]} line {where[1]}")
    for field in sorted(set(re.findall(r"unknown configuration field `([A-Za-z0-9_.-]{1,60})`", out))):
        print(f"codex check: unknown field {field}")
    print(f"codex check: exit {p.returncode}")


def claude_check():
    try:
        p = subprocess.run(["claude", "-p", "--output-format", "json", "reply ok"],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=180)
        models = [m for m in json.loads(p.stdout).get("modelUsage", {}) if PLAIN.match(m)]
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
        print("claude check: no result")
        return
    print(f"claude check: models that answered {models}" if models else f"claude check: no model answered (exit {p.returncode})")


if __name__ == "__main__":
    task = sys.argv[1] if len(sys.argv) > 1 else ""
    {"claude": claude, "codex": codex, "codex-check": codex_check, "claude-check": claude_check}.get(
        task, lambda: print("usage: read_model_settings.py claude|codex|claude-check|codex-check"))()
