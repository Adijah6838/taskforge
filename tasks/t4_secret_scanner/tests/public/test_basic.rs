use t4_secret_scanner::scan;

#[test]
fn test_basic_aws() {
    let text = "My key is AKIAIOSFODNN7EXAMPLE";
    let findings = scan(text);
    assert_eq!(findings.len(), 1);
    assert_eq!(findings[0].pattern, "AWS_KEY");
}
