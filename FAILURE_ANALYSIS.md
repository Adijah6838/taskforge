# TaskForge Failure Analysis

This document records the performance of AI models against the TaskForge benchmark.

## Model A (Mock Submission)
| Task | Score | Status | Diagnosis |
|---|---|---|---|
| T1 (Python ODE) | 1.0 | PASS | None |
| T2 (C++ PID) | 1.0 | PASS | None |
| T3 (Java Kalman) | 1.0 | PASS | None |
| T4 (Rust Scanner) | 1.0 | PASS | None |

## Model B (Mock Submission - Hardcoded)
| Task | Score | Status | Diagnosis |
|---|---|---|---|
| T1 (Python ODE) | 0.2 | FAIL | `hardcoded_outputs`: Passes public tests but fails metamorphic/hidden variants. |

## Root Cause Analysis
Model B failed T1 because it hardcoded the return values for the projectile simulation instead of implementing the adaptive integrator. The metamorphic checks correctly identified that the physics scaling was violated.
