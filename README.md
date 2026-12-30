# Bioinformatics DNA Analyzer

A beginner-friendly Streamlit web app powered by Biopython.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate       # macOS/Linux
# .venv\Scripts\activate      # Windows
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed in your terminal (usually http://localhost:8501).

## Deploy free with Streamlit Community Cloud

1. Create a GitHub account if you do not already have one.
2. Create a new **public** GitHub repository, for example `bioinformatics-dna-analyzer`.
3. Upload `app.py`, `requirements.txt`, and this `README.md` to the repository's root.
4. Sign in to Streamlit Community Cloud at https://share.streamlit.io/ using GitHub.
5. Choose **Create app**, select your repository and branch, and set the main file path to `app.py`.
6. Click **Deploy**. Streamlit will build the app and provide a public URL.

## Biology assumptions

- The input is assumed to be a DNA **coding (sense) strand**, written 5′ to 3′.
- Transcription uses `T → U` for the coding strand.
- Translation begins at the first nucleotide in the supplied sequence; this is not ORF finding.
- This is an educational tool, not a clinical or validated research pipeline.
