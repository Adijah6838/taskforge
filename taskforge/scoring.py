from pathlib import Path
import yaml

def calculate_score(task_dir: Path, result) -> float:
    if result.timed_out:
        return 0.0
    
    total_tests = result.passed + result.failed
    if total_tests == 0:
        return 0.0
        
    # For a real system, we'd map specific test files to rubric weights.
    # For now, we calculate a raw pass ratio as the base score.
    base_score = result.passed / total_tests
    
    # If they failed, we apply a slight penalty, but this can be refined.
    return round(base_score, 2)
