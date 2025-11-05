# Multi-Model Assistant

A Streamlit-based multimodal AI assistant that supports both text and image conversations using Groq's API with Llama models.

## Features

- **Text Chat**: Interactive text-based conversations using Llama 3.1 8B Instant model
- **Image Chat**: Upload and analyze images using Llama 4 Scout vision model
- **Conversation Memory**: Maintains context across both text and image conversations
- **Modern UI**: Clean, responsive interface built with Streamlit
- **Fast Inference**: Leverages Groq's high-performance inference API

## Prerequisites

- Python 3.7 or higher
- Groq API key (sign up at [console.groq.com](https://console.groq.com))

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Multi_Model_Assistant
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root and add your Groq API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

## Usage

1. Start the Streamlit application:
```bash
streamlit run app.py
```

2. Open your web browser and navigate to the URL shown in the terminal (typically `http://localhost:8501`)

3. Choose your chat mode:
   - **Text Chat**: For text-based conversations
   - **Image Chat**: For image analysis and discussion

4. Start chatting! The assistant will remember the conversation context throughout your session.

## Project Structure

```
Multi_Model_Assistant/
├── app.py                 # Main Streamlit application
├── text_handler.py        # Text processing with Groq API
├── image_handler.py       # Image processing with vision model
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── images/               # Sample images directory
└── venv/                 # Virtual environment (created during setup)
```

## API Models Used

- **Text Processing**: `llama-3.1-8b-instant` - Fast and efficient for text conversations
- **Image Processing**: `meta-llama/llama-4-scout-17b-16e-instruct` - Vision-capable model for image analysis

## Configuration

The application uses environment variables for configuration. Create a `.env` file with:

```env
GROQ_API_KEY=your_api_key_here
```

## Features in Detail

### Text Chat
- Conversational AI with context memory
- Fast responses using Groq's optimized inference
- Clean chat interface with message history

### Image Chat
- Upload images in JPG, JPEG, or PNG format
- AI-powered image analysis and description
- Contextual conversations about uploaded images
- Automatic image processing and base64 encoding

## Error Handling

The application includes comprehensive error handling for:
- Missing API keys
- Invalid image formats
- API connection issues
- Image processing errors

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

For issues and questions:
1. Check the error messages in the application
2. Verify your API key is correctly set
3. Ensure all dependencies are installed
4. Check the Groq API documentation for model availability

## Dependencies

- `streamlit`: Web application framework
- `groq`: Groq API client
- `pillow`: Image processing
- `python-dotenv`: Environment variable management
- `markdown`: Markdown rendering support

## Interface Preview


