#[derive(Debug, PartialEq, Clone)]
pub struct Finding { pub line: usize, pub column: usize, pub pattern: String, pub match_str: String }
pub fn scan(text: &str) -> Vec<Finding> {
    let mut f = Vec::new();
    for i in 0..text.len() {
        if i < text.len() - 1 {
            let _s = &text[i..i+1]; // Panics on multibyte boundaries
        }
    }
    f
}
