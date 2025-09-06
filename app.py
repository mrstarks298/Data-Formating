# # app.py - Main Flask Application (Cleaned Version)
# from flask import Flask, render_template, request, jsonify
# import json
# import os
# import copy
# import time
# from werkzeug.utils import secure_filename

# # Import cleaned modules
# from utils.html_processing import (
#     clean_html_to_text,
#     extract_main_question,
#     format_options_advanced,
#     extract_options_with_labels_from_html
# )
# from utils.universal_extractor import (
#     enhanced_universal_question_extractor,
#     enhanced_create_modified_original,
#     enhanced_create_enhanced_modified_original,
#     universal_input_analyzer
# )
# from utils.api_client import (
#     fetch_question_from_api,
#     update_question_in_api
# )
# from utils.batch_processing import (
#     batch_process_with_preview,
#     process_question_data_for_preview,
#     detect_changes
# )

# app = Flask(__name__)

# # Configuration
# UPLOAD_FOLDER = 'uploads'
# ALLOWED_EXTENSIONS = {'txt'}
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# # Ensure upload directory exists
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # CORS headers
# @app.after_request
# def after_request(response):
#     response.headers.add('Access-Control-Allow-Origin', '*')
#     response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
#     response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
#     return response

# # Routes
# @app.route('/')
# def index():
#     template_path = os.path.join(app.template_folder or 'templates', 'index3.html')
#     if os.path.exists(template_path):
#         return render_template('index3.html')
#     else:
#         return '''
#         <h1>Flask Server Running with Enhanced Image Processing</h1>
#         <p>Template not found. Please ensure index3.html is in templates/ folder</p>
#         <p>API endpoints available:</p>
#         <ul>
#             <li>POST /convert_to_h3 - Enhanced with context-aware image processing</li>
#             <li>POST /analyze_input</li>
#             <li>POST /process_question_ids</li>
#             <li>POST /fetch_question_details</li>
#             <li>POST /update_question_database</li>
#             <li>POST /upload_question_ids</li>
#             <li>POST /batch_process_with_approval</li>
#             <li>POST /approve_and_update</li>
#         </ul>
#         '''

# @app.route('/convert_to_h3', methods=['POST'])
# def convert_to_h3():
#     """Universal Flask route to convert any format to H3 with ENHANCED processing"""
#     try:
#         if not request.is_json:
#             return jsonify({'error': 'Content-Type must be application/json'}), 400
            
#         data = request.get_json()
#         if not data:
#             return jsonify({'error': 'No JSON data received'}), 400
            
#         input_content = data.get('input_content', '').strip()
#         if not input_content:
#             return jsonify({'error': 'No input content provided'}), 400
        
#         print(f"DEBUG: Received input content length: {len(input_content)}")
        
#         # Initialize extraction tracking
#         extraction_data = {
#             'steps': [],
#             'questions_found': 0,
#             'images_found': 0
#         }
        
#         # Process using ENHANCED universal extractor
#         h3_output = enhanced_universal_question_extractor(input_content, extraction_data)
#         modified_original = enhanced_create_modified_original(input_content, extraction_data)
        
#         response_data = {
#             'h3_output': h3_output,
#             'modified_original': modified_original,
#             'stats': {
#                 'questions_found': extraction_data['questions_found'],
#                 'images_found': extraction_data['images_found'],
#                 'steps': extraction_data['steps'],
#                 'input_length': len(input_content),
#                 'output_length': len(h3_output)
#             }
#         }
        
#         return jsonify(response_data)
        
#     except json.JSONDecodeError as e:
#         return jsonify({'error': f'Invalid JSON: {str(e)}'}), 400
#     except Exception as e:
#         print(f"DEBUG: Exception in convert_to_h3: {str(e)}")
#         return jsonify({'error': f'Processing error: {str(e)}'}), 500

# @app.route('/analyze_input', methods=['POST'])
# def analyze_input():
#     """Analyze input and return structure information"""
#     try:
#         if not request.is_json:
#             return jsonify({'error': 'Content-Type must be application/json'}), 400
            
#         data = request.get_json()
#         if not data:
#             return jsonify({'error': 'No JSON data received'}), 400
            
#         input_content = data.get('input_content', '').strip()
#         if not input_content:
#             return jsonify({'error': 'No input content provided'}), 400
        
#         analysis = universal_input_analyzer(input_content)
#         return jsonify(analysis)
        
#     except json.JSONDecodeError as e:
#         return jsonify({'error': f'Invalid JSON: {str(e)}'}), 400
#     except Exception as e:
#         print(f"DEBUG: Exception in analyze_input: {str(e)}")
#         return jsonify({'error': f'Analysis error: {str(e)}'}), 500

# @app.route('/upload_question_ids', methods=['POST'])
# def upload_question_ids():
#     """Upload .txt file containing question IDs and process them"""
#     try:
#         if 'file' not in request.files:
#             return jsonify({'error': 'No file provided'}), 400
            
#         file = request.files['file']
        
#         if file.filename == '':
#             return jsonify({'error': 'No file selected'}), 400
            
#         if not allowed_file(file.filename):
#             return jsonify({'error': 'Only .txt files are allowed'}), 400
        
#         # Save uploaded file
#         filename = secure_filename(file.filename)
#         filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#         file.save(filepath)
        
#         # Read question IDs from file
#         question_ids = []
#         with open(filepath, 'r', encoding='utf-8') as f:
#             for line in f:
#                 line = line.strip()
#                 if line and not line.startswith('#'):
#                     question_ids.append(line)
        
#         # Clean up uploaded file
#         os.remove(filepath)
        
#         if not question_ids:
#             return jsonify({'error': 'No valid question IDs found in file'}), 400
        
#         print(f"DEBUG: Loaded {len(question_ids)} question IDs from file")
        
#         # Process the question IDs
#         results = batch_process_with_preview(question_ids)
        
#         return jsonify({
#             'success': True,
#             'total_questions': len(question_ids),
#             'processed_results': results,
#             'message': f'Successfully processed {len(question_ids)} question IDs from {filename}'
#         })
        
#     except Exception as e:
#         print(f"DEBUG: Exception in upload_question_ids: {str(e)}")
#         return jsonify({'error': f'File processing error: {str(e)}'}), 500

# @app.route('/batch_process_with_approval', methods=['POST'])
# def batch_process_with_approval():
#     """Process question IDs with preview and approval workflow"""
#     try:
#         data = request.get_json()
#         if not data:
#             return jsonify({'error': 'No data received'}), 400
            
#         question_ids = data.get('question_ids', [])
#         auto_approve = data.get('auto_approve', False)
        
#         if not question_ids:
#             return jsonify({'error': 'No question IDs provided'}), 400
        
#         results = []
#         approval_required = []
        
#         for question_id in question_ids:
#             try:
#                 # Fetch original question
#                 print(f"Fetching question {question_id}...")
#                 original_data = fetch_question_from_api(question_id)
                
#                 if not original_data:
#                     results.append({
#                         'question_id': question_id,
#                         'status': 'error',
#                         'error': 'Failed to fetch question data'
#                     })
#                     continue
                
#                 # Process and create H3 version
#                 extraction_data = {'steps': [], 'questions_found': 0, 'images_found': 0}
                
#                 # Convert original to H3 format
#                 original_json = json.dumps(original_data, indent=2)
#                 h3_output = enhanced_universal_question_extractor(original_json, extraction_data)
                
#                 # Create modified version
#                 modified_data = enhanced_create_enhanced_modified_original(original_data)
                
#                 preview_item = {
#                     'question_id': question_id,
#                     'status': 'pending_approval',
#                     'original_data': original_data,
#                     'modified_data': modified_data,
#                     'h3_preview': h3_output,
#                     'extraction_stats': {
#                         'questions_found': extraction_data['questions_found'],
#                         'images_found': extraction_data['images_found'],
#                         'processing_steps': len(extraction_data['steps'])
#                     },
#                     'changes_detected': detect_changes(original_data, modified_data)
#                 }
                
#                 if auto_approve:
#                     # Auto-update if approved
#                     update_success = update_question_in_api(question_id, modified_data)
#                     if update_success:
#                         preview_item['status'] = 'updated'
#                         preview_item['message'] = 'Successfully updated in database'
#                     else:
#                         preview_item['status'] = 'update_failed'
#                         preview_item['error'] = 'Failed to update in database'
                
#                 results.append(preview_item)
                
#                 if not auto_approve and preview_item['changes_detected']:
#                     approval_required.append(question_id)
                
#             except Exception as e:
#                 results.append({
#                     'question_id': question_id,
#                     'status': 'error',
#                     'error': str(e)
#                 })
        
#         return jsonify({
#             'results': results,
#             'total_processed': len(question_ids),
#             'pending_approval': len(approval_required),
#             'approval_required_ids': approval_required,
#             'auto_approve_mode': auto_approve,
#             'summary': {
#                 'successful': len([r for r in results if r['status'] in ['updated', 'pending_approval']]),
#                 'failed': len([r for r in results if r['status'] == 'error']),
#                 'needs_approval': len(approval_required)
#             }
#         })
        
#     except Exception as e:
#         print(f"DEBUG: Exception in batch_process_with_approval: {str(e)}")
#         return jsonify({'error': f'Batch processing error: {str(e)}'}), 500

# @app.route('/approve_and_update', methods=['POST'])
# def approve_and_update():
#     """Approve specific questions and update them in database"""
#     try:
#         data = request.get_json()
#         approved_items = data.get('approved_items', [])
        
#         if not approved_items:
#             return jsonify({'error': 'No items to approve'}), 400
        
#         update_results = []
        
#         for item in approved_items:
#             question_id = item.get('question_id')
#             modified_data = item.get('modified_data')
            
#             if not question_id or not modified_data:
#                 update_results.append({
#                     'question_id': question_id or 'unknown',
#                     'status': 'error',
#                     'error': 'Missing question_id or modified_data'
#                 })
#                 continue
            
#             # Update in Acadza database
#             success = update_question_in_api(question_id, modified_data)
            
#             update_results.append({
#                 'question_id': question_id,
#                 'status': 'updated' if success else 'failed',
#                 'message': 'Successfully updated' if success else 'Update failed'
#             })
        
#         successful_updates = len([r for r in update_results if r['status'] == 'updated'])
        
#         return jsonify({
#             'results': update_results,
#             'summary': {
#                 'total_approved': len(approved_items),
#                 'successful_updates': successful_updates,
#                 'failed_updates': len(approved_items) - successful_updates
#             }
#         })
        
#     except Exception as e:
#         print(f"DEBUG: Exception in approve_and_update: {str(e)}")
#         return jsonify({'error': f'Approval processing error: {str(e)}'}), 500

# @app.route('/fetch_question_details', methods=['POST'])
# def fetch_question_details():
#     """Fetch details for a single question ID"""
#     try:
#         data = request.get_json()
#         if not data:
#             return jsonify({'error': 'No data received'}), 400
            
#         question_id = data.get('question_id', '').strip()
#         if not question_id:
#             return jsonify({'error': 'No question ID provided'}), 400
        
#         # Fetch from API
#         question_data = fetch_question_from_api(question_id)
        
#         if question_data:
#             return jsonify({
#                 'success': True,
#                 'question_data': question_data
#             })
#         else:
#             return jsonify({
#                 'success': False,
#                 'error': 'Failed to fetch question data'
#             })
            
#     except Exception as e:
#         print(f"DEBUG: Exception in fetch_question_details: {str(e)}")
#         return jsonify({'error': f'Fetch error: {str(e)}'}), 500

# @app.route('/update_question_database', methods=['POST'])
# def update_question_database():
#     """Update question in the database"""
#     try:
#         data = request.get_json()
#         if not data:
#             return jsonify({'error': 'No data received'}), 400
            
#         question_id = data.get('question_id', '').strip()
#         processed_data = data.get('processed_data', {})
        
#         if not question_id or not processed_data:
#             return jsonify({'error': 'Missing question_id or processed_data'}), 400
        
#         # Update in database
#         success = update_question_in_api(question_id, processed_data)
        
#         if success:
#             return jsonify({
#                 'success': True,
#                 'message': f'Question {question_id} updated successfully'
#             })
#         else:
#             return jsonify({
#                 'success': False,
#                 'error': 'Failed to update question in database'
#             })
            
#     except Exception as e:
#         print(f"DEBUG: Exception in update_question_database: {str(e)}")
#         return jsonify({'error': f'Update error: {str(e)}'}), 500

# @app.route('/process_question_ids', methods=['POST'])
# def process_question_ids():
#     """Process question IDs from uploaded file"""
#     try:
#         data = request.get_json()
#         if not data:
#             return jsonify({'error': 'No data received'}), 400
            
#         question_ids = data.get('question_ids', [])
#         if not question_ids:
#             return jsonify({'error': 'No question IDs provided'}), 400
        
#         print(f"DEBUG: Processing {len(question_ids)} question IDs")
        
#         results = []
#         for question_id in question_ids:
#             try:
#                 # Fetch question details
#                 question_data = fetch_question_from_api(question_id)
#                 if question_data:
#                     # Process the question data
#                     original_json = json.dumps(question_data, indent=2)
#                     processed_data, h2_count = process_question_data_for_preview(question_data)
                    
#                     # Extract H3 preview
#                     extraction_data = {'steps': [], 'questions_found': 0, 'images_found': 0}
#                     h3_preview = enhanced_universal_question_extractor(original_json, extraction_data)
                    
#                     results.append({
#                         'question_id': question_id,
#                         'status': 'success',
#                         'original_data': question_data,
#                         'modified_data': processed_data,
#                         'h3_preview': h3_preview,
#                         'h2_replacements': h2_count,
#                         'changes_summary': f"Found {h2_count} H2 tags to replace with H3"
#                     })
#                 else:
#                     results.append({
#                         'question_id': question_id,
#                         'status': 'error',
#                         'error': 'Failed to fetch question data'
#                     })
                    
#             except Exception as e:
#                 results.append({
#                     'question_id': question_id,
#                     'status': 'error',
#                     'error': str(e)
#                 })
        
#         return jsonify({
#             'results': results,
#             'total_processed': len(question_ids),
#             'successful': len([r for r in results if r['status'] == 'success']),
#             'failed': len([r for r in results if r['status'] == 'error'])
#         })
        
#     except Exception as e:
#         print(f"DEBUG: Exception in process_question_ids: {str(e)}")
#         return jsonify({'error': f'Processing error: {str(e)}'}), 500

# if __name__ == '__main__':
#     app.run(debug=True, port=5000)


# app.py - Enhanced Flask Application with Paragraph Option Support
from flask import Flask, render_template, request, jsonify
import json
import os
import copy
import time
from werkzeug.utils import secure_filename
import re

# Import enhanced modules
from utils.html_processing import (
    clean_html_to_text,
    extract_main_question,
    format_options_advanced,
    extract_options_with_labels_from_html
)
from utils.universal_extractor import (
    enhanced_universal_question_extractor,
    enhanced_create_modified_original,
    enhanced_create_enhanced_modified_original,
    universal_input_analyzer
)
from utils.api_client import (
    fetch_question_from_api,
    update_question_in_api
)
from utils.batch_processing import (
    batch_process_with_preview,
    process_question_data_for_preview,
    detect_changes,
    check_paragraph_options,
    analyze_batch_results
)

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# CORS headers
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

# Routes
@app.route('/')
def index():
    template_path = os.path.join(app.template_folder or 'templates', 'index3.html')
    if os.path.exists(template_path):
        return render_template('index3.html')
    else:
        return '''
        <h1>Enhanced Flask Server with Paragraph Option Support</h1>
        <p>Template not found. Please ensure index3.html is in templates/ folder</p>
        <p>Enhanced API endpoints available:</p>
        <ul>
            <li>POST /convert_to_h3 - Enhanced with paragraph-wrapped option support</li>
            <li>POST /analyze_input - Enhanced analysis including paragraph option detection</li>
            <li>POST /process_question_ids - Enhanced with paragraph option preservation</li>
            <li>POST /fetch_question_details - Enhanced question fetching</li>
            <li>POST /update_question_database - Enhanced database updates</li>
            <li>POST /upload_question_ids - Enhanced file processing</li>
            <li>POST /batch_process_with_approval - Enhanced batch processing with paragraph support</li>
            <li>POST /approve_and_update - Enhanced approval workflow</li>
        </ul>
        '''

@app.route('/convert_to_h3', methods=['POST'])
def convert_to_h3():
    """Enhanced Flask route to convert any format to H3 with paragraph option support"""
    try:
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
            
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data received'}), 400
            
        input_content = data.get('input_content', '').strip()
        if not input_content:
            return jsonify({'error': 'No input content provided'}), 400
        
        print(f"DEBUG: Received input content length: {len(input_content)}")
        
        # Initialize extraction tracking
        extraction_data = {
            'steps': [],
            'questions_found': 0,
            'images_found': 0
        }
        
        # Check for paragraph options before processing
        has_paragraph_options = bool(re.search(r'<p[^>]*>\s*\([A-E]\)', input_content, re.IGNORECASE))
        
        # Process using ENHANCED universal extractor with paragraph support
        h3_output = enhanced_universal_question_extractor(input_content, extraction_data)
        modified_original = enhanced_create_modified_original(input_content, extraction_data)
        
        response_data = {
            'h3_output': h3_output,
            'modified_original': modified_original,
            'stats': {
                'questions_found': extraction_data['questions_found'],
                'images_found': extraction_data['images_found'],
                'steps': extraction_data['steps'],
                'input_length': len(input_content),
                'output_length': len(h3_output),
                'paragraph_options_detected': has_paragraph_options,
                'processing_enhancements': [
                    'Paragraph-wrapped option support',
                    'Enhanced image position preservation',
                    'Chemistry formula detection',
                    'Context-aware H3 generation'
                ]
            }
        }
        
        return jsonify(response_data)
        
    except json.JSONDecodeError as e:
        return jsonify({'error': f'Invalid JSON: {str(e)}'}), 400
    except Exception as e:
        print(f"DEBUG: Exception in enhanced convert_to_h3: {str(e)}")
        return jsonify({'error': f'Processing error: {str(e)}'}), 500

@app.route('/analyze_input', methods=['POST'])
def analyze_input():
    """Enhanced input analysis with paragraph option detection"""
    try:
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
            
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data received'}), 400
            
        input_content = data.get('input_content', '').strip()
        if not input_content:
            return jsonify({'error': 'No input content provided'}), 400
        
        analysis = universal_input_analyzer(input_content)
        return jsonify(analysis)
        
    except json.JSONDecodeError as e:
        return jsonify({'error': f'Invalid JSON: {str(e)}'}), 400
    except Exception as e:
        print(f"DEBUG: Exception in enhanced analyze_input: {str(e)}")
        return jsonify({'error': f'Analysis error: {str(e)}'}), 500

@app.route('/upload_question_ids', methods=['POST'])
def upload_question_ids():
    """Enhanced file upload with paragraph option analysis"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
            
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
            
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only .txt files are allowed'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Read question IDs from file
        question_ids = []
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    question_ids.append(line)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        if not question_ids:
            return jsonify({'error': 'No valid question IDs found in file'}), 400
        
        print(f"DEBUG: Loaded {len(question_ids)} question IDs from file")
        
        # Process the question IDs with enhanced processing
        results = batch_process_with_preview(question_ids)
        batch_analysis = analyze_batch_results(results)
        
        return jsonify({
            'success': True,
            'total_questions': len(question_ids),
            'processed_results': results,
            'batch_analysis': batch_analysis,
            'message': f'Successfully processed {len(question_ids)} question IDs from {filename}'
        })
        
    except Exception as e:
        print(f"DEBUG: Exception in enhanced upload_question_ids: {str(e)}")
        return jsonify({'error': f'File processing error: {str(e)}'}), 500

@app.route('/batch_process_with_approval', methods=['POST'])
def batch_process_with_approval():
    """Enhanced batch processing with paragraph option support and approval workflow"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data received'}), 400
            
        question_ids = data.get('question_ids', [])
        auto_approve = data.get('auto_approve', False)
        
        if not question_ids:
            return jsonify({'error': 'No question IDs provided'}), 400
        
        results = []
        approval_required = []
        
        for question_id in question_ids:
            try:
                # Fetch original question
                print(f"Fetching question {question_id}...")
                original_data = fetch_question_from_api(question_id)
                
                if not original_data:
                    results.append({
                        'question_id': question_id,
                        'status': 'error',
                        'error': 'Failed to fetch question data'
                    })
                    continue
                
                # Check for paragraph options
                has_paragraph_options = check_paragraph_options(original_data)
                
                # Process and create H3 version with enhanced processing
                extraction_data = {'steps': [], 'questions_found': 0, 'images_found': 0}
                
                # Convert original to H3 format
                original_json = json.dumps(original_data, indent=2)
                h3_output = enhanced_universal_question_extractor(original_json, extraction_data)
                
                # Create modified version with enhanced processing
                modified_data = enhanced_create_enhanced_modified_original(original_data)
                
                preview_item = {
                    'question_id': question_id,
                    'status': 'pending_approval',
                    'original_data': original_data,
                    'modified_data': modified_data,
                    'h3_preview': h3_output,
                    'extraction_stats': {
                        'questions_found': extraction_data['questions_found'],
                        'images_found': extraction_data['images_found'],
                        'processing_steps': len(extraction_data['steps'])
                    },
                    'changes_detected': detect_changes(original_data, modified_data),
                    'paragraph_options_detected': has_paragraph_options,
                    'enhancement_features': [
                        'Paragraph option preservation' if has_paragraph_options else 'Standard option processing',
                        'Enhanced image positioning',
                        'Context-aware H3 generation',
                        'Chemistry formula support'
                    ]
                }
                
                if auto_approve:
                    # Auto-update if approved
                    update_success = update_question_in_api(question_id, modified_data)
                    if update_success:
                        preview_item['status'] = 'updated'
                        preview_item['message'] = 'Successfully updated in database with enhanced processing'
                    else:
                        preview_item['status'] = 'update_failed'
                        preview_item['error'] = 'Failed to update in database'
                
                results.append(preview_item)
                
                if not auto_approve and preview_item['changes_detected']:
                    approval_required.append(question_id)
                
            except Exception as e:
                results.append({
                    'question_id': question_id,
                    'status': 'error',
                    'error': str(e)
                })
        
        # Analyze batch results
        batch_analysis = analyze_batch_results(results)
        
        return jsonify({
            'results': results,
            'total_processed': len(question_ids),
            'pending_approval': len(approval_required),
            'approval_required_ids': approval_required,
            'auto_approve_mode': auto_approve,
            'batch_analysis': batch_analysis,
            'summary': {
                'successful': len([r for r in results if r['status'] in ['updated', 'pending_approval']]),
                'failed': len([r for r in results if r['status'] == 'error']),
                'needs_approval': len(approval_required),
                'paragraph_options_found': batch_analysis['paragraph_options_found'],
                'chemistry_questions': batch_analysis['chemistry_questions']
            }
        })
        
    except Exception as e:
        print(f"DEBUG: Exception in enhanced batch_process_with_approval: {str(e)}")
        return jsonify({'error': f'Batch processing error: {str(e)}'}), 500

@app.route('/approve_and_update', methods=['POST'])
def approve_and_update():
    """Enhanced approval and update with paragraph option preservation"""
    try:
        data = request.get_json()
        approved_items = data.get('approved_items', [])
        
        if not approved_items:
            return jsonify({'error': 'No items to approve'}), 400
        
        update_results = []
        
        for item in approved_items:
            question_id = item.get('question_id')
            modified_data = item.get('modified_data')
            
            if not question_id or not modified_data:
                update_results.append({
                    'question_id': question_id or 'unknown',
                    'status': 'error',
                    'error': 'Missing question_id or modified_data'
                })
                continue
            
            # Update in database with enhanced processing
            success = update_question_in_api(question_id, modified_data)
            
            update_results.append({
                'question_id': question_id,
                'status': 'updated' if success else 'failed',
                'message': 'Successfully updated with enhanced processing' if success else 'Update failed',
                'paragraph_support_applied': item.get('paragraph_options_detected', False)
            })
        
        successful_updates = len([r for r in update_results if r['status'] == 'updated'])
        
        return jsonify({
            'results': update_results,
            'summary': {
                'total_approved': len(approved_items),
                'successful_updates': successful_updates,
                'failed_updates': len(approved_items) - successful_updates,
                'enhancement_applied': 'Paragraph option support and enhanced processing'
            }
        })
        
    except Exception as e:
        print(f"DEBUG: Exception in enhanced approve_and_update: {str(e)}")
        return jsonify({'error': f'Approval processing error: {str(e)}'}), 500

@app.route('/fetch_question_details', methods=['POST'])
def fetch_question_details():
    """Enhanced question details fetching with paragraph option analysis"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data received'}), 400
            
        question_id = data.get('question_id', '').strip()
        if not question_id:
            return jsonify({'error': 'No question ID provided'}), 400
        
        # Fetch from API
        question_data = fetch_question_from_api(question_id)
        
        if question_data:
            # Analyze the question for enhanced features
            has_paragraph_options = check_paragraph_options(question_data)
            
            return jsonify({
                'success': True,
                'question_data': question_data,
                'analysis': {
                    'paragraph_options_detected': has_paragraph_options,
                    'question_type': question_data.get('questionType', 'unknown'),
                    'subject': question_data.get('subject', 'unknown'),
                    'enhancement_recommendations': [
                        'Apply paragraph option processing' if has_paragraph_options else 'Use standard option processing',
                        'Enhanced image preservation',
                        'Context-aware H3 generation'
                    ]
                }
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to fetch question data'
            })
            
    except Exception as e:
        print(f"DEBUG: Exception in enhanced fetch_question_details: {str(e)}")
        return jsonify({'error': f'Fetch error: {str(e)}'}), 500

@app.route('/update_question_database', methods=['POST'])
def update_question_database():
    """Enhanced database update with paragraph option preservation"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data received'}), 400
            
        question_id = data.get('question_id', '').strip()
        processed_data = data.get('processed_data', {})
        
        if not question_id or not processed_data:
            return jsonify({'error': 'Missing question_id or processed_data'}), 400
        
        # Update in database with enhanced processing
        success = update_question_in_api(question_id, processed_data)
        
        if success:
            return jsonify({
                'success': True,
                'message': f'Question {question_id} updated successfully with enhanced processing',
                'enhancements_applied': [
                    'Paragraph option support',
                    'Enhanced image preservation',
                    'Context-aware formatting'
                ]
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to update question in database'
            })
            
    except Exception as e:
        print(f"DEBUG: Exception in enhanced update_question_database: {str(e)}")
        return jsonify({'error': f'Update error: {str(e)}'}), 500

@app.route('/process_question_ids', methods=['POST'])
def process_question_ids():
    """Enhanced question ID processing with paragraph option support"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data received'}), 400
            
        question_ids = data.get('question_ids', [])
        if not question_ids:
            return jsonify({'error': 'No question IDs provided'}), 400
        
        print(f"DEBUG: Processing {len(question_ids)} question IDs with enhanced processing")
        
        results = []
        for question_id in question_ids:
            try:
                # Fetch question details
                question_data = fetch_question_from_api(question_id)
                if question_data:
                    # Process the question data with enhanced processing
                    original_json = json.dumps(question_data, indent=2)
                    processed_data, h2_count = process_question_data_for_preview(question_data)
                    
                    # Extract H3 preview with enhanced processing
                    extraction_data = {'steps': [], 'questions_found': 0, 'images_found': 0}
                    h3_preview = enhanced_universal_question_extractor(original_json, extraction_data)
                    
                    # Check for paragraph options
                    has_paragraph_options = check_paragraph_options(question_data)
                    
                    results.append({
                        'question_id': question_id,
                        'status': 'success',
                        'original_data': question_data,
                        'modified_data': processed_data,
                        'h3_preview': h3_preview,
                        'h2_replacements': h2_count,
                        'changes_summary': f"Found {h2_count} H2 tags to replace with H3",
                        'paragraph_options_detected': has_paragraph_options,
                        'extraction_stats': {
                            'questions_found': extraction_data['questions_found'],
                            'images_found': extraction_data['images_found'],
                            'processing_steps': len(extraction_data['steps'])
                        },
                        'enhancements_applied': [
                            'Paragraph option processing' if has_paragraph_options else 'Standard option processing',
                            'Enhanced image preservation',
                            'Context-aware H3 generation'
                        ]
                    })
                else:
                    results.append({
                        'question_id': question_id,
                        'status': 'error',
                        'error': 'Failed to fetch question data'
                    })
                    
            except Exception as e:
                results.append({
                    'question_id': question_id,
                    'status': 'error',
                    'error': str(e)
                })
        
        # Analyze results
        batch_analysis = analyze_batch_results(results)
        
        return jsonify({
            'results': results,
            'total_processed': len(question_ids),
            'successful': len([r for r in results if r['status'] == 'success']),
            'failed': len([r for r in results if r['status'] == 'error']),
            'batch_analysis': batch_analysis,
            'enhancement_summary': {
                'paragraph_options_found': batch_analysis['paragraph_options_found'],
                'chemistry_questions': batch_analysis['chemistry_questions'],
                'total_images_processed': batch_analysis['images_found_total']
            }
        })
        
    except Exception as e:
        print(f"DEBUG: Exception in enhanced process_question_ids: {str(e)}")
        return jsonify({'error': f'Processing error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)