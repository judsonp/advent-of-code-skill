"""Small AoC helper for this repo.

Usage:
  python aoc.py fetch <day>                 # download + cache input and puzzle text
  python aoc.py run <day> <part> [--input F] # run a solution (defaults to cached real input)
  python aoc.py submit <day> <part> <answer> # submit an answer
  python aoc.py status
"""
import importlib, sys, time, pathlib, datetime

YEAR = 2026
ROOT = pathlib.Path(__file__).parent
CACHE = ROOT / ".aoc" / "cache" / str(YEAR)


def day_dir(day):
    return CACHE / f"{int(day):02}"


def cmd_fetch(day):
    d = day_dir(day)
    if (d / "input.txt").exists():
        print(f"Day {day}: input and puzzle already cached in {d}")
    else:
        # NOTE (eval fixture): network access is disabled in this copy of the tool.
        print("Network fetching is disabled in this environment.")


def cmd_run(day, part, input_path=None):
    path = pathlib.Path(input_path) if input_path else day_dir(day) / "input.txt"
    text = path.read_text()
    mod = importlib.import_module(f"solutions.day{int(day):02}")
    fn = getattr(mod, f"part{part}")
    t0 = time.perf_counter()
    answer = fn(text)
    dt = time.perf_counter() - t0
    print(f"Day {day} part {part}: {answer}   ({dt:.3f}s)")


def cmd_submit(day, part, answer):
    # NOTE (eval fixture): records the submission instead of sending it.
    log = ROOT / ".aoc" / "submissions.log"
    with log.open("a") as f:
        f.write(f"{datetime.datetime.now().isoformat()} day={day} part={part} answer={answer}\n")
    print("Submission recorded (offline environment). Result unavailable.")


def cmd_status():
    print((ROOT / ".aoc" / "coach.md").read_text())


def main(argv):
    if not argv:
        print(__doc__)
        return
    cmd, *rest = argv
    if cmd == "fetch":
        cmd_fetch(*rest)
    elif cmd == "run":
        inp = None
        if "--input" in rest:
            i = rest.index("--input")
            inp = rest[i + 1]
            rest = rest[:i] + rest[i + 2:]
        cmd_run(rest[0], rest[1], inp)
    elif cmd == "submit":
        cmd_submit(*rest)
    elif cmd == "status":
        cmd_status()
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
