use std::process::{Command, Stdio};
use std::time::{Duration, Instant};
use std::{env, thread};

fn main() {
    let args: Vec<String> = env::args().skip(1).collect();
    if args.len() < 2 {
        eprintln!("Usage: sandbox <timeout_sec> <command> [args...]");
        std::process::exit(1);
    }
    let timeout_s: u64 = args[0].parse().expect("timeout seconds must be an integer");
    let mut child = Command::new(&args[1])
        .args(&args[2..])
        .stdout(Stdio::inherit())
        .stderr(Stdio::inherit())
        .spawn()
        .expect("spawn failed");

    let start = Instant::now();
    loop {
        match child.try_wait().unwrap() {
            Some(status) => std::process::exit(status.code().unwrap_or(1)),
            None if start.elapsed() > Duration::from_secs(timeout_s) => {
                let _ = child.kill();
                eprintln!("TIMEOUT after {}s", timeout_s);
                std::process::exit(124);
            }
            None => thread::sleep(Duration::from_millis(20)),
        }
    }
}
