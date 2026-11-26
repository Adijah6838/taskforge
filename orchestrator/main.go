package main

import (
"encoding/json"
"fmt"
"net/http"
"os/exec"
"path/filepath"
"sync"
)

type Result struct {
Task      string          `json:"task"`
Candidate string          `json:"candidate"`
Result    json.RawMessage `json:"result"`
Err       string          `json:"error,omitempty"`
}

func runOne(task, cand string) Result {
out, err := exec.Command("python", "-m", "taskforge.cli", "review",
filepath.Join("tasks", task), filepath.Join("submissions", task, cand), "--json").Output()

r := Result{Task: task, Candidate: cand, Result: out}
if err != nil { r.Err = err.Error() }
return r
}

func main() {
tasks := []string{"t1_ode_drag", "t2_pid_fixedpoint", "t3_kalman_1d", "t4_secret_scanner"}

http.HandleFunc("/run", func(w http.ResponseWriter, req *http.Request) {
cand := req.URL.Query().Get("candidate")
if cand == "" { cand = "model_a" }

var wg sync.WaitGroup
results := make([]Result, len(tasks))

for i, t := range tasks {
wg.Add(1)
go func(i int, t string) { 
defer wg.Done()
results[i] = runOne(t, cand) 
}(i, t)
}
wg.Wait()

w.Header().Set("Content-Type", "application/json")
w.Header().Set("Access-Control-Allow-Origin", "*")
json.NewEncoder(w).Encode(results)
})

fmt.Println("Orchestrator running on http://localhost:8081")
err := http.ListenAndServe(":8081", nil)
if err != nil {
fmt.Printf("Server error: %v\n", err)
}
}
