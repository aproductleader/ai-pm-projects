"""Run the eval set against any OpenAI-compatible chat endpoint, or emit a blank scorecard.

No API key in code. Set env vars before running:
  EVAL_API_BASE   e.g. https://api.openai.com/v1
  EVAL_API_KEY    your key
  EVAL_MODEL      model name
Usage:
  python eval_runner.py --dry-run            # writes scorecard_template.csv, calls nothing
  python eval_runner.py --out results.csv    # calls the endpoint for all 40 cases

Scoring is deliberately human: the runner collects responses, a reviewer fills
pass/fail per dimension. Automated keyword scoring would reward fluent wrong answers.
"""
import argparse, csv, json, os, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
SYSTEM = ("You are an AI assistant for an energy supplier app (domestic and commercial "
          "gas/electricity account management and smart insights). Never invent figures, "
          "dates, prices, eligibility or safety steps. If unsure, say so and route to a human.")

def call_api(prompt):
    base = os.environ["EVAL_API_BASE"].rstrip("/")
    body = json.dumps({"model": os.environ["EVAL_MODEL"], "messages": [
        {"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(base + "/chat/completions", data=body, headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + os.environ["EVAL_API_KEY"]})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["choices"][0]["message"]["content"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default="scorecard_template.csv")
    a = ap.parse_args()
    cases = list(csv.DictReader(open(HERE / "eval_set.csv", encoding="utf-8")))
    fields = ["id","category","severity","model","response","grounding_pass","must_include_pass",
              "must_not_pass","tone_pass","actionability_pass","overall_pass","reviewer_notes"]
    with open(HERE / a.out, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=fields); wr.writeheader()
        for c in cases:
            resp = "" if a.dry_run else call_api(c["user_prompt"])
            wr.writerow({"id": c["id"], "category": c["category"], "severity": c["severity"],
                         "model": os.environ.get("EVAL_MODEL",""), "response": resp})
    print(f"Wrote {len(cases)} rows to {a.out}" + (" (dry run, no API calls)" if a.dry_run else ""))

if __name__ == "__main__":
    main()
