.PHONY: setup validate review dashboard test
setup:      ; pip install -e . pytest pytest-json-report pyyaml numpy && cd dashboard && npm i
validate:   ; python -m taskforge.cli validate-all
review:     ; python -m taskforge.cli review tasks/t1_ode_drag submissions/t1_ode_drag/model_a
dashboard:  ; (cd orchestrator && go run main.go) & (cd dashboard && npm run dev)
test:       ; pytest -q taskforge/tests && (cd orchestrator && go test ./...) && (cd sandbox && cargo test)
