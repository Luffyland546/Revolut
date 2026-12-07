# Abandoned Approaches & Dead Ends

1. **Pandas Ingestion Script (`ImportError: DLL load failed`):**
   - *What happened:* Attempted to parse the 19.68M-row `complaints.csv` file in chunks using `pandas.read_csv()`. Windows Smart App Control blocked compiled `.pyd` binaries inside user `AppData\Roaming\Python\Python312\site-packages\pandas`.
   - *Resolution:* Replaced `pandas` with Python's built-in `csv.DictReader` and `re` standard library modules in `analyze_complaints.py`, processing 100% of rows natively with zero external DLL dependencies.

2. **Automated Customer Quote Extraction from `Consumer complaint narrative`:**
   - *What happened:* Wrote `extract_details.py` to pull verbatim customer narratives from the `Money transfer, virtual currency, or money service` slice (`201,565` rows). Returned `0` populated narratives (`revolut_narratives: []`, `sector_lock_narratives: []`).
   - *Resolution:* Documented the absence of free-text narratives as a formal dataset boundary in the Evidence Appendix and sourced verbatim customer quotes from published UK Financial Ombudsman Service (FOS) decisions on Revolut account freezes.
