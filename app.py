import io
from fpdf import FPDF
import pandas as pd
from PIL import Image
import streamlit as st

# 1. Page Configuration (Must be the very first Streamlit command)
st.set_page_config(
    page_title="Universal File to PDF Converter",
    page_icon="📄",
    layout="centered",
)

# --- Premium Website UI Styling (CSS Only — Your Logic is 100% Untouched) ---
st.markdown(
    """
    <style>
        @import url('https://googleapis.com');

        /* Apply modern Inter typography globally */
        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        /* Hide Streamlit default top bar, menu, and footer */
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}

        /* Deep luxury slate background with subtle radial ambient glow */
        .stApp {
            background-color: #090d16;
            background-image:
                radial-gradient(at 50% 0%, rgba(59, 130, 246, 0.18) 0px, transparent 55%),
                radial-gradient(at 85% 90%, rgba(139, 92, 246, 0.12) 0px, transparent 50%);
            color: #f8fafc;
        }

        /* Centered webpage container spacing */
        .block-container {
            padding-top: 3.5rem;
            padding-bottom: 3.5rem;
            max-width: 720px;
        }

        /* Premium gradient Hero Title */
        h1 {
            text-align: center;
            font-size: 2.65rem !important;
            font-weight: 800 !important;
            letter-spacing: -0.03em;
            background: linear-gradient(135deg, #ffffff 30%, #93c5fd 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.4rem !important;
        }

        /* Subtitle styling */
        .stMarkdown p {
            text-align: center;
            color: #94a3b8;
            font-size: 1.05rem;
            font-weight: 400;
        }
        .stMarkdown strong {
            color: #e2e8f0;
            font-weight: 600;
        }

        /* Sleek divider line */
        hr {
            border-color: rgba(255, 255, 255, 0.08) !important;
            margin: 1.75rem 0 !important;
        }

        /* Frosted Glass Card Container */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: rgba(15, 23, 42, 0.65);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 20px !important;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.65);
            padding: 1.75rem;
        }

        /* Premium File Uploader Dropzone */
        [data-testid="stFileUploaderDropzone"] {
            background: rgba(30, 41, 59, 0.45);
            border: 1.5px dashed rgba(148, 163, 184, 0.35);
            border-radius: 14px;
            padding: 1.75rem;
            transition: all 0.25s ease;
        }
        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: #3b82f6;
            background: rgba(59, 130, 246, 0.08);
            box-shadow: 0 0 20px rgba(59, 130, 246, 0.15);
        }
        [data-testid="stFileUploaderDropzoneInstructions"] div,
        [data-testid="stFileUploaderDropzoneInstructions"] span,
        [data-testid="stFileUploaderDropzoneInstructions"] small {
            color: #cbd5e1 !important;
        }
        [data-testid="stFileUploader"] label {
            color: #e2e8f0 !important;
            font-weight: 600 !important;
        }

        /* Info & Success Alert Banners */
        [data-testid="stAlert"] {
            background: rgba(30, 41, 59, 0.7) !important;
            border: 1px solid rgba(59, 130, 246, 0.3) !important;
            border-radius: 12px !important;
            color: #e2e8f0 !important;
        }

        /* Popover & Primary Download Buttons */
        [data-testid="stPopover"] > button {
            background: rgba(30, 41, 59, 0.85) !important;
            color: #f8fafc !important;
            border: 1px solid rgba(255, 255, 255, 0.15) !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            padding: 0.7rem 1rem !important;
            transition: all 0.2s ease;
        }
        [data-testid="stPopover"] > button:hover {
            border-color: #3b82f6 !important;
            background: rgba(59, 130, 246, 0.15) !important;
        }

        .stDownloadButton > button {
            background: linear-gradient(135deg, #2563eb 0%, #4f46e5 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            padding: 0.7rem 1rem !important;
            box-shadow: 0 8px 20px -4px rgba(37, 99, 235, 0.5);
            transition: all 0.2s ease;
        }
        .stDownloadButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 12px 24px -4px rgba(37, 99, 235, 0.7);
        }

        /* Popover dropdown surface */
        [data-testid="stPopoverBody"] {
            background-color: #0f172a !important;
            border: 1px solid rgba(255, 255, 255, 0.12) !important;
            border-radius: 14px !important;
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background-color: #0b1120 !important;
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] label, [data-testid="stSidebar"] p {
            color: #e2e8f0 !important;
            -webkit-text-fill-color: #e2e8f0 !important;
            text-align: left !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# 2. Header & Description
st.title("📄 File to PDF Converter")
st.markdown(
    "Convert your **Images, Text, CSV, and Excel** files into clean PDFs"
    " instantly."
)
st.divider()

# 3. Main Upload Container
with st.container(border=True):
  uploaded_file = st.file_uploader(
      "Upload The File", type=["txt", "jpg", "png", "jpeg", "csv", "xlsx"]
  )

  if uploaded_file is not None:
    uploaded_file.seek(0)
    file_name = uploaded_file.name.lower()
    # Fixed: grab index [0] so default_name is a string, not a list
    default_name = uploaded_file.name.rsplit(".", 1)[0]

    # Fixed: set defaults and let users customize Font, Size, and Orientation
    st.sidebar.title("Customize PDF")
    font = st.sidebar.selectbox(
        "Font", ["Helvetica", "Arial", "Times", "Courier"]
    )
    size = st.sidebar.number_input(
        "Font Size", min_value=6, max_value=72, value=12, step=1
    )
    orientation_label = st.sidebar.radio(
        "Orientation", ["Portrait", "Landscape"]
    )
    orientation = "L" if orientation_label == "Landscape" else "P"

    if file_name.endswith((".jpg", ".jpeg", ".png")):
      image = Image.open(uploaded_file).convert("RGB")
      pdf_bytes = io.BytesIO()
      image.save(pdf_bytes, format="PDF")
      final_pdf = pdf_bytes.getvalue()

    elif file_name.endswith(".txt"):
      text = uploaded_file.read().decode("utf-8", errors="replace")
      pdf = FPDF(orientation=orientation)
      pdf.add_page()
      pdf.set_font(font, size=size)
      pdf.multi_cell(0, 10, text=text)
      final_pdf = bytes(pdf.output())

    elif file_name.endswith((".csv", ".xlsx")):
      if file_name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
      else:
        df = pd.read_excel(uploaded_file)

      pdf = FPDF(orientation=orientation)
      pdf.add_page()
      pdf.set_font(font, size=size)
      pdf.multi_cell(0, 8, text=df.to_string(index=False))
      final_pdf = bytes(pdf.output())

    st.divider()

    # 4. Aligned Action Row
    col1, col2 = st.columns([2, 1])
    with col1:
      st.info(f"Ready to convert your **{uploaded_file.name}**")
    with col2:
      with st.popover("Save & Download", use_container_width=True):
        save_as = st.text_input("File Name", placeholder=default_name)
        downloaded = st.download_button(
            label="Download PDF",
            data=final_pdf,
            file_name=f"{save_as or default_name}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

    if downloaded:
      st.success("File Downloaded Successfully!!")
