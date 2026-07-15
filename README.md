# 📄 AI OCR Text Enhancer

AI OCR Text Enhancer is a web application built using **Python**, **Streamlit**, and the **OpenAI API** that improves text extracted through Optical Character Recognition (OCR). It automatically corrects spelling mistakes, grammar errors, punctuation, and formatting issues while preserving the original meaning of the content.

This application is ideal for digitizing scanned documents, books, invoices, reports, forms, and other OCR-generated text, making it easier to read and use.

---

# 🚀 Features

* AI-powered OCR text enhancement
* Corrects spelling and grammar
* Restores punctuation
* Improves formatting and readability
* Multiple output styles
* Preserves the original meaning
* Clean and responsive Streamlit interface

---

# 📂 Project Structure

```text
ai-ocr-text-enhancer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── src/
│   ├── generator.py
│   └── prompts.py
│
└── screenshots/
    └── demo.png
```

---

# 🛠️ Tech Stack

* Python
* Streamlit
* OpenAI API
* python-dotenv

---

# 📋 Prerequisites

Before running the application, ensure you have:

* Python 3.9 or later
* OpenAI API Key
* Git (optional)

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/summykumari567/ai-ocr-text-enhancer.git

cd ai-ocr-text-enhancer
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

---

# 💻 How to Use

1. Copy and paste OCR-extracted text into the text area.
2. Select the preferred output style.
3. Click **Enhance Text**.
4. Review the AI-improved version.
5. Copy the enhanced text for further use.

---

# 📌 Example Input

```text
Ths documnt hs ben extacted frm a scnned PDF. Som wrds are misspelled and the punctuatin is incorret.
```

---

# 📌 Example Output

```text
This document has been extracted from a scanned PDF. Some words are misspelled, and the punctuation has been corrected to improve readability while preserving the original meaning.
```

---

# 📸 Screenshot

Save your application screenshot in:

```text
screenshots/demo.png
```

Display it using:

```markdown
![Application Screenshot](screenshots/demo.png)
```

---

# 🔮 Future Enhancements

* Upload image files
* PDF OCR support
* Handwritten text enhancement
* Multi-language OCR correction
* Export to PDF
* Export to DOCX
* Copy to Clipboard
* Batch document processing

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

# 👩‍💻 Author

**Summy Kumari**

GitHub: https://github.com/summykumari567

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub. Your support helps improve future AI projects.
