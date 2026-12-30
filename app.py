import streamlit as st
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction
from io import StringIO

st.set_page_config(
    page_title="BioAnalyzer | DNA Toolkit",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown("""
<style>
    .main { background-color: #0b1220; }
    .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1150px; }
    .hero {
        padding: 1.5rem 1.7rem;
        border: 1px solid rgba(148,163,184,.25);
        border-radius: 18px;
        background: linear-gradient(120deg, rgba(14,116,144,.25), rgba(30,64,175,.18));
        margin-bottom: 1.3rem;
    }
    .muted { color: #94a3b8; }
    div[data-testid="stMetric"] {
        background: rgba(30,41,59,.65);
        border: 1px solid rgba(148,163,184,.2);
        padding: 14px;
        border-radius: 14px;
    }
    .stButton > button { border-radius: 10px; min-height: 2.7rem; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.title("🧬 BioAnalyzer")
    st.caption("A beginner-friendly sequence analysis toolkit")
    page = st.radio(
        "Navigate",
        ["DNA Analyzer", "About & Help"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Built with Python, Streamlit and Biopython")

# ---------- Header ----------
st.markdown("""
<div class="hero">
  <h1 style="margin:0;">Bioinformatics DNA Analyzer</h1>
  <p class="muted" style="margin:.45rem 0 0 0;">
    Transcribe DNA, translate coding sequences, and inspect basic sequence properties.
  </p>
</div>
""", unsafe_allow_html=True)

if page == "About & Help":
    st.header("About this application")
    st.write(
        "BioAnalyzer is a small educational web app for exploring DNA sequences. "
        "It uses Biopython for sequence operations and Streamlit for the interface."
    )
    st.subheader("How to use it")
    st.markdown("""
    1. Paste a DNA **coding-strand** sequence using A, T, G and C, or upload a FASTA file.
    2. Click **Analyze sequence**.
    3. Review the mRNA, translated protein, GC content, sequence length and reverse complement.
    """)
    st.warning(
        "Educational tool only. Translation uses the first nucleotide as the reading-frame start "
        "and does not identify genes or predict biological function. For a real analysis, "
        "confirm strand orientation, reading frame, organism and genetic code."
    )
    st.subheader("Important biology note")
    st.write(
        "The transcription shown here assumes the entered DNA is the coding (sense) strand. "
        "Its mRNA is obtained by replacing T with U. If you enter a template strand instead, "
        "you must first obtain the complementary RNA sequence."
    )
    st.stop()

# ---------- Input ----------
st.subheader("1. Enter your DNA sequence")
st.caption("Enter a DNA coding-strand sequence. Spaces and line breaks are ignored.")

uploaded = st.file_uploader("Or upload a FASTA file", type=["fa", "fasta", "fna", "txt"])
default_sequence = "ATGGCTTTTCAA"
if uploaded is not None:
    raw_file = uploaded.getvalue().decode("utf-8", errors="replace")
    lines = [line.strip() for line in raw_file.splitlines() if line.strip() and not line.startswith(">")]
    default_sequence = "".join(lines)

sequence_text = st.text_area(
    "DNA sequence (5′ → 3′)",
    value=default_sequence,
    height=130,
    placeholder="Example: ATGGCTTTTCAA",
)
col_a, col_b = st.columns([1, 1])
with col_a:
    analyze = st.button("🔬 Analyze sequence", type="primary", use_container_width=True)
with col_b:
    clear = st.button("Clear input", use_container_width=True)

if clear:
    st.rerun()

if analyze:
    dna_text = "".join(sequence_text.upper().split())

    if not dna_text:
        st.error("Please enter a DNA sequence.")
        st.stop()

    invalid = sorted(set(dna_text) - set("ATGC"))
    if invalid:
        st.error("Invalid DNA characters found: " + ", ".join(invalid) + ". Use only A, T, G and C.")
        st.stop()

    dna = Seq(dna_text)
    mrna = dna.transcribe()
    reverse_complement = dna.reverse_complement()
    gc_percent = gc_fraction(dna) * 100
    length = len(dna)

    st.success("Sequence analyzed successfully.")

    st.subheader("2. Sequence summary")
    m1, m2, m3 = st.columns(3)
    m1.metric("Sequence length", f"{length} bp")
    m2.metric("GC content", f"{gc_percent:.2f}%")
    m3.metric("AT content", f"{100-gc_percent:.2f}%")

    st.subheader("3. Transcription and translation")
    r1, r2 = st.columns(2)
    with r1:
        st.markdown("**mRNA sequence (5′ → 3′)**")
        st.code(str(mrna), language=None)
    with r2:
        st.markdown("**Protein sequence (one-letter amino acid codes)**")
        if length % 3:
            st.warning(
                "Sequence length is not divisible by 3. The incomplete final codon "
                "is not translated by Biopython."
            )
        protein = mrna.translate()
        st.code(str(protein), language=None)

    st.subheader("4. Additional sequence information")
    st.markdown("**Reverse complement (5′ → 3′)**")
    st.code(str(reverse_complement), language=None)

    with st.expander("Show nucleotide counts"):
        counts = {base: dna_text.count(base) for base in "ATGC"}
        count_cols = st.columns(4)
        for col, base in zip(count_cols, "ATGC"):
            col.metric(base, counts[base])

    st.download_button(
        "⬇️ Download results as text",
        data=(
            f"DNA: {dna}\n"
            f"mRNA: {mrna}\n"
            f"Protein: {protein}\n"
            f"Reverse complement: {reverse_complement}\n"
            f"Length: {length} bp\n"
            f"GC content: {gc_percent:.2f}%\n"
        ),
        file_name="bioanalyzer_results.txt",
        mime="text/plain",
        use_container_width=True,
    )

st.divider()
st.caption(
    "BioAnalyzer is an educational demonstration. It does not replace validated "
    "bioinformatics pipelines or professional biological interpretation."
)
