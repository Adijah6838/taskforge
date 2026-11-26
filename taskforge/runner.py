from __future__ import annotations
import json, subprocess, time, pathlib, tempfile, re
from dataclasses import dataclass
import yaml

@dataclass
class RunResult:
    task: str
    candidate: str
    passed: int
    failed: int
    errors: list[str]
    duration_s: float
    timed_out: bool

def run_in_docker(task_dir: pathlib.Path, solution_dir: pathlib.Path, timeout: int = 60) -> RunResult:
    task = yaml.safe_load((task_dir / "task.yaml").read_text())
    image = f"taskforge/{task['id']}"
    subprocess.run(["docker", "build", "-t", image, str(task_dir)], check=True)
    out = pathlib.Path(tempfile.mkdtemp())
    cmd = ["docker", "run", "--rm", "--network=none", "--memory=1g", "--cpus=2",
           "-v", f"{solution_dir.resolve()}:/work/solution:ro",
           "-v", f"{(task_dir/'tests').resolve()}:/work/tests:ro",
           "-v", f"{out}:/out", image]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        timed_out = False
    except subprocess.TimeoutExpired:
        return RunResult(task["id"], solution_dir.name, 0, 0, ["TIMEOUT"], time.time() - t0, True)
    
    report_file = out / "report.json"
    if report_file.exists():
        # Python (pytest-json-report)
        report = json.loads(report_file.read_text())
        summary = report.get("summary", {})
        passed = summary.get("passed", 0)
        failed = summary.get("failed", 0)
        errors = [t["nodeid"] for t in report.get("tests", []) if t["outcome"] == "failed"]
    else:
        stdout = p.stdout or ""
        stderr = p.stderr or ""
        passed = stdout.count("[PASS]") + stdout.count(" ... ok")
        failed = stdout.count(" ... FAILED")
        
        # Parse Maven Surefire summary
        maven_match = re.search(r"Tests run: (\d+), Failures: (\d+), Errors: (\d+)", stdout)
        if maven_match:
            passed = int(maven_match.group(1)) - int(maven_match.group(2)) - int(maven_match.group(3))
            failed = int(maven_match.group(2)) + int(maven_match.group(3))

        errors = []
        if failed > 0 or (p.returncode != 0 and passed == 0):
            failed = max(1, failed)
            combined_out = (stdout + "\n" + stderr).strip()
            errors.append(f"Process failed. Output:\n{combined_out[-500:]}")
            
    return RunResult(task["id"], solution_dir.name, passed, failed, errors, time.time() - t0, timed_out)
