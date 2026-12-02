import argparse
import importlib.util
import sys
import timeit
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def fmt_time(seconds: float) -> str:
    for unit, scale in (("s", 1), ("ms", 1e-3), ("µs", 1e-6)):
        if seconds >= scale:
            return f"{seconds / scale:8.3f} {unit}"
    return f"{seconds / 1e-9:8.3f} ns"

def load_day(year: int, day: int):
    day_dir = ROOT / str(year) / str(day)
    matches = sorted(day_dir.glob("day*.py"))
    if not matches:
        sys.exit(f"No day*.py found in {day_dir}")

    spec = importlib.util.spec_from_file_location(f"aoc_{year}_{day}", matches[0])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def find_solvers(module):
    """Any function defined in the module named *_solution or part*."""
    solvers = {}
    for name, obj in vars(module).items():
        if not callable(obj) or getattr(obj, "__module__", None) != module.__name__:
            continue
        if name.endswith("_solution") or name.startswith("part"):
            solvers[name] = obj
    return solvers

def bench(label, func, repeat):
    timer = timeit.Timer(func)
    number, _ = timer.autorange()  # picks a sensible loop count
    times = timer.repeat(repeat=repeat, number=number)
    best = min(times) / number
    print(f"{label:<20} {fmt_time(best)}   (best of {repeat}, {number} loops)")


def main():
    parser = argparse.ArgumentParser(description="Benchmark an AoC day")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("-r", "--repeat", type=int, default=5)
    parser.add_argument("-f", "--file", default="input.txt")
    args = parser.parse_args()

    module = load_day(args.year, args.day)

    bench("load_data", lambda: module.load_data(args.file), args.repeat)

    data = module.load_data(args.file)
    for name, func in find_solvers(module).items():
        bench(name, lambda f=func: f(data), args.repeat)


if __name__ == "__main__":
    main()