#!/usr/bin/env python3
import argparse
import glob
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import time

READY = re.compile(r"^[-*>` ]*([A-Z0-9-]+-READY(?: |$).*)")
VERDICT = re.compile(r"^Cloud check \(.*head ([0-9a-f]{8,40})\): (PASS|FAIL)$")
FIRST_LINES = '.comments | sort_by(.createdAt)[] | .body | split("\\n")[0]'


def run_poll(command, end, limit, env=None):
    remaining = min(limit, end - time.monotonic())
    if remaining <= 0:
        raise subprocess.TimeoutExpired(command, 0)
    with subprocess.Popen(
        command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        text=True, start_new_session=True, env=env,
    ) as child:
        try:
            out, _ = child.communicate(timeout=max(0, min(remaining, end - time.monotonic())))
        except BaseException:
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            raise
        if child.returncode:
            raise subprocess.CalledProcessError(child.returncode, command)
        return out


def pause(end, seconds):
    time.sleep(max(0, min(seconds, end - time.monotonic())))


def read_lines(path):
    try:
        return path.read_text(errors="replace").splitlines()
    except (FileNotFoundError, IsADirectoryError):
        return []


def ready_lines(directory, patterns):
    paths = set()
    for pattern in patterns:
        paths.update(Path(path) for path in glob.glob(f"{glob.escape(str(directory))}/{pattern}"))
    lines = set()
    for path in paths:
        if directory not in path.resolve().parents:
            continue
        for line in read_lines(path):
            if match := READY.match(line):
                lines.add(match[1])
    done = False
    for line in read_lines(directory / "gate" / "queue.md"):
        if line.startswith("## "):
            done = line.rstrip() == "## Done"
        elif done and line.strip():
            lines.add(line)
    return lines


def load_seen(path):
    if not path.exists():
        return None, []
    text = path.read_text()
    if not text.startswith("{"):
        return set(filter(None, text.splitlines())), []
    snapshot = json.loads(text)
    return set(snapshot["seen"]), snapshot["replay"]


def save_seen(path, seen, replay):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as temp:
        temp_path = Path(temp.name)
        try:
            json.dump({"seen": sorted(seen), "replay": replay}, temp, ensure_ascii=False)
            temp.write("\n")
            temp.close()
            temp_path.replace(path)
        finally:
            temp_path.unlink(missing_ok=True)


def report_ready(label, lines):
    print(f"{label}:")
    for line in lines:
        print(line[:240])
    sys.stdout.flush()


def herdr_agents(session, end):
    env = {key: value for key, value in os.environ.items() if key != "HERDR_SESSION"}
    out = run_poll(["herdr", "--session", session, "agent", "list"], end, 10, env=env)
    agents = json.loads(out)["result"]["agents"]
    if not isinstance(agents, list):
        raise ValueError("expected a Herdr agent list")
    return {
        agent["pane_id"]: (agent["name"], agent["agent_status"])
        for agent in agents
    }


def watch_ready(args):
    end = time.monotonic() + args.timeout
    directory = args.directory.resolve()
    extra = os.environ.get("READY_GLOBS", "").split()
    if any(pattern.startswith("/") or ".." in pattern for pattern in extra):
        print("watch-ready: invalid READY_GLOBS (use relative globs without ..)", file=sys.stderr)
        return 2
    extra = [pattern for pattern in extra if "." not in pattern.split("/")]
    patterns = ["handover-*.md", "review-*.md", *extra]
    path = directory / "tools" / ".ready-seen"
    path.parent.mkdir(parents=True, exist_ok=True)
    seen, replay = load_seen(path)
    if seen is None:
        initial = ready_lines(directory, patterns)
        save_seen(path, initial, [])
        report_ready("BASELINE", sorted(initial))
        return 0
    if replay:
        report_ready("REPLAY", replay)

    def report_changes():
        new = sorted(ready_lines(directory, patterns) - seen)
        if not new:
            return False
        updated = seen.union(new)
        save_seen(path, updated, [*replay, *new])
        report_ready("CHANGED", new)
        if replay:
            save_seen(path, updated, new)
        return True

    def finish(message):
        print(message, flush=True)
        if replay:
            save_seen(path, seen, [])
        return 0

    busy = {}
    while True:
        if report_changes():
            return 0
        if time.monotonic() >= end:
            return finish("TIMEOUT: nothing new")
        interval = 20
        if args.session:
            try:
                agents = herdr_agents(args.session, end)
            except (OSError, subprocess.SubprocessError, ValueError, AttributeError, KeyError, TypeError):
                print("HERDR-ERROR: couldn't read the agent list", file=sys.stderr, flush=True)
                interval = 2
            else:
                for pane, (name, _) in busy.items():
                    status = agents.get(pane, (name, "gone"))[1]
                    if status != "working":
                        if report_changes():
                            return 0
                        return finish(f"STOPPED: {name} {status} with no new READY line (read its pane)")
                busy = {pane: agent for pane, agent in agents.items() if agent[1] == "working"}
        pause(end, interval)


def wait_cloud(args):
    end = time.monotonic() + args.timeout
    os.chdir(args.directory)
    head = args.head
    if not re.fullmatch(r"[0-9a-f]{8,40}", head):
        print("wait-cloud-check: expected a hexadecimal head", file=sys.stderr)
        return 2
    if len(head) < 40:
        if time.monotonic() < end:
            try:
                head = run_poll(["git", "rev-parse", "--verify", f"{head}^{{commit}}"], end, 5).strip()
            except subprocess.TimeoutExpired:
                if time.monotonic() < end:
                    print("wait-cloud-check: head lookup timed out", file=sys.stderr)
                    return 2
            except (OSError, subprocess.CalledProcessError):
                print("wait-cloud-check: could not resolve the head", file=sys.stderr)
                return 2

    while time.monotonic() < end:
        try:
            lines = run_poll(["gh", "pr", "view", args.pr, "--json", "comments", "-q", FIRST_LINES], end, 15)
        except (OSError, subprocess.SubprocessError):
            print("GH-ERROR: couldn't read check comments, will retry while time remains", file=sys.stderr, flush=True)
            pause(end, 1)
            continue
        for line in reversed(lines.splitlines()):
            verdict = VERDICT.fullmatch(line)
            if verdict and head.startswith(verdict[1]):
                print(line)
                return 0 if verdict[2] == "PASS" else 1
        pause(end, 60)
    print(f"TIMEOUT: no cloud check for head {head[:8]} on #{args.pr}")
    return 124


def seconds(value):
    if not value.isascii() or not value.isdecimal():
        raise argparse.ArgumentTypeError("expected a non-negative number of seconds")
    return int(value)


def main():
    if sys.argv[1] == "ready":
        parser = argparse.ArgumentParser(prog="watch-ready.sh")
        parser.add_argument("directory", type=Path)
        parser.add_argument("timeout", type=seconds, nargs="?", default=3600)
        parser.add_argument("session", nargs="?")
        run = watch_ready
    else:
        parser = argparse.ArgumentParser(prog="wait-cloud-check.sh")
        parser.add_argument("directory", type=Path)
        parser.add_argument("pr")
        parser.add_argument("head")
        parser.add_argument("timeout", type=seconds, nargs="?", default=2700)
        run = wait_cloud
    def interrupt(signum, _frame):
        sys.exit(128 + signum)

    for signum in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
        signal.signal(signum, interrupt)
    try:
        return run(parser.parse_args(sys.argv[2:]))
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(f"{parser.prog}: {error}", file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
