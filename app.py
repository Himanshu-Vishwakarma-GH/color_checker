import streamlit as st
import requests
from bs4 import BeautifulSoup
import re
from PIL import Image
from matplotlib import colors
import pandas as pd

st.title("Color Contrast Checker + Fixer")

# --- Input Options ---
url = st.text_input("Enter website URL (or leave blank to upload screenshot)")
uploaded_file = st.file_uploader("Upload a screenshot (PNG/JPG)", type=["png","jpg"])

# --- Helper Functions ---
def hex_to_rgb(value):
    value = value.strip().lstrip('#')
    lv = len(value)
    return tuple(int(value[i:i+lv//3], 16) for i in range(0, lv, lv//3))

def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(*rgb)

def relative_luminance(rgb):
    r, g, b = [x/255.0 for x in rgb]
    def adjust(c):
        return c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)**2.4
    r, g, b = adjust(r), adjust(g), adjust(b)
    return 0.2126*r + 0.7152*g + 0.0722*b

def contrast_ratio(rgb1, rgb2):
    L1, L2 = relative_luminance(rgb1), relative_luminance(rgb2)
    lighter, darker = max(L1, L2), min(L1, L2)
    return (lighter + 0.05) / (darker + 0.05)

def suggest_fix(text_hex, bg_hex, min_ratio=4.5):
    text_rgb = hex_to_rgb(text_hex)
    bg_rgb = hex_to_rgb(bg_hex)
    ratio = contrast_ratio(text_rgb, bg_rgb)
    if ratio >= min_ratio:
        return text_hex
    for factor in range(1,21):
        new_rgb = tuple(max(0, c - factor*10) for c in text_rgb)
        if contrast_ratio(new_rgb, hex_to_rgb(bg_hex)) >= min_ratio:
            return rgb_to_hex(new_rgb)
    for factor in range(1,21):
        new_rgb = tuple(min(255, c + factor*10) for c in text_rgb)
        if contrast_ratio(new_rgb, hex_to_rgb(bg_hex)) >= min_ratio:
            return rgb_to_hex(new_rgb)
    return text_hex

# --- Named color to HEX ---
def color_to_hex(color_str):
    color_str = color_str.strip().lower()
    if color_str.startswith("#"):
        return color_str
    try:
        return colors.to_hex(color_str)
    except:
        return "#000000"

# --- Extract inline styles ---
def extract_colors(url):
    try:
        r = requests.get(url, timeout=5)
        soup = BeautifulSoup(r.text, "html.parser")
        results = []
        for tag in soup.find_all():
            style = tag.get("style")
            if style:
                style = style.lower()
                text_match = re.search(r'color:\s*([#a-z0-9]+)', style)
                bg_match = re.search(r'background-color:\s*([#a-z0-9]+)', style)

                text_color = color_to_hex(text_match.group(1)) if text_match else "#000000"
                bg_color = color_to_hex(bg_match.group(1)) if bg_match else "#FFFFFF"

                ratio = contrast_ratio(hex_to_rgb(text_color), hex_to_rgb(bg_color))
                status = "✅ Pass" if ratio >= 4.5 else "❌ Fail"
                suggestion = "-" if status == "✅ Pass" else suggest_fix(text_color, bg_color)

                results.append({
                    "Text": text_color,
                    "Background": bg_color,
                    "Ratio": round(ratio,2),
                    "Pass/Fail": status,
                    "Suggested Fix": suggestion
                })

        # --- External CSS scanning ---
        css_links = [link['href'] for link in soup.find_all('link', rel='stylesheet')]
        for css_url in css_links:
            if not css_url.startswith("http"):
                css_url = requests.compat.urljoin(url, css_url)
            try:
                css_r = requests.get(css_url)
                matches = re.findall(r'color\s*:\s*([#a-z0-9]+)', css_r.text, re.I)
                matches += re.findall(r'background-color\s*:\s*([#a-z0-9]+)', css_r.text, re.I)
                for m in matches:
                    m_hex = color_to_hex(m)
                    results.append({
                        "Text": m_hex,
                        "Background": "#FFFFFF",
                        "Ratio": "-",
                        "Pass/Fail": "-",
                        "Suggested Fix": "-"
                    })
            except:
                pass

        return results
    except Exception as e:
        return [{"Error": str(e)}]

# --- Main Logic ---
data = []
if st.button("Check Contrast"):
    if url.strip() != "":
        st.info(f"Fetching colors from {url} ...")
        data = extract_colors(url)
    elif uploaded_file:
        st.info("Screenshot upload detected. (Feature placeholder, OCR future enhancement)")
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Screenshot", use_column_width=True)
    else:
        st.warning("Please enter URL or upload screenshot")

# --- Display Table with Pass/Fail Highlight ---
if data:
    st.success(f"Found {len(data)} color combinations")
    df = pd.DataFrame(data)
    def highlight_pass_fail(val):
        color = 'green' if val == "✅ Pass" else 'red' if val == "❌ Fail" else 'black'
        return f'color: {color}; font-weight: bold'
    st.dataframe(df.style.applymap(highlight_pass_fail, subset=['Pass/Fail']))
