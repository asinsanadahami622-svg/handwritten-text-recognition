# ✍️ Handwritten Text Recognition System

A Python-based Handwritten Text Recognition application that converts handwritten text from images into editable digital text using Optical Character Recognition (OCR).

The application provides a simple and interactive web interface built with Streamlit, allowing users to upload handwriting images, extract text, edit the results, and download the final document as a PDF.

## 🚀 Features

- 📤 Upload handwritten images (PNG, JPG, JPEG)
- 🔍 Extract text from images using Tesseract OCR
- 🖼️ Image processing using OpenCV
- ✏️ Edit and review extracted text
- 📄 Generate downloadable PDF documents
- 🌐 Interactive web interface using Streamlit

## 🛠️ Technologies Used

- **Python** – Main programming language
- **Streamlit** – Web application interface
- **Tesseract OCR** – Optical Character Recognition
- **OpenCV** – Image processing
- **Pillow (PIL)** – Image handling
- **NumPy** – Image array processing
- **ReportLab** – PDF generation

## ⚙️ How It Works

1. Upload a handwritten text image.
2. The application processes the image.
3. Tesseract OCR extracts text from the image.
4. The extracted text appears in an editable text box.
5. Review or modify the extracted text.
6. Download the final text as a PDF document.

## 📂 Project Structure

```text
handwritten-text-recognition/
│
└── handwritten-text-recognition/
    ├── app.py
    ├── writer_id_model.pth
    └── README.md
```

## 💻 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/asinsanadahami622-svg/handwritten-text-recognition.git
```

### 2. Navigate to the Project Folder

```bash
cd handwritten-text-recognition/handwritten-text-recognition
```

### 3. Install Required Libraries

```bash
pip install streamlit pytesseract pillow opencv-python numpy reportlab
```

### 4. Install Tesseract OCR

Install Tesseract OCR on your computer and configure its executable path in `app.py`.

### 5. Run the Application

```bash
streamlit run app.py
```

## 🎯 Project Objective

The main objective of this project is to simplify the process of converting handwritten documents into editable digital text, making document digitization easier and more convenient.

## 🔮 Future Improvements

- Improve handwriting recognition accuracy.
- Support multiple languages.
- Add advanced image preprocessing techniques.
- Support more image formats.
- Improve the user interface and user experience.

## 👩‍💻 Author

**Asinsana Dahami**

IT Undergraduate | Data Science Enthusiast

- GitHub: [@asinsanadahami622-svg](https://github.com/asinsanadahami622-svg)

---

⭐ If you find this project useful, feel free to star the repository!

