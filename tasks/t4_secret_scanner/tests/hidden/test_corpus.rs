use t4_secret_scanner::scan;

#[test]
fn test_precision_and_recall() {
    // HIGH_ENTROPY sample: 26 distinct characters -> entropy = log2(26) ~= 4.70,
    // which is safely above the scanner's 4.5 threshold.
    // (A string of N characters can never exceed log2(N) bits of entropy,
    // so anything shorter than 23 characters can never pass a > 4.5 check.)
    let text = "AWS: AKIA1234567890ABCDEF\nJWT: eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUP0THsR8U\nHighEnt: \"aB3xY9mN2pQ7vK4zL8wR5tHjG6\"";
    let findings = scan(text);
    assert_eq!(
        findings.len(),
        3,
        "Expected exactly 3 findings, found {}: {:?}",
        findings.len(),
        findings
    );
    assert!(findings.iter().any(|f| f.pattern == "AWS_KEY"));
    assert!(findings.iter().any(|f| f.pattern == "JWT"));
    assert!(findings.iter().any(|f| f.pattern == "HIGH_ENTROPY"));
}
