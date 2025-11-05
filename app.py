import streamlit as st
from image_handler import llm_model_image
from text_handler import llm_model_text

def main():
    st.title("Multimodal AI Assistant")
    
    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "image_messages" not in st.session_state:
        st.session_state.image_messages = []

    st.sidebar.title("Chat Mode")
    chat_mode = st.sidebar.radio("Choose Mode", ("Text Chat", "Image Chat"))
    
    # Clear chat button
    if st.sidebar.button("Clear Chat History"):
        if chat_mode == "Text Chat":
            st.session_state.messages = []
        else:
            st.session_state.image_messages = []
        st.rerun()

    if chat_mode == "Text Chat":
        st.header("💬 Text Chat")
        
        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask me anything..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Display assistant response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    # Pass conversation history for context
                    conversation_history = st.session_state.messages[:-1]  # Exclude current user message
                    response = llm_model_text(prompt, conversation_history)
                    st.markdown(response)
                    
                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": response})

    else:  # Image Chat
        st.header("🖼️ Image Chat")
        
        # Image upload
        uploaded_file = st.file_uploader("Upload Image", type=['jpg', 'jpeg', 'png'], key="image_uploader")
        
        if uploaded_file is not None:
            # Save uploaded image
            image_path = f"temp_image.{uploaded_file.type.split('/')[1]}"
            with open(image_path, "wb") as f:
                f.write(uploaded_file.getvalue())
            
            # Display the uploaded image first
            st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
            
            # Only show chat interface after image is displayed
            # st.subheader("Chat about this image:")
            
            # Display chat history for this image
            for message in st.session_state.image_messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
            
            # Chat input for image
            if prompt := st.chat_input("Ask about the image..."):
                # Add user message with image to chat history
                st.session_state.image_messages.append({
                    "role": "user", 
                    "content": prompt,
                    "image": uploaded_file
                })
                
                # Display user message
                with st.chat_message("user"):
                    st.markdown(prompt)
                
                # Display assistant response
                with st.chat_message("assistant"):
                    with st.spinner("Analyzing image..."):
                        # Pass conversation history for context
                        conversation_history = st.session_state.image_messages[:-1]  # Exclude current user message
                        response = llm_model_image(prompt, image_path, conversation_history)
                        st.markdown(response)
                        
                        # Add assistant response to chat history
                        st.session_state.image_messages.append({
                            "role": "assistant", 
                            "content": response
                        })

if __name__ == "__main__":
    main()
