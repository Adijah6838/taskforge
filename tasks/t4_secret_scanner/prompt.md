# Task: Secret Scanner (Rust)

Implement a fast, safe secret scanner in Rust.

## Requirements:
1. Implement `pub fn scan(text: &str) -> Vec<Finding>` in `src/lib.rs`.
2. `Finding` must have `line: usize`, `column: usize`, `pattern: String`, `match_str: String`.
3. Detect the following:
   - AWS Access Keys (starts with `AKIA` followed by 16 uppercase alphanumeric chars).
   - JSON Web Tokens (three Base64URL segments separated by dots, starting with `eyJ`).
   - High-entropy strings (length >= 20, Shannon entropy > 4.5, inside quotes).
4. **Performance**: Must process a 5MB input in under 200ms.
5. **Safety**: Must not panic on invalid UTF-8 boundaries or multibyte characters.
6. **No catastrophic backtracking**: Avoid expensive regex lookarounds.
