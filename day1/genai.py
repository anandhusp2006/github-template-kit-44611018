import base64
import os

import streamlit as st
from groq import Groq

st.title("Gen AI: describe any image")
key = os.getenv("GROQ_API_KEY") or st.text_input(
    "Groq API key",
    type="password",
)
img = st.file_uploader("Upload image", type=["jpg", "png"])

if img:
    st.image(img, width=300)
    if not key:
        st.warning("Enter a Groq API key to describe the image.")
    else:
        url = f"data:{img.type};base64,{base64.b64encode(img.getvalue()).decode()}"
        try:
            r = Groq(api_key=key).chat.completions.create(
                model="meta-llama/llama-4-scout-17b-16e-instruct",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "What is in this image? 2 lines."},
                            {"type": "image_url", "image_url": {"url": url}},
                        ],
                    }
                ],
            )
            st.success(r.choices[0].message.content)
        except Exception as exc:
            st.error(f"Unable to describe the image: {exc}")