import os
from groq import Groq
from PIL import Image
import base64
import io
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def llm_model_image(user_text, image_path, conversation_history=None):
    """
    Process image and text using Groq API with Llama 4 Scout (vision model)
    Supports conversation context for better image-related discussions
    """
    # Get API key from environment variable
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not set")
    
    # Initialize Groq client
    client = Groq(api_key=api_key)
    
    system_prompt = """
    You are a helpful assistant .You are
    supposed to answer accurately and precisely to the user's questions about images. 
    Maintain a conversational tone and remember the context of the conversation about this image.
    Be descriptive and helpful in your responses.
    """
    
    try:
        # Open and process the image
        image = Image.open(image_path)
        
        # Convert image to base64 for API
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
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
                # Skip image messages in history to avoid confusion
                if "image" not in msg:
                    messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })
        
        # Add current user message with image
        messages.append({
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": user_text
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{img_str}"
                    }
                }
            ]
        })
        
        # Call Groq API with vision-capable model
        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",  # Vision-capable Llama 4 model
            messages=messages,
            max_tokens=1000,
            temperature=0.7
        )
        
        result = response.choices[0].message.content
        return result
        
    except Exception as e:
        return f"Error processing image: {str(e)}"
