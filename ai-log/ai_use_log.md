# AI-Use Log (Consequential Steps)

1. **Data Filtering & Standard-Library Pivot:**
   - *AI Action:* Generated `analyze_complaints.py` to process all 19,686,396 rows of `complaints.csv` without sampling.
   - *Human Check & Correction:* Initial `pandas` script hit a Windows Smart App Control DLL block; switched to Python standard library `csv` and `re` modules and verified exact partition counts (`201,565` filtered rows; `8,819` lock rows; `160` Revolut rows).

2. **Narrative Availability Verification:**
   - *AI Action:* Suggested extracting verbatim customer complaint quotes from `Consumer complaint narrative`.
   - *Human Check & Correction:* Ran `extract_details.py`, confirming `0` populated narratives in this product slice; rejected synthetic quotes and sourced verbatim quotes from published UK Financial Ombudsman Service (FOS) decisions.

3. **Web Decision View & Landing Page (`index.html`, `app.html`):**
   - *AI Action:* Built responsive HTML/CSS/JS pages wired to `summary.json`, including the Hidden Figure display, What-If Simulator, privacy suppression (`n < 3`), and `localStorage` Voice Route.
   - *Human Check & Correction:* Verified all displayed KPIs and provenance strings against `summary.json` using the 6-question test log.

4. **Primary Source & Citation Audit (10 December 2026):**
   - During quality review, caught an unverified AI-suggested Financial Ombudsman Service reference (`DRN-4512891`) and inaccurate Starling Bank FCA notice metadata. Opened and verified the actual primary PDFs directly—updating the Starling FCA Final Notice to Reference Number `730166` (dated `27 September 2024`) and replacing the FOS quote with verified published Revolut decision `DRN-2195174` (`financial-ombudsman.org.uk/decision/DRN-2195174.pdf`), while clarifying U.S.-to-UK jurisdictional boundaries and labelling the `1.60` pp SLA sensitivity as an explicit executive planning assumption.
