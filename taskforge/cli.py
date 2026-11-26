import argparse
import json
from pathlib import Path
from taskforge.runner import run_in_docker
from taskforge.validate import validate_task
from taskforge.diagnose import diagnose
from taskforge.scoring import calculate_score

def main():
    parser = argparse.ArgumentParser(prog="taskforge", description="TaskForge: Polyglot Benchmark Task Factory")
    parser.add_argument("--version", action="version", version="taskforge 0.1.0")
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    validate_parser = subparsers.add_parser("validate", help="Validate a task")
    validate_parser.add_argument("task_dir", help="Path to task directory")
    
    validate_all_parser = subparsers.add_parser("validate-all", help="Validate all tasks")
    
    review_parser = subparsers.add_parser("review", help="Review an AI solution")
    review_parser.add_argument("task_dir", help="Path to task directory")
    review_parser.add_argument("solution_dir", help="Path to solution directory")
    review_parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    if args.command == "validate":
        validate_task(Path(args.task_dir))
    elif args.command == "validate-all":
        tasks_dir = Path("tasks")
        for t in tasks_dir.iterdir():
            if t.is_dir() and (t / "task.yaml").exists():
                validate_task(t)
    elif args.command == "review":
        res = run_in_docker(Path(args.task_dir), Path(args.solution_dir))
        score = calculate_score(Path(args.task_dir), res)
        
        # Mock public pass ratio for diagnosis (we'd need a separate run for this in production)
        public_pass_ratio = 1.0 if res.failed == 0 else 0.5 
        diagnosis = diagnose(res, public_pass_ratio)
        
        output = {
            "task": res.task,
            "candidate": res.candidate,
            "passed": res.passed,
            "failed": res.failed,
            "errors": res.errors,
            "duration_s": res.duration_s,
            "timed_out": res.timed_out,
            "score": score,
            "diagnosis": diagnosis
        }
        
        if args.json:
            print(json.dumps(output, indent=2))
        else:
            print(f"--- Review for {res.candidate} on {res.task} ---")
            print(f"Score: {score}")
            print(f"Passed: {res.passed}, Failed: {res.failed}")
            print("Diagnosis:")
            for d in diagnosis:
                print(f"  - {d['mode']}: {d['explanation']}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
