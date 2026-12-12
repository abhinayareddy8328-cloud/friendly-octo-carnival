# 🧠 HireMind AI: Multi-Agent Resume Screening System

Four independent agents screen resumes against a job description: **extract** structured data, **match** skills, **rank** candidates with a transparent score, and **report** on each one. Change the requirements and candidates are **re-ranked instantly**.

Built with Python and Streamlit. **Deterministic and offline**: no API keys, no internet needed at run time.

| Agent | File | What it does |
|---|---|---|
| 📄 Extraction | `hiremind/agents/extraction.py` | PDF/DOCX/TXT → name, email, phone, education, experience, skills, domain. Missing data stays empty and is flagged, never invented. |
| 🎯 Matching | `hiremind/agents/matching.py` | Skill taxonomy with synonyms (k8s = Kubernetes), any-of groups, implied skills (PostgreSQL ⇒ SQL). Outputs matched / missing / extra skills, **precision** and **recall**. |
| 🏆 Ranking | `hiremind/agents/ranking.py` | Weighted score 0-100 with per-component breakdown, tie-breaks, flags (missing info, irrelevant experience, overqualified). |
| 📝 Report | `hiremind/agents/report.py` | Markdown + PDF evaluation report built from structured data only, then **re-validated** against the data. |

`hiremind/pipeline.py` is the orchestrator (with caching, so re-ranking skips re-extraction).

---

## ▶️ Run it with only VS Code

**You need Python installed** (VS Code is an editor and cannot run Python by itself). Check by opening the VS Code terminal (**Terminal → New Terminal**) and typing `python --version`. If you see 3.9 or newer, continue. If not, install Python from https://www.python.org/downloads/ and **tick "Add python.exe to PATH"** in the installer, then restart VS Code.

1. Unzip the project. In VS Code: **File → Open Folder…** and choose the `HireMind-AI` folder.
2. If VS Code offers to install the recommended **Python** extension, click **Install**.
3. Open the terminal (**Ctrl + `**) and run:
   ```
   python run.py
   ```
   First run creates a `.venv`, installs the dependencies (1-2 minutes, needs internet once) and starts the app. Later runs start in seconds.
4. Your browser opens at **http://localhost:8501**. If not, Ctrl-click that link in the terminal.
5. Click **⚡ Load samples and run demo** in the sidebar.

Other ways to start: press **F5** (choose *HireMind AI: run dashboard*), or **Terminal → Run Build Task**.
On macOS/Linux use `python3 run.py` if `python` is not found. On Windows `py run.py` also works.

### Run the tests
```
python run.py --test
```
(or use the **Testing** beaker icon in the VS Code sidebar, or F5 → *HireMind AI: run tests*). 29 tests cover extraction, matching, ranking, reports, file errors, and the full pipeline.

---

## 🎬 3-minute demo script

1. **Sidebar → ⚡ Load samples and run demo.** Ten resumes (PDF, DOCX, TXT) are screened against the *Senior Backend Engineer* JD.
2. **🏆 Rankings:** scores, verdicts, flags. Point out **Rohan** (missing phone), **Vikram** (missing email), **Meera** (missing experience years + education), and **Divya / Faisal** (irrelevant experience). The stacked chart shows why each person scored what they did.
3. **📝 Candidate Reports:** pick a candidate, show the report and **download the PDF**. Show "Report validated ✅".
4. **Changing requirements:** go to **⚙️ Setup**, pick `ml_platform_engineer.txt` in the sample JD dropdown (or edit skills / weights / minimum years yourself), then click **🚀 Run screening / Re-rank**. In **Rankings**, the **Change** column shows ▲/▼ (Shruti jumps from #5 to #1).
5. **📊 Analytics:** skill coverage matrix, precision/recall, missing-info chart.
6. **🤖 Agents:** the four agents, the run log with timings, and the scoring formula.
7. Upload your own resume (or a broken file) to show the error handling.

## 🧮 Scoring (fully transparent)

```
score = 100 × Σ weight_i × component_i        (weights are normalised to sum to 1)
required   = matched required skills / total required
preferred  = matched preferred skills / total preferred
experience = min(years / minimum years, 1)    (unknown → 0 and flagged)
education  = 1 if level met · 0.5 if one level below · 0 if lower · 0.5 if unknown (flagged)
relevance  = 1 same domain · 0.5 adjacent domain or strong skill overlap · 0 irrelevant (flagged)
Verdict: Strong Fit ≥ 75 · Potential Fit 55-74 · Weak Fit 35-54 · Not Recommended < 35 or irrelevant
```
Default weights: required 40, preferred 15, experience 20, education 10, relevance 15 (adjustable with sliders).
Ties break on matched required skills, then years of experience.

**Precision / recall** (Matching Agent): recall = matched job skills ÷ all job skills; precision = matched job skills ÷ all skills found in the resume.

## 📁 Project layout

```
HireMind-AI/
├── app.py                    Streamlit dashboard
├── run.py                    one-command setup + launcher
├── requirements.txt
├── hiremind/
│   ├── agents/               extraction.py, matching.py, ranking.py, report.py
│   ├── pipeline.py           orchestrator + caching + exports
│   ├── jd.py                 job-description parser
│   ├── fileio.py             PDF / DOCX / TXT reading with error handling
│   ├── skills.py, config.py  skill taxonomy, domains, weights
│   └── models.py             data contracts between agents
├── sample_data/
│   ├── resumes/              10 sample resumes (4 PDF, 3 DOCX, 3 TXT)
│   └── job_descriptions/     backend_engineer.txt, ml_platform_engineer.txt
├── scripts/make_samples.py   regenerates the sample resumes
├── tests/                    29 automated tests
└── .vscode/                  F5 run/debug, tasks, test settings
```

## 🛡️ Error handling

Unsupported types, empty files, corrupt PDFs/DOCX, scanned (image-only) PDFs, files over 10 MB, more than 20 resumes, duplicate filenames, empty job descriptions, and "no skills selected" are all caught with a clear on-screen message. One bad file never stops the batch.

## ➕ Customising

- **New skills / synonyms:** edit `SKILLS` in `hiremind/config.py`.
- **New sample resumes:** add files to `sample_data/resumes/` (or just upload in the UI).
- **Different scoring:** change weights in the UI, or edit `ranking.py`.

## ⚠️ Known limitations (be upfront with judges)

- Rule-based extraction works best on conventional resumes with standard headings (Skills, Experience, Education). Highly graphic or multi-column PDFs may extract imperfectly.
- Scanned image PDFs are not supported (no OCR); the app reports this clearly.
- The skill taxonomy covers ~60 common skills; unlisted skills are not detected until added to `config.py`.

## Troubleshooting

| Problem | Fix |
|---|---|
| `python` is not recognised | Install Python from python.org with "Add to PATH", restart VS Code. On Windows try `py run.py`. |
| Install fails | Check internet, run `python run.py` again. |
| Port 8501 busy | Close the other Streamlit window, or run `.venv\Scripts\python -m streamlit run app.py --server.port 8502` (Windows) / `.venv/bin/python -m streamlit run app.py --server.port 8502`. |
| Windows blocks scripts | Use `python run.py` (it needs no activation scripts). |
