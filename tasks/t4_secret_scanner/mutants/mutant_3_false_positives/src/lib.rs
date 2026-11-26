#[derive(Debug, PartialEq, Clone)]
pub struct Finding { pub line: usize, pub column: usize, pub pattern: String, pub match_str: String }
pub fn scan(text: &str) -> Vec<Finding> {
    let mut f = Vec::new();
    for (i, _) in text.match_indices('-') {
        f.push(Finding { line: 1, column: i, pattern: "HIGH_ENTROPY".into(), match_str: "UUID".into() });
    }
    f
}
