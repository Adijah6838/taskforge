FROM rust:1.75-slim
WORKDIR /work

# Pre-fetch dependencies
RUN mkdir -p /tmp/dummy/src && cd /tmp/dummy && \
    printf '[package]\nname = "dummy"\nversion = "0.1.0"\nedition = "2021"\n\n[dependencies]\nregex = "1"\n' > Cargo.toml && \
    echo 'pub fn dummy() {}' > src/lib.rs && \
    cargo build --release

CMD ["bash", "-c", "cp -r /work/solution /tmp/solution && mkdir -p /tmp/solution/tests && cp /work/tests/public/* /tmp/solution/tests/ 2>/dev/null || true; cp /work/tests/hidden/* /tmp/solution/tests/ 2>/dev/null || true; cd /tmp/solution && cargo test --release --offline"]
