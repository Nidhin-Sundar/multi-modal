import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def llm_model_text(user_text, conversation_history=None):
    """
    Process text queries using Groq API with optional conversation context
    """
    # Get API key from environment variable
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not set")
    
    # Initialize Groq client
    client = Groq(api_key=api_key)
    
    system_prompt = """
    You are a helpful assistant. You are
    supposed to answer accurately and precisely to the user's questions. 
    Maintain a conversational tone and remember the context of the conversation.
    """
    
    try:
        # Prepare messages for the API
        messages = []
        
        # Add system message
        messages.append({
            "role": "system",
            "content": system_prompt
        })
        
        # Add conversation history if provided
        if conversation_history:
            for msg in conversation_history:
                messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
        
        # Add current user message
        messages.append({
            "role": "user",
            "content": user_text
        })
        
        # Call Groq API
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Fast and efficient model
            messages=messages,
            max_tokens=1000,
            temperature=0.7
        )
        
        result = response.choices[0].message.content
        return result
        
    except Exception as e:
        return f"Error processing text: {str(e)}" 