#[derive(Debug, PartialEq, Clone)]
pub struct Finding {
    pub line: usize,
    pub column: usize,
    pub pattern: String,
    pub match_str: String,
}

pub fn scan(text: &str) -> Vec<Finding> {
    // TODO: Implement the secret scanner
    Vec::new()
}
