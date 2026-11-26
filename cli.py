import argparse
import sys

def main():
    parser = argparse.ArgumentParser(prog="taskforge", description="TaskForge: Polyglot Benchmark Task Factory")
    parser.add_argument("--version", action="version", version="taskforge 0.1.0")
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Placeholder for validate command
    validate_parser = subparsers.add_parser("validate", help="Validate a task (reference passes, mutants fail)")
    
    # Placeholder for review command
    review_parser = subparsers.add_parser("review", help="Review an AI solution")
    review_parser.add_argument("task_dir", help="Path to task directory")
    review_parser.add_argument("solution_dir", help="Path to solution directory")
    
    args = parser.parse_args()
    
    if args.command == "validate":
        print("Validate command coming soon.")
    elif args.command == "review":
        print(f"Reviewing {args.solution_dir} against {args.task_dir}...")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()