TAXONOMY = {
  "hardcoded_outputs":   "Passes public tests but fails metamorphic/hidden variants.",
  "wrong_order":         "Convergence test shows observed order below nominal.",
  "unit_error":          "Results off by a constant factor (deg/rad, SI vs imperial).",
  "ignores_edge_cases":  "Fails zero/negative/NaN/empty input tests.",
  "numerical_instability": "NaN/inf or error growth for long horizons.",
  "perf_regression":     "Correct but exceeds time limit on large input.",
  "spec_misread":        "Fails tests tied directly to an explicit prompt requirement.",
}

def diagnose(result, public_pass_ratio):
    if result.failed == 0 and not result.timed_out:
        return [] # Perfect score, no diagnosis needed
        
    f = " ".join(result.errors).lower()
    out = []
    if public_pass_ratio == 1.0 and result.failed: out.append("hardcoded_outputs")
    if "convergence" in f:  out.append("wrong_order")
    if "radian" in f or "ratio" in f: out.append("unit_error")
    if "edge" in f or "valueerror" in f: out.append("ignores_edge_cases")
    if "nan" in f or "inf" in f: out.append("numerical_instability")
    if result.timed_out: out.append("perf_regression")
    
    return [{"mode": m, "explanation": TAXONOMY[m]} for m in dict.fromkeys(out)] or \
           [{"mode": "spec_misread", "explanation": TAXONOMY["spec_misread"]}]
