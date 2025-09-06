# Universal Flask Question Processor Pro

A comprehensive Flask web application designed for processing and converting educational questions from various formats into standardized H3-wrapped HTML format. The application provides advanced batch processing capabilities with database integration through the Acadza API.

## 🚀 Features

### Core Functionality
- **Universal Question Processing**: Handles multiple question formats (SCQ, MCQ, Passage Questions, Match Questions)
- **H3 Format Conversion**: Automatically wraps questions in H3 tags for consistent formatting
- **Batch Processing**: Process multiple questions simultaneously with approval workflows
- **Image Preservation**: Maintains image positioning and formatting during processing
- **Chemistry Formula Support**: Enhanced detection and handling of chemistry-related content
- **Paragraph Option Processing**: Advanced support for paragraph-wrapped answer options

### Advanced Capabilities
- **API Integration**: Seamless integration with Acadza API for fetching and updating questions
- **File Upload Support**: Process question IDs from uploaded text files
- **Real-time Preview**: Live preview of processed content before database updates
- **Change Detection**: Intelligent detection of modifications before applying updates
- **Auto-approval Mode**: Option to automatically approve and update processed questions

## 📋 Prerequisites

- Python 3.7+
- Flask
- Required Python packages (see Installation section)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd universal-flask-question-processor
   ```

2. **Install required packages**
   ```bash
   pip install flask requests beautifulsoup4 werkzeug
   ```

3. **Create necessary directories**
   ```bash
   mkdir uploads templates
   ```

4. **Place the HTML template**
   - Ensure `index3.html` is in the `templates/` directory

5. **Run the application**
   ```bash
   python app.py
   ```

The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
├── app.py                    # Main Flask application
├── utils/
│   ├── api_client.py        # Acadza API integration
│   ├── batch_processing.py  # Batch processing utilities
│   ├── html_processing.py   # HTML cleaning and processing
│   ├── question_processors.py # Question type processors
│   └── universal_extractor.py # Universal extraction system
├── templates/
│   └── index3.html          # Frontend interface
├── uploads/                 # File upload directory
└── README.md               # This file
```

## 🔌 API Endpoints

### Core Processing Endpoints

#### `POST /convert_to_h3`
Convert input content to H3-wrapped format.

**Request Body:**
```json
{
    "input_content": "Your question content here"
}
```

**Response:**
```json
{
    "h3_output": "<h3>Processed Question</h3>...",
    "modified_original": "...",
    "stats": {
        "questions_found": 1,
        "images_found": 2,
        "processing_enhancements": [...]
    }
}
```

#### `POST /analyze_input`
Analyze input content and detect question characteristics.

**Request Body:**
```json
{
    "input_content": "Your content to analyze"
}
```

### Batch Processing Endpoints

#### `POST /upload_question_ids`
Upload a text file containing question IDs for batch processing.

**Form Data:**
- `file`: Text file with question IDs (one per line)

#### `POST /batch_process_with_approval`
Process multiple questions with approval workflow.

**Request Body:**
```json
{
    "question_ids": ["id1", "id2", "id3"],
    "auto_approve": false
}
```

#### `POST /approve_and_update`
Approve and update processed questions in the database.

**Request Body:**
```json
{
    "approved_items": [
        {
            "question_id": "id1",
            "modified_data": {...}
        }
    ]
}
```

### Database Integration Endpoints

#### `POST /fetch_question_details`
Fetch question details from Acadza API.

**Request Body:**
```json
{
    "question_id": "your_question_id"
}
```

#### `POST /update_question_database`
Update question in the database.

**Request Body:**
```json
{
    "question_id": "your_question_id",
    "processed_data": {...}
}
```

## 💻 Usage Examples

### Single Question Processing

**Via Web Interface:**
1. Navigate to `http://localhost:5000`
2. Paste your question content in the input area
3. Click "🎯 Universal Convert"
4. Copy the H3-formatted output

**Via API:**
```python
import requests

response = requests.post('http://localhost:5000/convert_to_h3', 
    json={'input_content': 'Your question here'})
result = response.json()
print(result['h3_output'])
```

### Batch Processing

**File Upload Method:**
1. Create a text file with question IDs (one per line)
2. Upload via the web interface
3. Review the processing results
4. Approve or reject changes

**Direct API Method:**
```python
import requests

response = requests.post('http://localhost:5000/batch_process_with_approval', 
    json={
        'question_ids': ['id1', 'id2', 'id3'],
        'auto_approve': False
    })
```

## 🔧 Configuration

### API Configuration
Update the API endpoints in `utils/api_client.py`:

```python
# Acadza API endpoints
FETCH_URL = "https://api.acadza.in/question/details"
UPDATE_URL = "https://api.acadza.in/question/update/field"
```

### File Upload Settings
Configure in `app.py`:

```python
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt'}
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
```

## ✨ Advanced Features

### Question Type Support
- **SCQ (Single Correct Questions)**: Standard multiple choice
- **MCQ (Multiple Choice Questions)**: Multiple answer options
- **Passage Questions**: Reading comprehension with sub-questions
- **Match Questions**: Column matching exercises
- **Assertion-Reason Questions**: Logic-based questions

### Enhanced Processing
- **Paragraph Option Detection**: Automatically detects paragraph-wrapped options
- **Chemistry Formula Support**: Special handling for chemical formulas and structures
- **Image Position Preservation**: Maintains exact image placement during processing
- **Context-Aware H3 Generation**: Intelligent question text extraction for headings

### Processing Statistics
The application provides detailed statistics for each processing operation:
- Questions found and processed
- Images detected and preserved
- Processing steps taken
- Enhancement features applied

## 🔍 Troubleshooting

### Common Issues

**Template not found error**
- Ensure `index3.html` is in the `templates/` folder
- Check file permissions

**API connection failures**
- Verify API endpoints are accessible
- Check network connectivity
- Review API authentication if required

**File upload issues**
- Ensure `uploads/` directory exists and is writable
- Check file size limits
- Verify file format (.txt only)

### Debug Mode
Enable debug mode for development:

```python
app.run(debug=True, port=5000)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the troubleshooting section above
- Review the API documentation
- Open an issue in the repository

## 🔄 Version History

- **v1.0.0**: Initial release with basic question processing
- **v2.0.0**: Added batch processing and API integration
- **v3.0.0**: Enhanced paragraph option support and chemistry detection
- **Current**: Universal processing with advanced features

---

**Note**: This application is designed to work with the Acadza API. Ensure you have proper API access and authentication configured before using the database integration features.
