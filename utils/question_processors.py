# import re
# import json
# from .html_processing import (
#     enhanced_extract_and_preserve_images_fixed,
#     clean_html_to_text,
#     extract_main_question,
#     format_options_advanced,
#     extract_options_with_labels_from_html,
#     format_options_preserve_vertical_layout
# )


# def enhanced_process_scq_question_fixed(scq, extraction_data):
#     """MAIN SCQ PROCESSOR - Fixed version that preserves exact image positions"""
#     if not scq.get('question'):
#         extraction_data['steps'].append('Empty SCQ question - using default H3')
#         return '<h3>Question</h3>\n'
    
#     question_html = scq['question']
#     print(f"DEBUG: Fixed SCQ processing: '{question_html[:200]}...'")
    
#     # Use the fixed extraction function
#     result_data = enhanced_extract_and_preserve_images_fixed(question_html)
    
#     if len(result_data) == 3:  # Complex processing returned structured HTML
#         clean_text, all_images, result_html = result_data
#         extraction_data['images_found'] += len(all_images)
#         extraction_data['steps'].append(f'Fixed SCQ: preserved exact positions with {len(all_images)} images')
#         print(f"DEBUG: Fixed result: '{result_html[:300]}...'")
#         return result_html + '\n'
#     else:  # Fallback
#         clean_text, preserved_images = result_data
#         extraction_data['images_found'] += len(preserved_images)
        
#         question_text = extract_main_question(clean_text) if clean_text.strip() else "Visual Question"
        
#         result = f'<h3>{question_text}</h3>\n'
        
#         if preserved_images:
#             for img in preserved_images:
#                 result += f'{img}\n'
#             result += '\n'
        
#         extraction_data['steps'].append(f'Fallback SCQ: {question_text[:50]}... with {len(preserved_images)} images')
#         return result + '\n'


# def enhanced_process_mcq_question(mcq, extraction_data):
#     """MAIN MCQ PROCESSOR - Universal H3 MCQ processor that handles all cases"""
#     question_html = mcq.get('question', '')
#     answers = mcq.get('answer', [])
    
#     # Process question HTML
#     if question_html:
#         # Use enhanced extraction - ALWAYS returns H3 wrapped
#         result_data = enhanced_extract_and_preserve_images_fixed(question_html)
        
#         if len(result_data) == 3:  # Complex processing
#             clean_text, all_images, result_html = result_data
#             extraction_data['images_found'] += len(all_images)
#             extraction_data['steps'].append(f'Enhanced MCQ: H3 wrapped with {len(all_images)} images')
            
#             # For MCQ, we might need to add answer choices from the answer array
#             if answers and isinstance(answers, list):
#                 additional_options = ''
#                 for i, answer in enumerate(answers):
#                     if isinstance(answer, dict):
#                         option_text = clean_html_to_text(answer.get('text', f'Option {i+1}'))
#                     else:
#                         option_text = clean_html_to_text(str(answer))
#                     additional_options += f'<div class="option">({chr(65+i)}) {option_text}</div>\n'
                
#                 # Append additional options if not already present in result_html
#                 if additional_options and not re.search(r'\([A-E]\)', result_html):
#                     result_html += additional_options
            
#             return result_html + '\n'
#         else:  # Simple processing - ensure H3 wrapper
#             clean_text, preserved_images = result_data
#             extraction_data['images_found'] += len(preserved_images)
            
#             if clean_text.strip():
#                 main_question = extract_main_question(clean_text)
#             else:
#                 main_question = "Visual MCQ Question"
#     else:
#         # No question HTML - create from answers or default
#         main_question = 'MCQ Question'
#         preserved_images = []
#         clean_text = ''
    
#     # ALWAYS start with H3 wrapper
#     result = f'<h3>{main_question}</h3>\n'
    
#     # Add preserved images after H3
#     if 'preserved_images' in locals() and preserved_images:
#         for img in preserved_images:
#             result += f'{img}\n'
#         result += '\n'
    
#     # Format options from MCQ answers array
#     options_html = ''
#     if answers and isinstance(answers, list):
#         for i, answer in enumerate(answers):
#             if isinstance(answer, dict):
#                 option_text = clean_html_to_text(answer.get('text', f'Option {i+1}'))
#             else:
#                 option_text = clean_html_to_text(str(answer))
#             options_html += f'<div class="option">({chr(65+i)}) {option_text}</div>\n'
    
#     # If no explicit options, try to extract from question text
#     if not options_html and question_html:
#         options_html = format_options_advanced(clean_text if 'clean_text' in locals() else '')
    
#     result += options_html + '\n'
#     extraction_data['steps'].append(f'Universal MCQ: H3 wrapped "{main_question[:50]}..."')
#     return result


# def enhanced_process_passage_questions(passage_data, extraction_data):
#     """MAIN PASSAGE PROCESSOR - Universal H3 passage processor"""
#     output = ''
    
#     # Process passage with H3 wrapper
#     if passage_data.get('passage'):
#         passage_html = passage_data['passage']
#         result_data = enhanced_extract_and_preserve_images_fixed(passage_html)
        
#         if len(result_data) == 3:  # Complex processing - already H3 wrapped
#             clean_text, all_images, result_html = result_data
#             extraction_data['images_found'] += len(all_images)
#             extraction_data['steps'].append(f'Enhanced passage: H3 wrapped with {len(all_images)} images')
            
#             # Modify the H3 to indicate it's a passage
#             result_html = result_html.replace('<h3>', '<h3>Passage: ', 1)
#             output += result_html + '\n'
#         else:  # Simple processing - ensure H3 wrapper
#             clean_text, preserved_images = result_data
            
#             if clean_text.strip():
#                 passage_text = clean_text
#                 h3_content = f"Passage: {extract_main_question(clean_text)}"
#             else:
#                 passage_text = ""
#                 h3_content = "Visual Passage"
            
#             output += f'<h3>{h3_content}</h3>\n'
#             if preserved_images:
#                 for img in preserved_images:
#                     output += f'{img}\n'
#             if passage_text:
#                 output += f'<div class="passage-section">{passage_text}</div>\n'
#             output += '\n'
            
#             extraction_data['images_found'] += len(preserved_images)
        
#         extraction_data['questions_found'] += 1
    
#     # Process individual questions - each gets H3 wrapper
#     questions = passage_data.get('questions', [])
#     if questions:
#         extraction_data['steps'].append(f'Processing {len(questions)} passage questions with H3 wrapping')
#         for i, q in enumerate(questions):
#             if 'scq' in q and q['scq'].get('ques'):
#                 ques_html = q['scq']['ques']
#                 result_data = enhanced_extract_and_preserve_images_fixed(ques_html)
                
#                 if len(result_data) == 3:  # Complex processing - already H3 wrapped
#                     clean_text, all_images, result_html = result_data
#                     extraction_data['images_found'] += len(all_images)
                    
#                     # Modify H3 for question numbering
#                     result_html = result_html.replace('<h3>', f'<h3>Question {i+1}: ', 1)
#                     output += result_html + '\n'
#                 else:  # Simple processing - ensure H3 wrapper
#                     clean_text, preserved_images = result_data
                    
#                     if clean_text.strip():
#                         question_text = extract_main_question(clean_text)
#                     else:
#                         question_text = f"Visual Question {i+1}"
                        
#                     options_html = format_options_advanced(clean_text)
                    
#                     output += f'<h3>Question {i+1}: {question_text}</h3>\n'
#                     if preserved_images:
#                         for img in preserved_images:
#                             output += f'{img}\n'
#                         output += '\n'
#                     output += options_html + '\n\n'
                    
#                     extraction_data['images_found'] += len(preserved_images)
                
#                 extraction_data['questions_found'] += 1
    
#     return output


# def process_match_questions(match_data, extraction_data):
#     """MAIN MATCH PROCESSOR - Process Matching Questions with H3 wrapper"""
#     rows = match_data.get('rows', [])
#     if not rows:
#         # Even empty match gets H3
#         return '<h3>Match the Following</h3>\n'
    
#     # ALWAYS start with H3
#     output = '<h3>Match the Following</h3>\n'
    
#     # Create enhanced table format for matching
#     output += '<table border="1" style="border-collapse: collapse; width: 100%; margin: 10px 0;">\n'
#     output += '<tr style="background-color: #f0f0f0;"><th style="padding: 8px; text-align: left;">Column A</th><th style="padding: 8px; text-align: left;">Column B</th></tr>\n'
    
#     for i, row in enumerate(rows):
#         col_a = clean_html_to_text(row.get('columnA', f'Item {i+1}'))
#         col_b = clean_html_to_text(row.get('columnB', f'Match {i+1}'))
        
#         # Handle potential images in table cells
#         col_a_with_images = row.get('columnA', f'Item {i+1}')
#         col_b_with_images = row.get('columnB', f'Match {i+1}')
        
#         # If there are images, preserve them
#         if '<img' in str(col_a_with_images):
#             col_a_display = col_a_with_images
#         else:
#             col_a_display = col_a
            
#         if '<img' in str(col_b_with_images):
#             col_b_display = col_b_with_images
#         else:
#             col_b_display = col_b
        
#         output += f'<tr><td style="padding: 8px; border: 1px solid #ccc; vertical-align: top;">{col_a_display}</td><td style="padding: 8px; border: 1px solid #ccc; vertical-align: top;">{col_b_display}</td></tr>\n'
    
#     output += '</table>\n\n'
    
#     # Count images in the table content
#     image_count = len(re.findall(r'<img[^>]*>', str(rows), re.IGNORECASE))
#     extraction_data['images_found'] += image_count
#     extraction_data['steps'].append(f'Match table with H3 wrapper: {len(rows)} rows, {image_count} images')
    
#     return output


# def enhanced_process_html_content(input_content, extraction_data):
#     """MAIN HTML PROCESSOR - Universal H3 HTML/text processor that handles all input types"""
#     result_data = enhanced_extract_and_preserve_images_fixed(input_content)

#     if len(result_data) == 3:  # Complex processing - already H3 wrapped
#         clean_text, all_images, result_html = result_data
#         extraction_data['images_found'] += len(all_images)
#         extraction_data['steps'].append(f'Enhanced HTML: H3 wrapped with {len(all_images)} images')
#         return result_html + '\n'
#     else:  # Simple processing - ensure H3 wrapper
#         clean_text, preserved_images = result_data
#         extraction_data['images_found'] += len(preserved_images)
        
#         # Determine H3 content based on what we have
#         if clean_text.strip():
#             question_text = extract_main_question(clean_text)
#         else:
#             # Pure visual content
#             if preserved_images:
#                 question_text = "Visual Question"
#             else:
#                 question_text = "Question"  # Ultimate fallback
        
#         extraction_data['steps'].append('Universal HTML processing with H3 wrapper')
#         extraction_data['steps'].append(f'H3 content: "{question_text[:50]}..."')
        
#         if preserved_images:
#             extraction_data['steps'].append(f'Preserved {len(preserved_images)} images after H3')
        
#         # Build result - ALWAYS starts with H3
#         result = f'<h3>{question_text}</h3>\n'
        
#         # Add preserved images after H3
#         if preserved_images:
#             for img in preserved_images:
#                 result += f'{img}\n'
#             result += '\n'
        
#         # Add options if found in text
#         options_html = format_options_advanced(clean_text)
#         if options_html:
#             result += options_html + '\n'
        
#         return result


# # Utility functions for edge cases and content type detection
# def process_pure_image_content(images_list, extraction_data):
#     """Handle content that's only images with H3 wrapper"""
#     if not images_list:
#         return '<h3>Question</h3>\n'
    
#     # Determine appropriate H3 based on image count
#     if len(images_list) == 1:
#         h3_content = "Visual Question"
#     else:
#         h3_content = f"Visual Question ({len(images_list)} images)"
    
#     result = f'<h3>{h3_content}</h3>\n'
    
#     # Add all images
#     for img in images_list:
#         result += f'{img}\n'
#     result += '\n'
    
#     extraction_data['images_found'] += len(images_list)
#     extraction_data['steps'].append(f'Pure image content with H3: {len(images_list)} images')
    
#     return result


# def handle_empty_content(extraction_data):
#     """Handle completely empty input"""
#     extraction_data['steps'].append('Empty content - using default H3')
#     return '<h3>Question</h3>\n'


# def handle_malformed_json(content, extraction_data):
#     """Handle malformed JSON by treating as HTML/text"""
#     extraction_data['steps'].append('Malformed JSON - processing as HTML with H3 wrapper')
#     return enhanced_process_html_content(content, extraction_data)


# def detect_content_type_universal(content):
#     """Universal content type detection for H3 processing strategy"""
#     if not content or not content.strip():
#         return 'empty'
    
#     # Check for images
#     has_images = bool(re.search(r'<img[^>]*>', content, re.IGNORECASE))
    
#     # Check for meaningful text (excluding HTML tags)
#     clean_text = clean_html_to_text(content)
#     has_text = bool(clean_text.strip())
    
#     if has_images and has_text:
#         return 'mixed'
#     elif has_images and not has_text:
#         return 'pure_image'
#     elif has_text and not has_images:
#         return 'pure_text'
#     else:
#         return 'empty'


# def ensure_h3_wrapper(content, fallback_title="Question"):
#     """Utility function to ensure ANY content has H3 wrapper"""
#     if not content:
#         return f'<h3>{fallback_title}</h3>\n'
    
#     # Check if content already has H3
#     if content.strip().startswith('<h3>'):
#         return content
    
#     # Extract any existing title or use fallback
#     clean_text = clean_html_to_text(content)
#     if clean_text.strip():
#         title = extract_main_question(clean_text)
#     else:
#         title = fallback_title
    
#     # Wrap with H3
#     return f'<h3>{title}</h3>\n{content}'


import re
import json
from .html_processing import (
    enhanced_extract_and_preserve_images_fixed,
    clean_html_to_text,
    extract_main_question,
    format_options_advanced,
    extract_options_with_labels_from_html,
    format_options_preserve_vertical_layout
)


def enhanced_process_scq_question_fixed(scq, extraction_data):
    """ENHANCED SCQ PROCESSOR - Fixed version that preserves exact image positions and handles paragraph options"""
    if not scq.get('question'):
        extraction_data['steps'].append('Empty SCQ question - using default H3')
        return '<h3>Question</h3>\n'
    
    question_html = scq['question']
    print(f"DEBUG: Enhanced SCQ processing: '{question_html[:200]}...'")
    
    # Use the enhanced extraction function
    result_data = enhanced_extract_and_preserve_images_fixed(question_html)
    
    if len(result_data) == 3:  # Complex processing returned structured HTML
        clean_text, all_images, result_html = result_data
        extraction_data['images_found'] += len(all_images)
        extraction_data['steps'].append(f'Enhanced SCQ: preserved exact positions with {len(all_images)} images')
        print(f"DEBUG: Enhanced result: '{result_html[:300]}...'")
        return result_html + '\n'
    else:  # Fallback
        clean_text, preserved_images = result_data
        extraction_data['images_found'] += len(preserved_images)
        
        question_text = extract_main_question(clean_text) if clean_text.strip() else "Visual Question"
        
        result = f'<h3>{question_text}</h3>\n'
        
        if preserved_images:
            for img in preserved_images:
                result += f'{img}\n'
            result += '\n'
        
        extraction_data['steps'].append(f'Fallback SCQ: {question_text[:50]}... with {len(preserved_images)} images')
        return result + '\n'


def enhanced_process_mcq_question(mcq, extraction_data):
    """ENHANCED MCQ PROCESSOR - Universal H3 MCQ processor that handles all cases including paragraph options"""
    question_html = mcq.get('question', '')
    answers = mcq.get('answer', [])
    
    # Process question HTML
    if question_html:
        # Use enhanced extraction - ALWAYS returns H3 wrapped
        result_data = enhanced_extract_and_preserve_images_fixed(question_html)
        
        if len(result_data) == 3:  # Complex processing
            clean_text, all_images, result_html = result_data
            extraction_data['images_found'] += len(all_images)
            extraction_data['steps'].append(f'Enhanced MCQ: H3 wrapped with {len(all_images)} images')
            
            # For MCQ, we might need to add answer choices from the answer array
            if answers and isinstance(answers, list):
                additional_options = ''
                for i, answer in enumerate(answers):
                    if isinstance(answer, dict):
                        option_text = clean_html_to_text(answer.get('text', f'Option {i+1}'))
                    else:
                        option_text = clean_html_to_text(str(answer))
                    additional_options += f'<div class="option">({chr(65+i)}) {option_text}</div>\n'
                
                # Append additional options if not already present in result_html
                if additional_options and not re.search(r'\([A-E]\)', result_html):
                    result_html += additional_options
            
            return result_html + '\n'
        else:  # Simple processing - ensure H3 wrapper
            clean_text, preserved_images = result_data
            extraction_data['images_found'] += len(preserved_images)
            
            if clean_text.strip():
                main_question = extract_main_question(clean_text)
            else:
                main_question = "Visual MCQ Question"
    else:
        # No question HTML - create from answers or default
        main_question = 'MCQ Question'
        preserved_images = []
        clean_text = ''
    
    # ALWAYS start with H3 wrapper
    result = f'<h3>{main_question}</h3>\n'
    
    # Add preserved images after H3
    if 'preserved_images' in locals() and preserved_images:
        for img in preserved_images:
            result += f'{img}\n'
        result += '\n'
    
    # Format options from MCQ answers array
    options_html = ''
    if answers and isinstance(answers, list):
        for i, answer in enumerate(answers):
            if isinstance(answer, dict):
                option_text = clean_html_to_text(answer.get('text', f'Option {i+1}'))
            else:
                option_text = clean_html_to_text(str(answer))
            options_html += f'<div class="option">({chr(65+i)}) {option_text}</div>\n'
    
    # If no explicit options, try to extract from question text
    if not options_html and question_html:
        options_html = format_options_advanced(clean_text if 'clean_text' in locals() else '')
    
    result += options_html + '\n'
    extraction_data['steps'].append(f'Enhanced MCQ: H3 wrapped "{main_question[:50]}..."')
    return result


def enhanced_process_passage_questions(passage_data, extraction_data):
    """ENHANCED PASSAGE PROCESSOR - Universal H3 passage processor with paragraph option support"""
    output = ''
    
    # Process passage with H3 wrapper
    if passage_data.get('passage'):
        passage_html = passage_data['passage']
        result_data = enhanced_extract_and_preserve_images_fixed(passage_html)
        
        if len(result_data) == 3:  # Complex processing - already H3 wrapped
            clean_text, all_images, result_html = result_data
            extraction_data['images_found'] += len(all_images)
            extraction_data['steps'].append(f'Enhanced passage: H3 wrapped with {len(all_images)} images')
            
            # Modify the H3 to indicate it's a passage
            result_html = result_html.replace('<h3>', '<h3>Passage: ', 1)
            output += result_html + '\n'
        else:  # Simple processing - ensure H3 wrapper
            clean_text, preserved_images = result_data
            
            if clean_text.strip():
                passage_text = clean_text
                h3_content = f"Passage: {extract_main_question(clean_text)}"
            else:
                passage_text = ""
                h3_content = "Visual Passage"
            
            output += f'<h3>{h3_content}</h3>\n'
            if preserved_images:
                for img in preserved_images:
                    output += f'{img}\n'
            if passage_text:
                output += f'<div class="passage-section">{passage_text}</div>\n'
            output += '\n'
            
            extraction_data['images_found'] += len(preserved_images)
        
        extraction_data['questions_found'] += 1
    
    # Process individual questions - each gets H3 wrapper
    questions = passage_data.get('questions', [])
    if questions:
        extraction_data['steps'].append(f'Processing {len(questions)} passage questions with H3 wrapping')
        for i, q in enumerate(questions):
            if 'scq' in q and q['scq'].get('ques'):
                ques_html = q['scq']['ques']
                result_data = enhanced_extract_and_preserve_images_fixed(ques_html)
                
                if len(result_data) == 3:  # Complex processing - already H3 wrapped
                    clean_text, all_images, result_html = result_data
                    extraction_data['images_found'] += len(all_images)
                    
                    # Modify H3 for question numbering
                    result_html = result_html.replace('<h3>', f'<h3>Question {i+1}: ', 1)
                    output += result_html + '\n'
                else:  # Simple processing - ensure H3 wrapper
                    clean_text, preserved_images = result_data
                    
                    if clean_text.strip():
                        question_text = extract_main_question(clean_text)
                    else:
                        question_text = f"Visual Question {i+1}"
                        
                    options_html = format_options_advanced(clean_text)
                    
                    output += f'<h3>Question {i+1}: {question_text}</h3>\n'
                    if preserved_images:
                        for img in preserved_images:
                            output += f'{img}\n'
                        output += '\n'
                    output += options_html + '\n\n'
                    
                    extraction_data['images_found'] += len(preserved_images)
                
                extraction_data['questions_found'] += 1
    
    return output


def process_match_questions(match_data, extraction_data):
    """ENHANCED MATCH PROCESSOR - Process Matching Questions with H3 wrapper and better formatting"""
    rows = match_data.get('rows', [])
    if not rows:
        # Even empty match gets H3
        return '<h3>Match the Following</h3>\n'
    
    # ALWAYS start with H3
    output = '<h3>Match the Following</h3>\n'
    
    # Create enhanced table format for matching
    output += '<table border="1" style="border-collapse: collapse; width: 100%; margin: 10px 0;">\n'
    output += '<tr style="background-color: #f0f0f0;"><th style="padding: 8px; text-align: left;">Column A</th><th style="padding: 8px; text-align: left;">Column B</th></tr>\n'
    
    for i, row in enumerate(rows):
        col_a = clean_html_to_text(row.get('columnA', f'Item {i+1}'))
        col_b = clean_html_to_text(row.get('columnB', f'Match {i+1}'))
        
        # Handle potential images in table cells
        col_a_with_images = row.get('columnA', f'Item {i+1}')
        col_b_with_images = row.get('columnB', f'Match {i+1}')
        
        # If there are images, preserve them
        if '<img' in str(col_a_with_images):
            col_a_display = col_a_with_images
        else:
            col_a_display = col_a
            
        if '<img' in str(col_b_with_images):
            col_b_display = col_b_with_images
        else:
            col_b_display = col_b
        
        output += f'<tr><td style="padding: 8px; border: 1px solid #ccc; vertical-align: top;">{col_a_display}</td><td style="padding: 8px; border: 1px solid #ccc; vertical-align: top;">{col_b_display}</td></tr>\n'
    
    output += '</table>\n\n'
    
    # Count images in the table content
    image_count = len(re.findall(r'<img[^>]*>', str(rows), re.IGNORECASE))
    extraction_data['images_found'] += image_count
    extraction_data['steps'].append(f'Enhanced match table with H3 wrapper: {len(rows)} rows, {image_count} images')
    
    return output


def enhanced_process_html_content(input_content, extraction_data):
    """ENHANCED HTML PROCESSOR - Universal H3 HTML/text processor that handles all input types including paragraph options"""
    result_data = enhanced_extract_and_preserve_images_fixed(input_content)

    if len(result_data) == 3:  # Complex processing - already H3 wrapped
        clean_text, all_images, result_html = result_data
        extraction_data['images_found'] += len(all_images)
        extraction_data['steps'].append(f'Enhanced HTML: H3 wrapped with {len(all_images)} images')
        return result_html + '\n'
    else:  # Simple processing - ensure H3 wrapper
        clean_text, preserved_images = result_data
        extraction_data['images_found'] += len(preserved_images)
        
        # Determine H3 content based on what we have
        if clean_text.strip():
            question_text = extract_main_question(clean_text)
        else:
            # Pure visual content
            if preserved_images:
                question_text = "Visual Question"
            else:
                question_text = "Question"  # Ultimate fallback
        
        extraction_data['steps'].append('Enhanced HTML processing with H3 wrapper')
        extraction_data['steps'].append(f'H3 content: "{question_text[:50]}..."')
        
        if preserved_images:
            extraction_data['steps'].append(f'Preserved {len(preserved_images)} images after H3')
        
        # Build result - ALWAYS starts with H3
        result = f'<h3>{question_text}</h3>\n'
        
        # Add preserved images after H3
        if preserved_images:
            for img in preserved_images:
                result += f'{img}\n'
            result += '\n'
        
        # Add options if found in text
        options_html = format_options_advanced(clean_text)
        if options_html:
            result += options_html + '\n'
        
        return result


# Utility functions for edge cases and content type detection
def process_pure_image_content(images_list, extraction_data):
    """Handle content that's only images with H3 wrapper"""
    if not images_list:
        return '<h3>Question</h3>\n'
    
    # Determine appropriate H3 based on image count
    if len(images_list) == 1:
        h3_content = "Visual Question"
    else:
        h3_content = f"Visual Question ({len(images_list)} images)"
    
    result = f'<h3>{h3_content}</h3>\n'
    
    # Add all images
    for img in images_list:
        result += f'{img}\n'
    result += '\n'
    
    extraction_data['images_found'] += len(images_list)
    extraction_data['steps'].append(f'Pure image content with H3: {len(images_list)} images')
    
    return result


def handle_empty_content(extraction_data):
    """Handle completely empty input"""
    extraction_data['steps'].append('Empty content - using default H3')
    return '<h3>Question</h3>\n'


def handle_malformed_json(content, extraction_data):
    """Handle malformed JSON by treating as HTML/text"""
    extraction_data['steps'].append('Malformed JSON - processing as HTML with H3 wrapper')
    return enhanced_process_html_content(content, extraction_data)


def detect_content_type_universal(content):
    """Universal content type detection for H3 processing strategy"""
    if not content or not content.strip():
        return 'empty'
    
    # Check for images
    has_images = bool(re.search(r'<img[^>]*>', content, re.IGNORECASE))
    
    # Check for meaningful text (excluding HTML tags)
    clean_text = clean_html_to_text(content)
    has_text = bool(clean_text.strip())
    
    if has_images and has_text:
        return 'mixed'
    elif has_images and not has_text:
        return 'pure_image'
    elif has_text and not has_images:
        return 'pure_text'
    else:
        return 'empty'


def ensure_h3_wrapper(content, fallback_title="Question"):
    """Utility function to ensure ANY content has H3 wrapper"""
    if not content:
        return f'<h3>{fallback_title}</h3>\n'
    
    # Check if content already has H3
    if content.strip().startswith('<h3>'):
        return content
    
    # Extract any existing title or use fallback
    clean_text = clean_html_to_text(content)
    if clean_text.strip():
        title = extract_main_question(clean_text)
    else:
        title = fallback_title
    
    # Wrap with H3
    return f'<h3>{title}</h3>\n{content}'