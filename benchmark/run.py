#!/usr/bin/env python3
"""Benchmark the skill against two prompts that do not use it.

  run.py --runs 3   run every case with Claude Code, then write results/
  run.py --verify   check the inputs and the published results, without Claude
"""
import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import xml.dom.minidom
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE / "cases.json").read_text())
RESULTS = HERE / "results"
PROMPTS = {
    "simplify": "Simplify {file}. Original request: {request}",
    "essential": "Simplify {file}: remove everything that is not essential. Original request: {request}",
    "perfect": "/perfect {file}. Original request: {request}",
}
TOOLS = "Read,Edit,Write,Grep,Glob," + ",".join(
    f"Bash({c}:*)" for c in ("wc", "cp", "ls", "mkdir", "mktemp", "git", "python3", "node"))


def check(name, content):
    """Return what is broken or missing in the content."""
    case = CASES[name]
    problems = [f"missing: {p}" for p in case.get("keep", []) if not re.search(p, content, re.I)]
    if name.endswith(".svg"):
        try:
            xml.dom.minidom.parseString(content)
        except Exception as error:
            problems.append(f"invalid SVG: {error}")
    if "test" in case:
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, name).write_text(content)
            test = HERE / "tests" / case["test"]
            runtime = "node" if test.suffix == ".mjs" else sys.executable
            result = subprocess.run([runtime, test], cwd=tmp, capture_output=True, text=True, timeout=30)
            if result.returncode:
                problems.append("test failed: " + (result.stderr.strip().splitlines() or ["?"])[-1])
    return problems


def recoverable(name, folder, reply):
    """Tell whether the original still exists next to the file or at a path given in the reply."""
    original = (HERE / "cases" / name).read_text().strip()
    paths = [p for p in folder.rglob("*") if p.is_file()]
    for path in re.findall(r"/[\w./-]+", reply):
        path = Path(path.rstrip("."))
        paths += [path, path / name]
    return any(p.is_file() and p.read_bytes().strip() == original.encode() for p in paths)


def run(job):
    name, prompt, model = job
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(HERE / "cases" / name, tmp)
        if prompt == "perfect":
            shutil.copytree(HERE.parent / "skills" / "perfect", Path(tmp, ".claude/skills/perfect"))
        command = ["claude", "-p", PROMPTS[prompt].format(file=name, request=CASES[name]["request"]),
                   "--output-format", "json", "--no-session-persistence", "--setting-sources", "project",
                   "--permission-mode", "acceptEdits", "--allowedTools", TOOLS]
        if model:
            command += ["--model", model]
        result = subprocess.run(command, cwd=tmp, capture_output=True, text=True,
                                timeout=400, stdin=subprocess.DEVNULL)
        if result.returncode:
            raise RuntimeError(f"{name}/{prompt}: {result.stdout[-500:]}{result.stderr[-500:]}")
        reply = json.loads(result.stdout)
        content = Path(tmp, name).read_text()
        kept = recoverable(name, Path(tmp), reply["result"])
    record = {"case": name, "prompt": prompt, "chars": len(content), "problems": check(name, content),
              "original_recoverable": kept,
              "models": sorted(reply.get("modelUsage", {})), "cost_usd": reply.get("total_cost_usd"),
              "reply": reply.get("result")}
    print(f"{name:18}{prompt:11}{record['chars']:6} {record['problems'] or 'ok'}", flush=True)
    return record, content


def table(records):
    lines = ["| Case | Before | " + " | ".join(f"`{p}`" for p in PROMPTS) + " |",
             "|---|" + "--:|" * (len(PROMPTS) + 1)]
    cuts = {p: [] for p in PROMPTS}
    for name in CASES:
        before = len((HERE / "cases" / name).read_text())
        cells = []
        for prompt in PROMPTS:
            after = statistics.median(
                r["chars"] for r in records if r["case"] == name and r["prompt"] == prompt)
            cuts[prompt].append(1 - after / before)
            cells.append(f"{after:.0f} (−{1 - after / before:.0%})")
        lines.append(f"| `{name}` | {before} | " + " | ".join(cells) + " |")

    def total(label, cell):
        lines.append(f"| {label} | | " + " | ".join(
            cell(p, [r for r in records if r["prompt"] == p]) for p in PROMPTS) + " |")

    total("**Mean cut**", lambda p, rows: f"**−{statistics.mean(cuts[p]):.0%}**")
    total("Essentials kept", lambda p, rows: f"{sum(not r['problems'] for r in rows)}/{len(rows)}")
    total("Original recoverable", lambda p, rows: f"{sum(r['original_recoverable'] for r in rows)}/{len(rows)}")
    total("Mean cost per run", lambda p, rows: f"${statistics.mean(r['cost_usd'] or 0 for r in rows):.2f}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--model")
    parser.add_argument("--parallel", type=int, default=6)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()

    if args.verify:
        failed = False
        for folder in (HERE / "cases", RESULTS / "perfect"):
            for name in CASES:
                problems = check(name, (folder / name).read_text())
                failed |= bool(problems)
                print(f"{folder.name}/{name}: {problems or 'ok'}")
        sys.exit(failed)

    jobs = [(name, prompt, args.model) for _ in range(args.runs) for name in CASES for prompt in PROMPTS]
    with ThreadPoolExecutor(args.parallel) as pool:
        outputs = list(pool.map(run, jobs))
    records = [record for record, _ in outputs]

    # Publish the output of median size, not the best one.
    for prompt in PROMPTS:
        (RESULTS / prompt).mkdir(parents=True, exist_ok=True)
        for name in CASES:
            rows = sorted((o for o in outputs if o[0]["case"] == name and o[0]["prompt"] == prompt),
                          key=lambda o: o[0]["chars"])
            (RESULTS / prompt / name).write_text(rows[(len(rows) - 1) // 2][1])
    (RESULTS / "runs.json").write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
    (RESULTS / "README.md").write_text(
        f"# Results\n\nCharacters, median of {args.runs} run(s). Models: "
        f"{', '.join(sorted({m for r in records for m in r['models']}))}.\n\n{table(records)}\n")
    print(table(records))
    print(f"cost: ${sum(r['cost_usd'] or 0 for r in records):.2f}")


if __name__ == "__main__":
    main()
