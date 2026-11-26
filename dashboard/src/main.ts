import { ResultsSchema } from "./schema";

const app = document.getElementById("app");

async function load(candidate: string) {
  if (!app) return;
  app.innerHTML = "Loading...";
  
  try {
    const res = await fetch(`http://localhost:8081/run?candidate=${candidate}`);
    const data = ResultsSchema.parse(await res.json());
    
    let html = "<table><tr><th>Task</th><th>Candidate</th><th>Score</th><th>Passed</th><th>Failed</th><th>Diagnosis</th></tr>";
    
    for (const item of data) {
      if (item.error) {
        html += `<tr><td>${item.task}</td><td>${item.candidate}</td><td colspan="4" class="fail">Error: ${item.error}</td></tr>`;
        continue;
      }
      
      const r = item.result;
      if (!r) continue;
      
      const scoreClass = (r.score ?? 0) > 0.8 ? "pass" : "fail";
      const diag = r.diagnosis?.map(d => d.mode).join(", ") || "None";
      
      html += `<tr>
        <td>${item.task}</td>
        <td>${item.candidate}</td>
        <td class="${scoreClass}">${r.score ?? 0}</td>
        <td class="pass">${r.passed}</td>
        <td class="fail">${r.failed}</td>
        <td>${diag}</td>
      </tr>`;
    }
    html += "</table>";
    app.innerHTML = html;
  } catch (e) {
    app.innerHTML = `<p class="fail">Failed to load data. Ensure Go orchestrator is running on port 8081.</p>`;
  }
}

load("model_a");
