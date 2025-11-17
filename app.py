import streamlit as st
import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai = openai.OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def transcreve_audio(file_audio, prompt=None):
    """aqui é uma função para transcrever o audio usando a api da openai"""
    if file_audio:
        transcription = openai.audio.transcriptions.create(
            model="whisper-1",
            language="pt",
            response_format="text",
            file=file_audio,
            prompt=prompt   
        )
        return transcription
        
        
    return None

def main():
    """funcao principal da aplicação"""
    st.header(" 🎤 App Transcript", divider=True ) 
    st.subheader(" transcreva audios e vídeos") 
    
    tabs = ["vídeo", "áudio"]
    tab_video, tab_audio = st.tabs(tabs)
    with tab_video:
        st.markdown("teste em vídeo")
    with tab_audio:
        st.markdown("teste em áudio")
        prompt_audio = st.text_input("digite o seu prompt:")
        file_audio = st.file_uploader("adicione um arquivo de áudio .mp3", type=["mp3"])
        if file_audio:
            transcricao_audio = transcreve_audio(file_audio, prompt_audio) 
            if transcricao_audio:
                st.write(transcricao_audio)
            else:
                st.error(" erro ao transcrever o áudio")
        

if __name__ == "__main__":
    main()