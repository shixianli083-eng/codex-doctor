import itertools
import sys
import time


COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "red": "\033[31m",
    "cyan": "\033[36m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "gray": "\033[90m",
}


def supports_color():
    return sys.stdout.isatty()


def colorize(text, color, enabled=True):
    if not enabled:
        return text
    return f"{COLORS.get(color, '')}{text}{COLORS['reset']}"


def run_with_progress(label, func, animate=True):
    def timed_call():
        started_at = time.perf_counter()
        result = func()
        elapsed_ms = (time.perf_counter() - started_at) * 1000

        if isinstance(result, list):
            for item in result:
                if getattr(item, "elapsed_ms", None) is None:
                    item.elapsed_ms = elapsed_ms
        elif hasattr(result, "elapsed_ms"):
            result.elapsed_ms = elapsed_ms

        return result

    if not animate:
        return timed_call()

    if not sys.stdout.isatty():
        print(f"⏳ {label}...")
        return timed_call()

    frames = itertools.cycle(["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"])
    start = time.time()
    while time.time() - start < 0.25:
        sys.stdout.write(f"\r{next(frames)} {label}...")
        sys.stdout.flush()
        time.sleep(0.05)

    result = timed_call()
    if isinstance(result, list) and result:
        elapsed_ms = getattr(result[0], "elapsed_ms", None)
    else:
        elapsed_ms = getattr(result, "elapsed_ms", None)
    elapsed = f" ({elapsed_ms:.0f} ms)" if elapsed_ms is not None else ""

    sys.stdout.write(f"\r✅ {label} 完成{elapsed}\n")
    sys.stdout.flush()
    return result
