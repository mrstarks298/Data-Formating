# import re
# import copy
# from .html_processing import clean_html_to_text
# from .universal_extractor import enhanced_universal_question_extractor


# def batch_process_with_preview(question_ids):
#     """Process multiple question IDs and return preview results"""
#     from .api_client import fetch_question_from_api
    
#     results = []
    
#     for question_id in question_ids:
#         try:
#             # Fetch original question
#             original_data = fetch_question_from_api(question_id)
            
#             if not original_data:
#                 results.append({
#                     'question_id': question_id,
#                     'status': 'error',
#                     'error': 'Failed to fetch question data'
#                 })
#                 continue
            
#             # Process the question data
#             processed_data, h2_count = process_question_data_for_preview(original_data)
            
#             # Extract H3 preview
#             extraction_data = {'steps': [], 'questions_found': 0, 'images_found': 0}
#             original_json = json.dumps(original_data, indent=2)
#             h3_preview = enhanced_universal_question_extractor(original_json, extraction_data)
            
#             results.append({
#                 'question_id': question_id,
#                 'status': 'success',
#                 'original_data': original_data,
#                 'modified_data': processed_data,
#                 'h3_preview': h3_preview,
#                 'h2_replacements': h2_count,
#                 'changes_summary': f"Found {h2_count} H2 tags to replace with H3"
#             })
            
#         except Exception as e:
#             results.append({
#                 'question_id': question_id,
#                 'status': 'error',
#                 'error': str(e)
#             })
    
#     return results


# def process_question_data_for_preview(data):
#     """Process question data and return processed version + change count"""
#     processed_data = copy.deepcopy(data)
    
#     # Remove specified fields
#     fields_to_remove = ['_id', '__v', 'createdAt', 'updatedAt']
#     removed_fields = []
#     for field in fields_to_remove:
#         if field in processed_data:
#             del processed_data[field]
#             removed_fields.append(field)
    
#     # Replace <h2> with <h3> in scq.question field
#     h2_replacements = 0
#     if 'scq' in processed_data and processed_data['scq'] and 'question' in processed_data['scq']:
#         question_text = processed_data['scq']['question']
#         if question_text:
#             h2_count = question_text.count('<h2>') + question_text.count('</h2>')
#             if h2_count > 0:
#                 question_text = re.sub(r'<h2>', '<h3>', question_text)
#                 question_text = re.sub(r'</h2>', '</h3>', question_text)
#                 processed_data['scq']['question'] = question_text
#                 h2_replacements = h2_count
    
#     return processed_data, h2_replacements


# def detect_changes(original_data, modified_data):
#     """Compare original and modified data to detect if changes were made"""
#     try:
#         import json
        
#         # Convert to JSON strings for comparison (excluding metadata fields)
#         original_clean = copy.deepcopy(original_data)
#         modified_clean = copy.deepcopy(modified_data)
        
#         # Remove fields that are expected to be different
#         fields_to_ignore = ['_id', '__v', 'createdAt', 'updatedAt']
#         for field in fields_to_ignore:
#             original_clean.pop(field, None)
#             modified_clean.pop(field, None)
        
#         # Convert to sorted JSON strings for comparison
#         original_json = json.dumps(original_clean, sort_keys=True)
#         modified_json = json.dumps(modified_clean, sort_keys=True)
        
#         # Return True if they're different, False if they're the same
#         return original_json != modified_json
        
#     except Exception as e:
#         print(f"DEBUG: Error in detect_changes: {str(e)}")
#         # If there's an error comparing, assume changes were made to be safe
#         return True


import re
import copy
import json
from .html_processing import clean_html_to_text
from .universal_extractor import enhanced_universal_question_extractor


def batch_process_with_preview(question_ids):
    """Enhanced batch processing with paragraph option support"""
    from .api_client import fetch_question_from_api
    
    results = []
    
    for question_id in question_ids:
        try:
            # Fetch original question
            original_data = fetch_question_from_api(question_id)
            
            if not original_data:
                results.append({
                    'question_id': question_id,
                    'status': 'error',
                    'error': 'Failed to fetch question data'
                })
                continue
            
            # Process the question data with enhanced paragraph option support
            processed_data, h2_count = process_question_data_for_preview(original_data)
            
            # Extract H3 preview with enhanced extraction
            extraction_data = {'steps': [], 'questions_found': 0, 'images_found': 0}
            original_json = json.dumps(original_data, indent=2)
            h3_preview = enhanced_universal_question_extractor(original_json, extraction_data)
            
            results.append({
                'question_id': question_id,
                'status': 'success',
                'original_data': original_data,
                'modified_data': processed_data,
                'h3_preview': h3_preview,
                'h2_replacements': h2_count,
                'changes_summary': f"Found {h2_count} H2 tags to replace with H3",
                'paragraph_options_detected': check_paragraph_options(original_data),
                'extraction_stats': {
                    'questions_found': extraction_data['questions_found'],
                    'images_found': extraction_data['images_found'],
                    'processing_steps': len(extraction_data['steps'])
                }
            })
            
        except Exception as e:
            results.append({
                'question_id': question_id,
                'status': 'error',
                'error': str(e)
            })
    
    return results


def process_question_data_for_preview(data):
    """Enhanced processing with paragraph option preservation"""
    processed_data = copy.deepcopy(data)
    
    # Remove specified fields
    fields_to_remove = ['_id', '__v', 'createdAt', 'updatedAt']
    removed_fields = []
    for field in fields_to_remove:
        if field in processed_data:
            del processed_data[field]
            removed_fields.append(field)
    
    # Replace <h2> with <h3> in scq.question field while preserving paragraph options
    h2_replacements = 0
    if 'scq' in processed_data and processed_data['scq'] and 'question' in processed_data['scq']:
        question_text = processed_data['scq']['question']
        if question_text:
            h2_count = question_text.count('<h2>') + question_text.count('</h2>')
            if h2_count > 0:
                # Replace h2 tags with h3 while preserving all other HTML structure including paragraph options
                question_text = re.sub(r'<h2>', '<h3>', question_text)
                question_text = re.sub(r'</h2>', '</h3>', question_text)
                processed_data['scq']['question'] = question_text
                h2_replacements = h2_count
    
    return processed_data, h2_replacements


def detect_changes(original_data, modified_data):
    """Enhanced change detection that considers paragraph option preservation"""
    try:
        # Convert to JSON strings for comparison (excluding metadata fields)
        original_clean = copy.deepcopy(original_data)
        modified_clean = copy.deepcopy(modified_data)
        
        # Remove fields that are expected to be different
        fields_to_ignore = ['_id', '__v', 'createdAt', 'updatedAt']
        for field in fields_to_ignore:
            original_clean.pop(field, None)
            modified_clean.pop(field, None)
        
        # Convert to sorted JSON strings for comparison
        original_json = json.dumps(original_clean, sort_keys=True)
        modified_json = json.dumps(modified_clean, sort_keys=True)
        
        # Return True if they're different, False if they're the same
        return original_json != modified_json
        
    except Exception as e:
        print(f"DEBUG: Error in detect_changes: {str(e)}")
        # If there's an error comparing, assume changes were made to be safe
        return True


def check_paragraph_options(data):
    """Check if the question data contains paragraph-wrapped options"""
    try:
        # Check SCQ questions
        if 'scq' in data and data['scq'].get('question'):
            question_html = data['scq']['question']
            if re.search(r'<p[^>]*>\s*\([A-E]\)', question_html, re.IGNORECASE):
                return True
        
        # Check MCQ questions
        if 'mcq' in data and data['mcq'].get('question'):
            question_html = data['mcq']['question']
            if re.search(r'<p[^>]*>\s*\([A-E]\)', question_html, re.IGNORECASE):
                return True
        
        # Check passage questions
        if 'passageQuestion' in data and data['passageQuestion'].get('questions'):
            for q in data['passageQuestion']['questions']:
                if 'scq' in q and q['scq'].get('ques'):
                    ques_html = q['scq']['ques']
                    if re.search(r'<p[^>]*>\s*\([A-E]\)', ques_html, re.IGNORECASE):
                        return True
        
        return False
        
    except Exception as e:
        print(f"DEBUG: Error in check_paragraph_options: {str(e)}")
        return False


def analyze_batch_results(results):
    """Enhanced analysis of batch processing results"""
    analysis = {
        'total_processed': len(results),
        'successful': len([r for r in results if r['status'] == 'success']),
        'failed': len([r for r in results if r['status'] == 'error']),
        'paragraph_options_found': 0,
        'h2_replacements_total': 0,
        'images_found_total': 0,
        'chemistry_questions': 0,
        'processing_strategies': {}
    }
    
    for result in results:
        if result['status'] == 'success':
            # Count paragraph options
            if result.get('paragraph_options_detected', False):
                analysis['paragraph_options_found'] += 1
            
            # Count H2 replacements
            analysis['h2_replacements_total'] += result.get('h2_replacements', 0)
            
            # Count images
            extraction_stats = result.get('extraction_stats', {})
            analysis['images_found_total'] += extraction_stats.get('images_found', 0)
            
            # Check for chemistry indicators
            original_data = result.get('original_data', {})
            if is_chemistry_question(original_data):
                analysis['chemistry_questions'] += 1
    
    return analysis


def is_chemistry_question(data):
    """Check if question appears to be chemistry-related"""
    try:
        chemistry_patterns = [
            r'compound[s]?', r'molecule[s]?', r'formula', r'structure[s]?',
            r'boiling point', r'melting point', r'alcohol', r'ether',
            r'organic', r'reaction', r'assertion.*reason'
        ]
        
        # Check SCQ questions
        if 'scq' in data and data['scq'].get('question'):
            question_html = data['scq']['question']
            for pattern in chemistry_patterns:
                if re.search(pattern, question_html, re.IGNORECASE):
                    return True
        
        # Check subject/chapter tags
        if data.get('subject', '').lower() in ['chemistry', 'organic chemistry']:
            return True
        
        return False
        
    except Exception:
        return False