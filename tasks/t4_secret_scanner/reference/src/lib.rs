use regex::Regex;

#[derive(Debug, PartialEq, Clone)]
pub struct Finding {
    pub line: usize,
    pub column: usize,
    pub pattern: String,
    pub match_str: String,
}

pub fn scan(text: &str) -> Vec<Finding> {
    let mut findings = Vec::new();
    
    let aws_re = Regex::new(r"AKIA[0-9A-Z]{16}").unwrap();
    let jwt_re = Regex::new(r"eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+").unwrap();

    for mat in aws_re.find_iter(text) {
        findings.push(make_finding(text, mat.start(), mat.end(), "AWS_KEY"));
    }

    for mat in jwt_re.find_iter(text) {
        findings.push(make_finding(text, mat.start(), mat.end(), "JWT"));
    }

    let mut in_quote = false;
    let mut quote_start = 0;
    let mut quote_char = ' ';
    
    for (i, c) in text.char_indices() {
        if c == '"' || c == '\'' {
            if !in_quote {
                in_quote = true;
                quote_start = i;
                quote_char = c;
            } else if c == quote_char {
                in_quote = false;
                let s = &text[quote_start + 1..i];
                if s.len() >= 20 && calculate_entropy(s) > 4.5 {
                    findings.push(make_finding(text, quote_start + 1, i, "HIGH_ENTROPY"));
                }
            }
        }
    }

    findings.sort_by_key(|f| (f.line, f.column));
    findings
}

fn make_finding(text: &str, start: usize, end: usize, pattern_name: &str) -> Finding {
    let before = &text[..start];
    let line = before.matches('\n').count() + 1;
    let column = before.chars().rev().take_while(|&c| c != '\n').count() + 1;
    
    Finding {
        line,
        column,
        pattern: pattern_name.to_string(),
        match_str: text[start..end].to_string(),
    }
}

fn calculate_entropy(s: &str) -> f64 {
    if s.is_empty() { return 0.0; }
    let mut counts = std::collections::HashMap::new();
    let len = s.len() as f64;
    for c in s.chars() {
        *counts.entry(c).or_insert(0) += 1;
    }
    let mut entropy = 0.0;
    for &count in counts.values() {
        let p = count as f64 / len;
        entropy -= p * p.log2();
    }
    entropy
}
