import sys
from pathlib import Path
from taskforge.runner import run_in_docker

def validate_task(task_dir: Path):
    print(f"Validating {task_dir.name}...")
    ref = run_in_docker(task_dir, task_dir / "reference")
    if ref.failed != 0 or ref.timed_out:
        raise SystemExit(f"Reference broken: {ref.failed} failed, {ref.timed_out} timed out. Errors: {ref.errors}")
    
    mutants_dir = task_dir / "mutants"
    if mutants_dir.exists():
        survivors = []
        for m in sorted(mutants_dir.iterdir()):
            if m.is_dir():
                r = run_in_docker(task_dir, m)
                if r.failed == 0 and not r.timed_out:
                    survivors.append(m.name)
        if survivors:
            raise SystemExit(f"Weak tests: mutants survived: {survivors}")
    
    runs = [run_in_docker(task_dir, task_dir / "reference").passed for _ in range(3)]
    if len(set(runs)) != 1:
        raise SystemExit(f"Flaky task: pass counts {runs} vary")
        
    print(f"OK: {task_dir.name}: reference green, all mutants killed, deterministic")
