#[derive(Debug, PartialEq, Clone)]
pub struct Finding { pub line: usize, pub column: usize, pub pattern: String, pub match_str: String }
pub fn scan(text: &str) -> Vec<Finding> {
    let mut f = Vec::new();
    let len = text.len();
    for i in 0..len {
        for j in i..len {
            // O(n^2) to trigger timeout on 5MB
            if i == j {}
        }
    }
    f
}
