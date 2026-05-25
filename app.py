import streamlit as st
import whisper
import os

st.set_page_config(page_title="Malayalam Speech-to-Text", page_icon="🎙️")

st.title("🎙️ മലയാളം Speech-to-Text AI")
st.write("നിങ്ങളുടെ ഓഡിയോ ഫയൽ അപ്‌ലോഡ് ചെയ്ത് ടെക്സ്റ്റ് ആക്കി മാറ്റുക.")

# Whisper മോഡൽ ലോഡ് ചെയ്ത് മാറ്റിവെക്കുന്നു (ആവർത്തിച്ച് ലോഡ് ചെയ്യാതിരിക്കാൻ)
@st.cache_resource
def load_model():
    return whisper.load_model("base")

model = load_model()

# ഫയൽ അപ്‌ലോഡർ
uploaded_file = st.file_uploader("ഓഡിയോ ഫയൽ തിരഞ്ഞെടുക്കുക...", type=["mp3", "wav", "m4a"])

if uploaded_file is not None:
    # അപ്‌ലോഡ് ചെയ്ത ഫയൽ താൽക്കാലികമായി സേവ് ചെയ്യുന്നു
    with open("temp_audio.mp3", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.audio(uploaded_file, format="audio/mp3")
    
    if st.button("ടെക്സ്റ്റ് ആക്കി മാറ്റുക"):
        with st.spinner("ഓഡിയോ പ്രോസസ്സ് ചെയ്യുന്നു... ദയവായി കാത്തിരിക്കൂ..."):
            try:
                # Transcription
                result = model.transcribe("temp_audio.mp3", language="ml")
                
                st.success("വിജയകരമായി പൂർത്തിയായി!")
                st.subheader("ലഭിച്ച ടെക്സ്റ്റ്:")
                st.text_area("", value=result["text"], height=250)
                
            except Exception as e:
                st.error(f"ഒരു എറർ സംഭവിച്ചു: {e}")
            finally:
                # താൽക്കാലിക ഫയൽ ഡിലീറ്റ് ചെയ്യുന്നു
                if os.path.exists("temp_audio.mp3"):
                    os.remove("temp_audio.mp3")