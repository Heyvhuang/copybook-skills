#!/usr/bin/env python3
import fcntl
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

SIGNALS = {signal.SIGHUP, signal.SIGINT, signal.SIGTERM}
SIGNAL_GRACE = 2
JOB_POLL = 0.25
SLOT_POLL = 1


def log(message):
    print(f"heavy.sh: {message}", file=sys.stderr, flush=True)


def positive_integer(name, default=None):
    value = os.environ.get(name) or default
    if value is None:
        return None
    if not value.isascii() or not value.isdecimal() or int(value) < 1:
        raise ValueError(f"{name} must be a positive integer")
    return int(value)


def requested_slots():
    choice = os.environ.get("HEAVY_SLOTS")
    if not choice:
        return None
    if choice != "auto":
        return positive_integer("HEAVY_SLOTS", "2")
    try:
        output = subprocess.check_output(
            ["sysctl", "-n", "hw.logicalcpu", "hw.memsize"],
            text=True, stderr=subprocess.DEVNULL, timeout=2,
        )
        cores, memory = map(int, output.split())
    except (OSError, subprocess.SubprocessError, ValueError):
        return 2
    return max(1, min((cores - 2) // 2, (memory // 1073741824 - 12) // 3))


def ps_identity(pid):
    result = subprocess.run(
        ["ps", "-p", str(pid), "-o", "stat=", "-o", "lstart="],
        capture_output=True, text=True, timeout=2,
        env={**os.environ, "LC_ALL": "C", "TZ": "UTC"},
    )
    fields = result.stdout.split(maxsplit=1)
    if len(fields) == 2:
        return fields[0], fields[1].strip()
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return "", ""
    except PermissionError:
        pass
    raise OSError(f"cannot determine the identity of PID {pid}")


def read_owner(path):
    try:
        fields = path.read_text().split(maxsplit=1)
    except FileNotFoundError:
        return None
    if not fields or not fields[0].isascii() or not fields[0].isdecimal():
        return None
    pid = int(fields[0])
    if not 0 < pid < 2**31:
        return None
    state, started = ps_identity(pid)
    if state and not state.startswith("Z") and (len(fields) == 1 or started == fields[1].strip()):
        return pid
    return None


def replace_text(path, text):
    temp = path.with_name(f".{path.name}.tmp")
    temp.write_text(text)
    temp.replace(path)


def clear_slot(slot):
    (slot / "pid").unlink(missing_ok=True)
    (slot / ".pid.tmp").unlink(missing_ok=True)
    slot.rmdir()


def stop_group(pid, signum):
    try:
        os.killpg(pid, signum)
    except ProcessLookupError:
        pass


def supervise(command, reserved, lock, limit, mask):
    job = None
    interrupted = None
    kill_at = None

    def interrupt(signum, _frame):
        nonlocal interrupted, kill_at
        if interrupted is None:
            interrupted = signum
            kill_at = time.monotonic() + SIGNAL_GRACE
        if job is not None:
            stop_group(job.pid, signum)

    for signum in SIGNALS:
        signal.signal(signum, interrupt)
    signal.pthread_sigmask(signal.SIG_SETMASK, mask)
    if interrupted is not None:
        return 128 + interrupted

    try:
        job = subprocess.Popen(command, start_new_session=True)
    except FileNotFoundError:
        log(f"command not found: {command[0]}")
        return 127
    except PermissionError:
        log(f"command cannot be executed: {command[0]}")
        return 126

    deadline = time.monotonic() + limit if limit is not None else float("inf")
    try:
        if interrupted is not None:
            stop_group(job.pid, interrupted)
        _, started = ps_identity(job.pid)
        if not started:
            result = job.wait()
            return result if result >= 0 else 128 - result
        owner = f"{job.pid} {started}\n"
        for slot in reserved:
            slot.mkdir()
            replace_text(slot / "pid", owner)
    except (OSError, subprocess.TimeoutExpired):
        stop_group(job.pid, signal.SIGKILL)
        job.wait()
        raise
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)

    timed_out = False
    while True:
        now = time.monotonic()
        if not timed_out and interrupted is None and now >= deadline:
            log(f"run limit of {limit}s reached (PID {job.pid})")
            timed_out = True
            kill_at = now + SIGNAL_GRACE
            stop_group(job.pid, signal.SIGTERM)
        if kill_at is not None and now >= kill_at:
            stop_group(job.pid, signal.SIGKILL)
        try:
            result = job.wait(timeout=JOB_POLL)
            break
        except subprocess.TimeoutExpired:
            continue

    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        pass
    else:
        for slot in reserved:
            record = slot / "pid"
            if record.exists() and record.read_text() == owner:
                clear_slot(slot)
        fcntl.flock(lock, fcntl.LOCK_UN)

    if interrupted is not None:
        return 128 + interrupted
    if timed_out:
        return 124
    return result if result >= 0 else 128 - result


def run_admitted(command, reserved, lock, limit):
    mask = signal.pthread_sigmask(signal.SIG_BLOCK, SIGNALS)
    supervisor = os.fork()
    if supervisor == 0:
        try:
            result = supervise(command, reserved, lock, limit, mask)
        except (OSError, subprocess.TimeoutExpired) as error:
            log(str(error))
            result = 1
        os._exit(result)

    lock.close()

    def forward(signum, _frame):
        try:
            os.kill(supervisor, signum)
        except ProcessLookupError:
            pass

    for signum in SIGNALS:
        signal.signal(signum, forward)
    signal.pthread_sigmask(signal.SIG_SETMASK, mask)
    _, status = os.waitpid(supervisor, 0)
    if os.WIFSIGNALED(status):
        return 128 + os.WTERMSIG(status)
    return os.WEXITSTATUS(status)


def run(command, directory, requested, wait, limit, exclusive):
    directory.mkdir(parents=True, exist_ok=True)
    end = time.monotonic() + wait
    last_notice = float("-inf")
    lock = (directory / "admission.lock").open("a")
    ticket = directory / f"exclusive-{os.getpid()}"
    registered = False
    reason = "admission lock busy"

    while time.monotonic() < end:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            time.sleep(min(SLOT_POLL, max(0, end - time.monotonic())))
            continue

        counts = directory / "slots"
        if counts.exists():
            count = int(counts.read_text())
        else:
            count = requested if requested is not None else 2
            if requested is not None:
                replace_text(counts, f"{requested}\n")
        if count < 1:
            raise ValueError(f"invalid configured HEAVY_SLOTS in {directory}")
        if requested is not None and requested != count:
            log(f"HEAVY_SLOTS={requested} differs from the configured count {count} in {directory}")
            return 2
        slots = [directory / f"slot-{index}" for index in range(1, count + 1)]

        if exclusive and not registered:
            _, started = ps_identity(os.getpid())
            replace_text(ticket, f"{os.getpid()} {started}\n")
            registered = True

        waiting = []
        for pending in directory.glob("exclusive-*"):
            if read_owner(pending):
                waiting.append(pending)
            else:
                pending.unlink()
        waiting.sort(key=lambda pending: (pending.stat().st_mtime_ns, pending.name))

        holders = {}
        for slot in sorted(directory.glob("slot-[1-9]*")):
            _, _, number = slot.name.partition("-")
            if not (number.isascii() and number.isdecimal() and slot.is_dir()):
                continue
            owner = read_owner(slot / "pid")
            if owner is not None:
                holders[slot] = owner
            else:
                clear_slot(slot)

        reserved = []
        if exclusive and waiting and waiting[0] == ticket and not holders:
            reserved = slots
        exclusive_held = len(set(holders.values())) < len(holders)
        if not exclusive and not waiting and not exclusive_held and len(holders) < count:
            reserved = [slot for slot in slots if slot not in holders][:1]
        if reserved and time.monotonic() < end:
            if exclusive:
                ticket.unlink()
            label = f"exclusive ({count} slots)" if exclusive else reserved[0].name
            log(f"{label} acquired")
            return run_admitted(command, reserved, lock, limit)

        reason = ", ".join(f"{slot.name} PID {pid}" for slot, pid in holders.items())
        if waiting:
            reason = ", ".join(filter(None, [reason, f"exclusive request {waiting[0].name} queued"]))
        fcntl.flock(lock, fcntl.LOCK_UN)
        now = time.monotonic()
        if now - last_notice >= 30:
            log(f"waiting for slots ({reason or 'admission in progress'})")
            last_notice = now
        time.sleep(min(SLOT_POLL, max(0, end - now)))

    log(f"gave up waiting after {wait}s ({reason or 'admission in progress'})")
    return 75


def main():
    def interrupt(signum, _frame):
        sys.exit(128 + signum)

    for signum in SIGNALS:
        signal.signal(signum, interrupt)
    try:
        if len(sys.argv) < 2:
            raise ValueError("usage: heavy.sh <command...>")
        count = requested_slots()
        directory = Path(os.environ.get("HEAVY_DIR") or Path.home() / ".local/state/coordinator-heavy")
        return run(
            sys.argv[1:], directory, count, positive_integer("HEAVY_WAIT_MAX", "7200"),
            positive_integer("HEAVY_RUN_MAX"), os.environ.get("HEAVY_EXCLUSIVE") == "1",
        )
    except ValueError as error:
        log(str(error))
        return 2
    except (OSError, subprocess.TimeoutExpired) as error:
        log(str(error))
        return 1


if __name__ == '__main__':
    sys.exit(main())
