# Color Contrast Checker + Fixer

A **web-based accessibility tool** built with Python and Streamlit that helps designers and developers check the color contrast of websites and suggests fixes for colors that fail accessibility standards.  

---

## Features

- ✅ **Inline and external CSS color extraction**  
- ✅ **Contrast ratio calculation** based on WCAG standards  
- ✅ **Auto color fixer** for failed contrasts (suggests accessible color alternatives)  
- ✅ **Named color support** (`white`, `red`, etc.)  
- ✅ **Screenshot upload placeholder** (future OCR enhancement)  
- ✅ **Pass/Fail highlights** in results table for easy visual reference  
- ✅ **Single file application** (`app.py`) for easy deployment  

---

## Screenshots

![App Screenshot]
<img width="742" height="882" alt="image" src="https://github.com/user-attachments/assets/af4b5e98-b5e7-49a4-9d0c-4e73606fd1d9" />

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Himanshu-Vishwakarma-GH/color_checker.git
````

2. Create and activate a virtual environment:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit app:

```bash
streamlit run app.py
```

---

## Usage

1. **URL Input:** Enter a website URL and click "Check Contrast".
2. **Screenshot Upload:** Upload a PNG/JPG screenshot (placeholder for future OCR-based color analysis).
3. **View Results:** A scrollable table displays:

   * Text color
   * Background color
   * Contrast ratio
   * Pass/Fail status
   * Suggested Fix for accessibility

---

## Technology Stack

* Python 3
* [Streamlit](https://streamlit.io/)
* [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/)
* [Pillow](https://pillow.readthedocs.io/)
* [Matplotlib](https://matplotlib.org/) (for named color conversion)

---

## Contributing

Contributions are welcome!

* Fork the repository
* Create a new branch for your feature or fix
* Open a Pull Request

---

## Future Enhancements

* OCR-based text color detection from screenshots
* More advanced CSS scanning and parsing
* Export suggested fixes as CSS file

---

## License

This project is licensed under the MIT License.

---
