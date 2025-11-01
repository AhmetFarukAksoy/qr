import streamlit as st
import pyqrcode
data=st.text_input("QR verisini giriniz")
qr=pyqrcode.create(data)
boyut=st.slider("boyut seç",1,25)
qr.png("qr.png",scale=boyut)

if qr:
    st.image("qr.png")
#pip install streamlit
#pip install pyqrcode
#pip install pypng