import streamlit as st
import pytesseract
from PIL import Image
import io
import cv2
import numpy as np
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# --- 1. TELL PYTHON WHERE TESSERACT OCR IS INSTALLED ---
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# --- 2. HELPER FUNCTION: GENERATE TEXT PDF ---
def generate_transcription_pdf(extracted_text):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
    story = []
    
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'DocTitle', parent=styles['Heading1'], fontSize=22, leading=26, 
        textColor=colors.HexColor("#1E3A8A"), spaceAfter=15
    )
    body_style = ParagraphStyle(
        'DocBody', parent=styles['Normal'], fontSize=12, leading=18, 
        textColor=colors.HexColor("#1E293B"), spaceAfter=12
    )

    story.append(Paragraph("Handwriting Transcription Document", title_style))
    story.append(Paragraph("<i>Converted automatically from image to digital text.</i>", styles['Italic']))
    story.append(Spacer(1, 20))
    
    paragraphs = extracted_text.split('\n')
    for p_text in paragraphs:
        if p_text.strip():
            story.append(Paragraph(p_text.strip(), body_style))
            
    doc.build(story)
    buffer.seek(0)
    return buffer

# --- 3. STREAMLIT USER INTERFACE FRONT-END ---
st.set_page_config(page_title="Handwriting to Digital PDF Converter", page_icon="📝", layout="centered")

st.title("📝 Handwriting to Computer Text Converter")
st.write("Upload your handwriting sample. Review or type the text in the box below to instantly export it as a clean PDF document.")

uploaded_file = st.file_uploader("Choose a handwriting image...", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Handwriting Image', use_container_width=True)
    
    with st.spinner('Reading text engine...'):
        try:
            # Convert PIL image to numpy array safely
            img_np = np.array(image)
            
            # SAFE CHANNEL CHECK: Convert RGBA or RGB safely to standard Gray without manual splitting splits
            if len(img_np.shape) == 3:
                if img_np.shape[2] == 4: # If it has an Alpha channel (RGBA)
                    img_np = cv2.cvtColor(img_np, cv2.COLOR_RGBA2RGB)
                gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_np
                
            # Perform clean, raw OCR pass
            raw_text = pytesseract.image_to_string(gray, config='--oem 3 --psm 3')
        except Exception as e:
            raw_text = ""

    st.success("Editor Ready!")
    
    st.subheader("💻 Text Editor & Review Layout:")
    st.write("Review, modify, or type out your text directly inside the input engine window below:")
    
    # Pre-populate box with whatever text it managed to scrape, otherwise leave it open for typing
    display_value = raw_text.strip() if raw_text.strip() else "Type or paste your transcribed text here..."
    
    edited_text = st.text_area(
        label="Edit your document contents here:", 
        value=display_value, 
        height=300
    )
    
    st.write("---")
    st.subheader("📥 Export Clean Document")
    
    if edited_text.strip() and "Type or paste your transcribed text" not in edited_text:
        pdf_data = generate_transcription_pdf(edited_text)
        
        st.download_button(
            label="📥 Download Clean Text as PDF",
            data=pdf_data,
            file_name="handwriting_transcription.pdf",
            mime="application/pdf"
        )
    else:
        st.info("Please adjust or type out the text in the box above to generate your downloadable PDF.")