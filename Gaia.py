# -*- coding: utf-8 -*-
"""GAIA ID Link Generator"""

import streamlit as st

# ✅ Page setup
st.set_page_config(page_title="GAIA ID Link Generator", layout="centered")

st.title("🔗 GAIA ID Link Generator")

# Input box
gaia_id = st.text_input("Enter GAIA ID", "")

# If GAIA ID entered
if gaia_id:
    st.subheader("Generated Links:")

    base = "https://data.corp.google.com/sites/56o6we5dkykz"

    links = {
        "Actor Annotations": f"{base}/actor_annotations/?f=gaia_id:eq:{gaia_id}",
        "UGC Profile": f"{base}/ugc_profile/?f=GAIA_ID:eq:{gaia_id}",
        "GMB Profile": f"{base}/gmb_profile/?f=GAIA:eq:{gaia_id}",
        "BB ADMIN": f"https://biztools.corp.google.com/local/business/admin/user/{gaia_id}"
    }

    # Display links as clickable
    for name, url in links.items():
        st.markdown(f"- [{name}]({url})")

  #  # Copy-friendly raw URLs
 #   st.subheader("Raw URLs:")
    #for url in links.values():
     #   st.code(url, language="text")
