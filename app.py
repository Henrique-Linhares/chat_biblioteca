import streamlit as st
import requests
import uuid 

RASA_URL = "http://localhost:5005/webhooks/rest/webhook"

st.set_page_config(page_title="Suporte Bot")
st.title("Suporte ao Cliente")
st.caption("Conectado ao Rasa open source")

if 'sender_id' not in st.session_state:
    st.session_state.sender_id = str(uuid.uuid4())

if 'messages' not in st.session_state:
    st.session_state.messages = []
    
for msg in st.session_state.messages:
    with st.chat_message(msg['role']):       
        st.markdown(msg['content'])          
        
if prompt := st.chat_input("Digite sua mensagem..."):
    
    st.session_state.messages.append({'role': 'user', 'content': prompt})  
    
    with st.chat_message('user'):
        st.markdown(prompt)

    try:
        response = requests.post(
            RASA_URL,
            json={'sender': st.session_state.sender_id, 'message': prompt},
            timeout=30
        )
        
        bot_msgs = response.json()
        
        if bot_msgs:
            for bot_msg in bot_msgs:
                text = bot_msg.get('text', '')
                if text:
                    st.session_state.messages.append({'role': 'assistant', 'content': text})
                    with st.chat_message('assistant'):
                        st.markdown(text)
        else:
            st.session_state.messages.append({'role': 'assistant', 'content': '(Bot não respondeu)'})
            with st.chat_message('assistant'):
                st.markdown('(Bot não respondeu)')
                
    except requests.exceptions.ConnectionError:
        st.error("Não foi possível conectar ao Rasa. Verifique se ele está rodando.")
    except requests.exceptions.Timeout:
        st.error("Timeout: o Rasa demorou mais que 5 segundos para responder")

if st.button("Limpar Conversa"):
    st.session_state.messages = []         
    st.session_state.sender_id = str(uuid.uuid4())
    st.rerun()