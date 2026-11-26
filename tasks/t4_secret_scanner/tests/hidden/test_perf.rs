use t4_secret_scanner::scan;
use std::time::Instant;

#[test]
fn test_5mb_performance() {
    let mut text = String::new();
    for _ in 0..100000 {
        text.push_str("This is just some random text to fill up the buffer 1234567890\n");
    }
    let start = Instant::now();
    let _ = scan(&text);
    let duration = start.elapsed();
    assert!(duration.as_millis() < 200, "Performance failed: took {} ms", duration.as_millis());
}
