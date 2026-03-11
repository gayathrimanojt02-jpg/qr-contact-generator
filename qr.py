import streamlit as st
import qrcode
from io import BytesIO

st.set_page_config(page_title="vCard QR Generator", layout="centered")
st.title("📇 Contact Card QR Generator (vCard)")

with st.form("vcard_form"):
    full_name = st.text_input("Full Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email")
    company = st.text_input("Company")
    title = st.text_input("Job Title")
    website = st.text_input("Website / URL")
    address = st.text_input("Address")
    submitted = st.form_submit_button("Generate QR")

if submitted:
    vcard = f"""BEGIN:VCARD
VERSION:3.0
FN:{full_name}
N:{full_name}
TEL:{phone}
EMAIL:{email}
ORG:{company}
TITLE:{title}
URL:{website}
ADR:{address}
END:VCARD
"""

    qr = qrcode.make(vcard)

    buf = BytesIO()
    qr.save(buf, format="PNG")

    st.image(buf.getvalue(), caption="Scan to add contact", use_container_width=False)

    st.download_button(
        label="Download QR",
        data=buf.getvalue(),
        file_name="contact_qr.png",
        mime="image/png"
    )
