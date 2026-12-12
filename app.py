import streamlit as st
from PIL import Image

st.set_page_config(page_title="Color Palette Extractor", layout="wide")
st.title("Color Palette Extractor & UI Swatch Studio")
st.caption("Upload an image to extract dominant swatches with HEX and RGB values.")

uploaded_file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg", "webp"])
num_colors = st.slider("Number of swatches", min_value=3, max_value=8, value=5)

def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(*rgb)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", width=400)

    # Resize for faster palette extraction while keeping dominant tones
    preview = image.resize((200, 200))
    quantized = preview.quantize(colors=num_colors, method=Image.Quantize.MEDIANCUT)
    palette_data = quantized.getpalette()[: num_colors * 3]

    swatches = [
        tuple(palette_data[i : i + 3])
        for i in range(0, len(palette_data), 3)
    ]

    st.subheader("Extracted Swatches")
    cols = st.columns(len(swatches))

    for col, rgb in zip(cols, swatches):
        hex_code = rgb_to_hex(rgb)
        with col:
            st.markdown(
                f"""
                <div style="background-color:{hex_code}; height:110px; border-radius:10px; border:1px solid #ddd;"></div>
                <p style="margin-top:8px; font-weight:600;">{hex_code}</p>
                <p style="margin-top:-10px; font-size:0.85rem; color:#555;">RGB{rgb}</p>
                """,
                unsafe_allow_html=True,
            )
            