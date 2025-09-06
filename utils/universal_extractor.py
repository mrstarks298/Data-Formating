# import json
# import copy
# import re
# from .question_processors import  (
#     enhanced_process_scq_question_fixed,
#     enhanced_process_mcq_question,
#     enhanced_process_passage_questions,
#     process_match_questions,
#     enhanced_process_html_content,
#     process_pure_image_content,
#     handle_empty_content,
#     handle_malformed_json,
#     detect_content_type_universal,
#     ensure_h3_wrapper
# )
# from .html_processing import (
#     enhanced_extract_and_preserve_images_fixed,
#     extract_main_question,
#     format_options_advanced,
#     extract_options_with_labels_from_html,
#     clean_html_to_text
# )


# def enhanced_universal_question_extractor(input_content, extraction_data):
#     """
#     MAIN UNIVERSAL H3 EXTRACTOR: Handles ALL input types and ALWAYS returns H3-wrapped content
#     Covers all cases: pure text, pure images, mixed content, empty content, malformed input
#     """
#     extraction_data['steps'].append('Starting universal H3 extraction...')
    
#     # Handle completely empty input
#     if not input_content or not input_content.strip():
#         extraction_data['steps'].append('Empty input detected')
#         return handle_empty_content(extraction_data)
    
#     output = ''
    
#     try:
#         # Try JSON parsing first
#         if input_content.strip().startswith('{'):
#             extraction_data['steps'].append('Detected JSON format')
#             data = json.loads(input_content)
            
#             print(f"DEBUG: Universal JSON parsing, keys: {list(data.keys())}")
            
#             # Handle SCQ with universal H3 processing
#             if 'scq' in data and data['scq'].get('question'):
#                 extraction_data['steps'].append('Processing SCQ with universal H3 wrapper')
#                 question_result = enhanced_process_scq_question_fixed(data['scq'], extraction_data)
#                 output += question_result
#                 extraction_data['questions_found'] += 1
            
#             # Handle MCQ with universal H3 processing
#             elif 'mcq' in data and (data['mcq'].get('question') or (data['mcq'].get('answer') and len(data['mcq']['answer']) > 0)):
#                 extraction_data['steps'].append('Processing MCQ with universal H3 wrapper')
#                 mcq_result = enhanced_process_mcq_question(data['mcq'], extraction_data)
#                 output += mcq_result
#                 extraction_data['questions_found'] += 1
            
#             # Handle Passage Questions with universal H3 processing
#             elif 'passageQuestion' in data:
#                 extraction_data['steps'].append('Processing Passage Questions with universal H3 wrapper')
#                 passage_result = enhanced_process_passage_questions(data['passageQuestion'], extraction_data)
#                 output += passage_result
            
#             # Handle Match Questions with H3 wrapper
#             elif 'matchQuestion' in data and data['matchQuestion'].get('rows'):
#                 extraction_data['steps'].append('Processing Match Questions with H3 wrapper')
#                 match_result = process_match_questions(data['matchQuestion'], extraction_data)
#                 output += match_result
#                 extraction_data['questions_found'] += 1
            
#             # Handle JSON with no recognizable question structure
#             else:
#                 extraction_data['steps'].append('JSON with no standard question structure - using universal processor')
#                 # Convert JSON back to string and process as HTML/text
#                 json_str = json.dumps(data, ensure_ascii=False)
#                 html_result = enhanced_process_html_content(json_str, extraction_data)
#                 output += html_result
#                 extraction_data['questions_found'] += 1
                
#         else:
#             # Handle non-JSON content with universal H3 processing
#             content_type = detect_content_type_universal(input_content)
#             extraction_data['steps'].append(f'Processing {content_type} content with universal H3 wrapper')
            
#             if content_type == 'empty':
#                 output += handle_empty_content(extraction_data)
#             elif content_type == 'pure_image':
#                 # Extract all images and process
#                 images = re.findall(r'<img[^>]*>', input_content, re.IGNORECASE)
#                 output += process_pure_image_content(images, extraction_data)
#             elif content_type == 'pure_text':
#                 # Pure text gets H3 wrapper
#                 clean_text = clean_html_to_text(input_content)
#                 question_text = extract_main_question(clean_text) if clean_text.strip() else "Question"
#                 output += f'<h3>{question_text}</h3>\n'
#             else:  # mixed content
#                 output += enhanced_process_html_content(input_content, extraction_data)
            
#             extraction_data['questions_found'] += 1
            
#     except json.JSONDecodeError as e:
#         extraction_data['steps'].append(f'JSON parsing failed: {str(e)}, using universal HTML processing')
#         output += handle_malformed_json(input_content, extraction_data)
#         extraction_data['questions_found'] += 1
#     except Exception as e:
#         extraction_data['steps'].append(f'Error during universal extraction: {str(e)}')
#         # Emergency fallback - ensure H3 wrapper even for errors
#         output = f'<h3>Error Processing Question</h3><p>Details: {str(e)}</p>'
    
#     # Final safety check - ensure output ALWAYS has H3 wrapper
#     if output and not output.strip().startswith('<h3>'):
#         output = ensure_h3_wrapper(output, "Question")
#     elif not output:
#         output = '<h3>Unable to extract question from input</h3>'
    
#     print(f"DEBUG: Universal final output with H3: '{output[:300]}...'")
#     return output


# def enhanced_create_modified_original(input_content, extraction_data):
#     """
#     MAIN MODIFIER: Universal H3 wrapper for modified original - ensures ALL outputs have H3 formatting
#     """
#     try:
#         # Try JSON parsing first
#         if input_content.strip().startswith('{'):
#             data = json.loads(input_content)
#             modified_data = copy.deepcopy(data)
            
#             # Handle SCQ questions with universal H3 processing
#             if 'scq' in data and data['scq'].get('question'):
#                 original_question = data['scq']['question']
#                 result_data = enhanced_extract_and_preserve_images_fixed(original_question)
                
#                 if len(result_data) == 3:  # Complex processing - already has H3
#                     clean_text, all_images, enhanced_html = result_data
#                     modified_data['scq']['question'] = enhanced_html
#                     extraction_data['steps'].append('Enhanced SCQ modification: preserved H3 structure')
#                 else:  # Simple processing - ensure H3 wrapper
#                     clean_text, preserved_images = result_data
                    
#                     if clean_text.strip():
#                         main_question = extract_main_question(clean_text)
#                     else:
#                         main_question = "Visual Question"
                    
#                     # Create H3 formatted version
#                     h3_question = f'<h3>{main_question}</h3>\n'
#                     if preserved_images:
#                         for img in preserved_images:
#                             h3_question += f'{img}\n'
#                         h3_question += '\n'
                    
#                     options_part = format_options_advanced(clean_text)
#                     if options_part:
#                         h3_question += options_part
                    
#                     modified_data['scq']['question'] = h3_question
#                     extraction_data['steps'].append('Standard SCQ modification: applied H3 formatting')
            
#             # Handle MCQ questions with universal H3 processing
#             if 'mcq' in data and data['mcq'].get('question'):
#                 original_question = data['mcq']['question']
#                 result_data = enhanced_extract_and_preserve_images_fixed(original_question)
                
#                 if len(result_data) == 3:  # Complex processing - already has H3
#                     clean_text, all_images, enhanced_html = result_data
#                     modified_data['mcq']['question'] = enhanced_html
#                     extraction_data['steps'].append('Enhanced MCQ modification: preserved H3 structure')
#                 else:  # Simple processing - ensure H3 wrapper
#                     clean_text, preserved_images = result_data
                    
#                     if clean_text.strip():
#                         main_question = extract_main_question(clean_text)
#                     else:
#                         main_question = "Visual Question"
                    
#                     h3_question = f'<h3>{main_question}</h3>\n'
#                     if preserved_images:
#                         for img in preserved_images:
#                             h3_question += f'{img}\n'
#                         h3_question += '\n'
                    
#                     options_part = format_options_advanced(clean_text)
#                     if options_part:
#                         h3_question += options_part
                    
#                     modified_data['mcq']['question'] = h3_question
#                     extraction_data['steps'].append('Standard MCQ modification: applied H3 formatting')
            
#             # Handle Passage Questions with universal H3 processing
#             if 'passageQuestion' in data and data['passageQuestion'].get('questions'):
#                 questions = data['passageQuestion']['questions']
#                 modified_questions = []
                
#                 for q in questions:
#                     if 'scq' in q and q['scq'].get('ques'):
#                         modified_q = copy.deepcopy(q)
#                         original_ques = q['scq']['ques']
#                         result_data = enhanced_extract_and_preserve_images_fixed(original_ques)
                        
#                         if len(result_data) == 3:  # Complex processing - already has H3
#                             clean_text, all_images, enhanced_html = result_data
#                             modified_q['scq']['ques'] = enhanced_html
#                         else:  # Simple processing - ensure H3 wrapper
#                             clean_text, preserved_images = result_data
                            
#                             if clean_text.strip():
#                                 main_question = extract_main_question(clean_text)
#                             else:
#                                 main_question = "Visual Question"
                            
#                             h3_question = f'<h3>{main_question}</h3>\n'
#                             if preserved_images:
#                                 for img in preserved_images:
#                                     h3_question += f'{img}\n'
#                                 h3_question += '\n'
                            
#                             options_part = format_options_advanced(clean_text)
#                             if options_part:
#                                 h3_question += options_part
                            
#                             modified_q['scq']['ques'] = h3_question
                        
#                         modified_questions.append(modified_q)
#                     else:
#                         modified_questions.append(copy.deepcopy(q))
                
#                 modified_data['passageQuestion']['questions'] = modified_questions
#                 extraction_data['steps'].append('Universal passage questions modification: all have H3 wrappers')
            
#             return json.dumps(modified_data, indent=4, ensure_ascii=False)
            
#         else:
#             # For HTML/Text input, use universal H3 processing
#             result_data = enhanced_extract_and_preserve_images_fixed(input_content)
            
#             if len(result_data) == 3:  # Complex processing - already has H3
#                 clean_text, all_images, enhanced_html = result_data
#                 extraction_data['steps'].append('Enhanced HTML modification: preserved H3 structure')
#                 return enhanced_html
#             else:  # Simple processing - ensure H3 wrapper
#                 clean_text, preserved_images = result_data
                
#                 if clean_text.strip():
#                     main_question = extract_main_question(clean_text)
#                 else:
#                     main_question = "Visual Question"
                
#                 h3_formatted = f'<h3>{main_question}</h3>\n'
#                 if preserved_images:
#                     for img in preserved_images:
#                         h3_formatted += f'{img}\n'
#                     h3_formatted += '\n'
                
#                 options_part = format_options_advanced(clean_text)
#                 if options_part:
#                     h3_formatted += options_part
                
#                 extraction_data['steps'].append('Universal HTML modification: applied H3 formatting')
#                 return h3_formatted
            
#     except json.JSONDecodeError:
#         # Fallback for invalid JSON - ensure H3 wrapper
#         result_data = enhanced_extract_and_preserve_images_fixed(input_content)
        
#         if len(result_data) == 3:  # Complex processing - already has H3
#             clean_text, all_images, enhanced_html = result_data
#             extraction_data['steps'].append('Universal fallback modification: preserved H3 structure')
#             return enhanced_html
#         else:  # Simple processing - ensure H3 wrapper
#             clean_text, preserved_images = result_data
            
#             if clean_text.strip():
#                 main_question = extract_main_question(clean_text)
#             else:
#                 main_question = "Visual Question"
            
#             h3_formatted = f'<h3>{main_question}</h3>\n'
#             if preserved_images:
#                 for img in preserved_images:
#                     h3_formatted += f'{img}\n'
#                 h3_formatted += '\n'
            
#             options_part = format_options_advanced(clean_text)
#             if options_part:
#                 h3_formatted += options_part
            
#             extraction_data['steps'].append('Universal fallback modification: applied H3 formatting')
#             return h3_formatted
#     except Exception as e:
#         extraction_data['steps'].append(f'Error in universal modification: {str(e)}')
#         # Emergency fallback with H3
#         return f'<h3>Error Processing Content</h3><p>Details: {str(e)}</p>'


# def enhanced_create_enhanced_modified_original(original_data):
#     """
#     DATABASE MODIFIER: Universal enhanced version with H3 wrappers for ALL database operations
#     """
#     modified_data = copy.deepcopy(original_data)
    
#     # Remove fields that shouldn't be updated
#     fields_to_remove = ['_id', '__v', 'createdAt', 'updatedAt']
#     for field in fields_to_remove:
#         if field in modified_data:
#             del modified_data[field]
    
#     # Process SCQ questions with universal H3 wrapper
#     if 'scq' in modified_data and modified_data['scq'] and 'question' in modified_data['scq']:
#         question_html = modified_data['scq']['question']
#         if question_html:
#             result_data = enhanced_extract_and_preserve_images_fixed(question_html)
            
#             if len(result_data) == 3:  # Complex processing - already has H3
#                 clean_text, all_images, enhanced_html = result_data
#                 modified_data['scq']['question'] = enhanced_html
#             else:  # Simple processing - ensure H3 wrapper
#                 clean_text, preserved_images = result_data
                
#                 if clean_text.strip():
#                     question_text = extract_main_question(clean_text)
#                 else:
#                     question_text = "Visual Question"
                
#                 # Extract options from original HTML to preserve images
#                 options_list = extract_options_with_labels_from_html(question_html)
#                 options_text = '\n'.join(f'<div class="option">{opt}</div>' for opt in options_list) if options_list else ''
                
#                 # Build H3 formatted version
#                 h3_formatted = f'<h3>{question_text}</h3>\n'
                
#                 # Add preserved images after H3
#                 if preserved_images:
#                     for img in preserved_images:
#                         h3_formatted += f'{img}\n'
#                     h3_formatted += '\n'
                
#                 # Add options if found
#                 if options_text:
#                     h3_formatted += options_text
                
#                 modified_data['scq']['question'] = h3_formatted
    
#     # Process MCQ questions with universal H3 wrapper
#     if 'mcq' in modified_data and modified_data['mcq'] and 'question' in modified_data['mcq']:
#         question_html = modified_data['mcq']['question']
#         if question_html:
#             result_data = enhanced_extract_and_preserve_images_fixed(question_html)
            
#             if len(result_data) == 3:  # Complex processing - already has H3
#                 clean_text, all_images, enhanced_html = result_data
#                 modified_data['mcq']['question'] = enhanced_html
#             else:  # Simple processing - ensure H3 wrapper
#                 clean_text, preserved_images = result_data
                
#                 if clean_text.strip():
#                     question_text = extract_main_question(clean_text)
#                 else:
#                     question_text = "Visual Question"
                    
#                 options_text = format_options_advanced(clean_text)
                
#                 h3_formatted = f'<h3>{question_text}</h3>\n'
#                 if preserved_images:
#                     for img in preserved_images:
#                         h3_formatted += f'{img}\n'
#                     h3_formatted += '\n'
#                 if options_text:
#                     h3_formatted += options_text
                    
#                 modified_data['mcq']['question'] = h3_formatted
    
#     # Process Passage Questions with universal H3 wrapper
#     if 'passageQuestion' in modified_data and modified_data['passageQuestion'].get('questions'):
#         for question in modified_data['passageQuestion']['questions']:
#             if 'scq' in question and question['scq'].get('ques'):
#                 ques_html = question['scq']['ques']
#                 result_data = enhanced_extract_and_preserve_images_fixed(ques_html)
                
#                 if len(result_data) == 3:  # Complex processing - already has H3
#                     clean_text, all_images, enhanced_html = result_data
#                     question['scq']['ques'] = enhanced_html
#                 else:  # Simple processing - ensure H3 wrapper
#                     clean_text, preserved_images = result_data
                    
#                     if clean_text.strip():
#                         question_text = extract_main_question(clean_text)
#                     else:
#                         question_text = "Visual Question"
                        
#                     options_text = format_options_advanced(clean_text)
                    
#                     h3_formatted = f'<h3>{question_text}</h3>\n'
#                     if preserved_images:
#                         for img in preserved_images:
#                             h3_formatted += f'{img}\n'
#                         h3_formatted += '\n'
#                     if options_text:
#                         h3_formatted += options_text
                        
#                     question['scq']['ques'] = h3_formatted
    
#     return modified_data


# def universal_input_analyzer(input_content):
#     """
#     ENHANCED ANALYZER: Provides detailed insights about input structure with chemistry detection
#     """
#     analysis = {
#         'primary_type': 'Unknown',
#         'sub_types': [],
#         'structure': 'Simple',
#         'question_count': 0,
#         'image_count': 0,
#         'images': [],
#         'strategy': 'Basic extraction',
#         'chemistry_indicators': 0,
#         'inline_formula_count': 0,
#         'complex_layout': False
#     }
    
#     try:
#         if input_content.strip().startswith('{'):
#             data = json.loads(input_content)
#             analysis['primary_type'] = 'JSON'
#             analysis['structure'] = 'Structured'
            
#             # SCQ Analysis with chemistry detection
#             if 'scq' in data and data['scq'].get('question'):
#                 analysis['sub_types'].append('SCQ')
#                 analysis['question_count'] = 1
#                 analysis['strategy'] = 'Enhanced JSON SCQ extraction'
                
#                 question_html = data['scq']['question']
#                 img_count = len(re.findall(r'<img[^>]*>', question_html, re.IGNORECASE))
#                 analysis['image_count'] = img_count
                
#                 # Check for chemistry-specific patterns
#                 chemistry_patterns = [
#                     r'compound[s]?', r'molecule[s]?', r'formula', r'structure[s]?',
#                     r'boiling point', r'melting point', r'alcohol', r'ether',
#                     r'among.*and', r'between.*and', r'molecular formula',
#                     r'C\d+H\d+O\d+', r'organic', r'reaction'
#                 ]
                
#                 for pattern in chemistry_patterns:
#                     if re.search(pattern, question_html, re.IGNORECASE):
#                         analysis['chemistry_indicators'] += 1
                
#                 # Detect small inline formula images
#                 small_img_pattern = r'<img[^>]*(?:width=["\'](?:[1-9]?\d|1[0-4]\d)["\']|height=["\'](?:[1-4]?\d)["\'])[^>]*>'
#                 small_images = re.findall(small_img_pattern, question_html, re.IGNORECASE)
#                 analysis['inline_formula_count'] = len(small_images)
                
#                 if img_count > 0:
#                     text_len = len(clean_html_to_text(question_html).strip())
#                     if text_len < 50:
#                         analysis['sub_types'].append('Image-Heavy')
#                     if analysis['chemistry_indicators'] > 0:
#                         analysis['sub_types'].append('Chemistry')
#                         analysis['strategy'] = 'Chemistry-optimized extraction'
            
#             # MCQ Analysis
#             if 'mcq' in data and (data['mcq'].get('question') or data['mcq'].get('answer')):
#                 analysis['sub_types'].append('MCQ')
#                 if 'SCQ' not in analysis['sub_types']:
#                     analysis['question_count'] = 1
#                 analysis['strategy'] = 'Enhanced JSON MCQ extraction'
            
#             # Passage Analysis
#             if 'passageQuestion' in data and data['passageQuestion'].get('questions'):
#                 analysis['sub_types'].append('Passage')
#                 analysis['question_count'] = len(data['passageQuestion']['questions'])
#                 if data['passageQuestion'].get('passage'):
#                     analysis['question_count'] += 1
#                 analysis['strategy'] = 'Enhanced JSON Passage extraction'
#                 analysis['structure'] = 'Complex'
#                 analysis['complex_layout'] = True
            
#             # Match Analysis
#             if 'matchQuestion' in data and data['matchQuestion'].get('rows'):
#                 analysis['sub_types'].append('Matching')
#                 if analysis['question_count'] == 0:
#                     analysis['question_count'] = 1
#                 analysis['strategy'] = 'Enhanced JSON Match extraction'
#                 analysis['structure'] = 'Tabular'
                
#         else:
#             if '<' in input_content and '>' in input_content:
#                 analysis['primary_type'] = 'HTML'
#                 analysis['strategy'] = 'Enhanced HTML parsing with context-aware image processing'
                
#                 img_count = len(re.findall(r'<img[^>]*>', input_content, re.IGNORECASE))
#                 analysis['image_count'] = img_count
                
#                 if '<table>' in input_content or '<tr>' in input_content:
#                     analysis['sub_types'].append('Table Format')
#                     analysis['structure'] = 'Tabular'
#                     analysis['complex_layout'] = True
                
#                 # Check for chemistry patterns in HTML
#                 chemistry_patterns = [
#                     r'compound[s]?', r'molecule[s]?', r'formula', r'structure[s]?',
#                     r'boiling point', r'melting point', r'alcohol', r'ether'
#                 ]
                
#                 for pattern in chemistry_patterns:
#                     if re.search(pattern, input_content, re.IGNORECASE):
#                         analysis['chemistry_indicators'] += 1
                
#                 if analysis['chemistry_indicators'] > 0:
#                     analysis['sub_types'].append('Chemistry')
#                     analysis['strategy'] = 'Chemistry-optimized HTML extraction'
                
#             else:
#                 analysis['primary_type'] = 'Plain Text'
#                 analysis['strategy'] = 'Enhanced text pattern matching'
            
#             if analysis['question_count'] == 0:
#                 analysis['question_count'] = 1
        
#         if not analysis['sub_types']:
#             analysis['sub_types'].append('Standard')
            
#     except json.JSONDecodeError:
#         analysis['primary_type'] = 'Malformed JSON'
#         analysis['strategy'] = 'Enhanced fallback text extraction'
#         analysis['question_count'] = 1
#     except Exception:
#         analysis['primary_type'] = 'Error'
#         analysis['strategy'] = 'Enhanced error recovery'
    
#     return analysis




import json
import copy
import re
from .question_processors import  (
    enhanced_process_scq_question_fixed,
    enhanced_process_mcq_question,
    enhanced_process_passage_questions,
    process_match_questions,
    enhanced_process_html_content,
    process_pure_image_content,
    handle_empty_content,
    handle_malformed_json,
    detect_content_type_universal,
    ensure_h3_wrapper
)
from .html_processing import (
    enhanced_extract_and_preserve_images_fixed,
    extract_main_question,
    format_options_advanced,
    extract_options_with_labels_from_html,
    clean_html_to_text
)


def enhanced_universal_question_extractor(input_content, extraction_data):
    """
    ENHANCED MAIN UNIVERSAL H3 EXTRACTOR: Handles ALL input types including paragraph-wrapped options
    Covers all cases: pure text, pure images, mixed content, empty content, malformed input
    """
    extraction_data['steps'].append('Starting enhanced universal H3 extraction...')
    
    # Handle completely empty input
    if not input_content or not input_content.strip():
        extraction_data['steps'].append('Empty input detected')
        return handle_empty_content(extraction_data)
    
    output = ''
    
    try:
        # Try JSON parsing first
        if input_content.strip().startswith('{'):
            extraction_data['steps'].append('Detected JSON format')
            data = json.loads(input_content)
            
            print(f"DEBUG: Enhanced JSON parsing, keys: {list(data.keys())}")
            
            # Handle SCQ with enhanced H3 processing
            if 'scq' in data and data['scq'].get('question'):
                extraction_data['steps'].append('Processing SCQ with enhanced H3 wrapper and paragraph option support')
                question_result = enhanced_process_scq_question_fixed(data['scq'], extraction_data)
                output += question_result
                extraction_data['questions_found'] += 1
            
            # Handle MCQ with enhanced H3 processing
            elif 'mcq' in data and (data['mcq'].get('question') or (data['mcq'].get('answer') and len(data['mcq']['answer']) > 0)):
                extraction_data['steps'].append('Processing MCQ with enhanced H3 wrapper and paragraph option support')
                mcq_result = enhanced_process_mcq_question(data['mcq'], extraction_data)
                output += mcq_result
                extraction_data['questions_found'] += 1
            
            # Handle Passage Questions with enhanced H3 processing
            elif 'passageQuestion' in data:
                extraction_data['steps'].append('Processing Passage Questions with enhanced H3 wrapper and paragraph option support')
                passage_result = enhanced_process_passage_questions(data['passageQuestion'], extraction_data)
                output += passage_result
            
            # Handle Match Questions with H3 wrapper
            elif 'matchQuestion' in data and data['matchQuestion'].get('rows'):
                extraction_data['steps'].append('Processing Match Questions with enhanced H3 wrapper')
                match_result = process_match_questions(data['matchQuestion'], extraction_data)
                output += match_result
                extraction_data['questions_found'] += 1
            
            # Handle JSON with no recognizable question structure
            else:
                extraction_data['steps'].append('JSON with no standard question structure - using enhanced universal processor')
                # Convert JSON back to string and process as HTML/text
                json_str = json.dumps(data, ensure_ascii=False)
                html_result = enhanced_process_html_content(json_str, extraction_data)
                output += html_result
                extraction_data['questions_found'] += 1
                
        else:
            # Handle non-JSON content with enhanced H3 processing
            content_type = detect_content_type_universal(input_content)
            extraction_data['steps'].append(f'Processing {content_type} content with enhanced H3 wrapper and paragraph option support')
            
            if content_type == 'empty':
                output += handle_empty_content(extraction_data)
            elif content_type == 'pure_image':
                # Extract all images and process
                images = re.findall(r'<img[^>]*>', input_content, re.IGNORECASE)
                output += process_pure_image_content(images, extraction_data)
            elif content_type == 'pure_text':
                # Pure text gets H3 wrapper
                clean_text = clean_html_to_text(input_content)
                question_text = extract_main_question(clean_text) if clean_text.strip() else "Question"
                output += f'<h3>{question_text}</h3>\n'
            else:  # mixed content
                output += enhanced_process_html_content(input_content, extraction_data)
            
            extraction_data['questions_found'] += 1
            
    except json.JSONDecodeError as e:
        extraction_data['steps'].append(f'JSON parsing failed: {str(e)}, using enhanced HTML processing with paragraph option support')
        output += handle_malformed_json(input_content, extraction_data)
        extraction_data['questions_found'] += 1
    except Exception as e:
        extraction_data['steps'].append(f'Error during enhanced extraction: {str(e)}')
        # Emergency fallback - ensure H3 wrapper even for errors
        output = f'<h3>Error Processing Question</h3><p>Details: {str(e)}</p>'
    
    # Final safety check - ensure output ALWAYS has H3 wrapper
    if output and not output.strip().startswith('<h3>'):
        output = ensure_h3_wrapper(output, "Question")
    elif not output:
        output = '<h3>Unable to extract question from input</h3>'
    
    print(f"DEBUG: Enhanced final output with H3: '{output[:300]}...'")
    return output


def enhanced_create_modified_original(input_content, extraction_data):
    """
    ENHANCED MAIN MODIFIER: Universal H3 wrapper for modified original with paragraph option support
    """
    try:
        # Try JSON parsing first
        if input_content.strip().startswith('{'):
            data = json.loads(input_content)
            modified_data = copy.deepcopy(data)
            
            # Handle SCQ questions with enhanced H3 processing
            if 'scq' in data and data['scq'].get('question'):
                original_question = data['scq']['question']
                result_data = enhanced_extract_and_preserve_images_fixed(original_question)
                
                if len(result_data) == 3:  # Complex processing - already has H3
                    clean_text, all_images, enhanced_html = result_data
                    modified_data['scq']['question'] = enhanced_html
                    extraction_data['steps'].append('Enhanced SCQ modification: preserved H3 structure with paragraph option support')
                else:  # Simple processing - ensure H3 wrapper
                    clean_text, preserved_images = result_data
                    
                    if clean_text.strip():
                        main_question = extract_main_question(clean_text)
                    else:
                        main_question = "Visual Question"
                    
                    # Create H3 formatted version
                    h3_question = f'<h3>{main_question}</h3>\n'
                    if preserved_images:
                        for img in preserved_images:
                            h3_question += f'{img}\n'
                        h3_question += '\n'
                    
                    options_part = format_options_advanced(clean_text)
                    if options_part:
                        h3_question += options_part
                    
                    modified_data['scq']['question'] = h3_question
                    extraction_data['steps'].append('Standard SCQ modification: applied enhanced H3 formatting with paragraph option support')
            
            # Handle MCQ questions with enhanced H3 processing
            if 'mcq' in data and data['mcq'].get('question'):
                original_question = data['mcq']['question']
                result_data = enhanced_extract_and_preserve_images_fixed(original_question)
                
                if len(result_data) == 3:  # Complex processing - already has H3
                    clean_text, all_images, enhanced_html = result_data
                    modified_data['mcq']['question'] = enhanced_html
                    extraction_data['steps'].append('Enhanced MCQ modification: preserved H3 structure with paragraph option support')
                else:  # Simple processing - ensure H3 wrapper
                    clean_text, preserved_images = result_data
                    
                    if clean_text.strip():
                        main_question = extract_main_question(clean_text)
                    else:
                        main_question = "Visual Question"
                    
                    h3_question = f'<h3>{main_question}</h3>\n'
                    if preserved_images:
                        for img in preserved_images:
                            h3_question += f'{img}\n'
                        h3_question += '\n'
                    
                    options_part = format_options_advanced(clean_text)
                    if options_part:
                        h3_question += options_part
                    
                    modified_data['mcq']['question'] = h3_question
                    extraction_data['steps'].append('Standard MCQ modification: applied enhanced H3 formatting with paragraph option support')
            
            # Handle Passage Questions with enhanced H3 processing
            if 'passageQuestion' in data and data['passageQuestion'].get('questions'):
                questions = data['passageQuestion']['questions']
                modified_questions = []
                
                for q in questions:
                    if 'scq' in q and q['scq'].get('ques'):
                        modified_q = copy.deepcopy(q)
                        original_ques = q['scq']['ques']
                        result_data = enhanced_extract_and_preserve_images_fixed(original_ques)
                        
                        if len(result_data) == 3:  # Complex processing - already has H3
                            clean_text, all_images, enhanced_html = result_data
                            modified_q['scq']['ques'] = enhanced_html
                        else:  # Simple processing - ensure H3 wrapper
                            clean_text, preserved_images = result_data
                            
                            if clean_text.strip():
                                main_question = extract_main_question(clean_text)
                            else:
                                main_question = "Visual Question"
                            
                            h3_question = f'<h3>{main_question}</h3>\n'
                            if preserved_images:
                                for img in preserved_images:
                                    h3_question += f'{img}\n'
                                h3_question += '\n'
                            
                            options_part = format_options_advanced(clean_text)
                            if options_part:
                                h3_question += options_part
                            
                            modified_q['scq']['ques'] = h3_question
                        
                        modified_questions.append(modified_q)
                    else:
                        modified_questions.append(copy.deepcopy(q))
                
                modified_data['passageQuestion']['questions'] = modified_questions
                extraction_data['steps'].append('Enhanced passage questions modification: all have H3 wrappers with paragraph option support')
            
            return json.dumps(modified_data, indent=4, ensure_ascii=False)
            
        else:
            # For HTML/Text input, use enhanced H3 processing
            result_data = enhanced_extract_and_preserve_images_fixed(input_content)
            
            if len(result_data) == 3:  # Complex processing - already has H3
                clean_text, all_images, enhanced_html = result_data
                extraction_data['steps'].append('Enhanced HTML modification: preserved H3 structure with paragraph option support')
                return enhanced_html
            else:  # Simple processing - ensure H3 wrapper
                clean_text, preserved_images = result_data
                
                if clean_text.strip():
                    main_question = extract_main_question(clean_text)
                else:
                    main_question = "Visual Question"
                
                h3_formatted = f'<h3>{main_question}</h3>\n'
                if preserved_images:
                    for img in preserved_images:
                        h3_formatted += f'{img}\n'
                    h3_formatted += '\n'
                
                options_part = format_options_advanced(clean_text)
                if options_part:
                    h3_formatted += options_part
                
                extraction_data['steps'].append('Enhanced HTML modification: applied H3 formatting with paragraph option support')
                return h3_formatted
            
    except json.JSONDecodeError:
        # Fallback for invalid JSON - ensure H3 wrapper
        result_data = enhanced_extract_and_preserve_images_fixed(input_content)
        
        if len(result_data) == 3:  # Complex processing - already has H3
            clean_text, all_images, enhanced_html = result_data
            extraction_data['steps'].append('Enhanced fallback modification: preserved H3 structure with paragraph option support')
            return enhanced_html
        else:  # Simple processing - ensure H3 wrapper
            clean_text, preserved_images = result_data
            
            if clean_text.strip():
                main_question = extract_main_question(clean_text)
            else:
                main_question = "Visual Question"
            
            h3_formatted = f'<h3>{main_question}</h3>\n'
            if preserved_images:
                for img in preserved_images:
                    h3_formatted += f'{img}\n'
                h3_formatted += '\n'
            
            options_part = format_options_advanced(clean_text)
            if options_part:
                h3_formatted += options_part
            
            extraction_data['steps'].append('Enhanced fallback modification: applied H3 formatting with paragraph option support')
            return h3_formatted
    except Exception as e:
        extraction_data['steps'].append(f'Error in enhanced modification: {str(e)}')
        # Emergency fallback with H3
        return f'<h3>Error Processing Content</h3><p>Details: {str(e)}</p>'


def enhanced_create_enhanced_modified_original(original_data):
    """
    ENHANCED DATABASE MODIFIER: Universal enhanced version with H3 wrappers and paragraph option support
    """
    modified_data = copy.deepcopy(original_data)
    
    # Remove fields that shouldn't be updated
    fields_to_remove = ['_id', '__v', 'createdAt', 'updatedAt']
    for field in fields_to_remove:
        if field in modified_data:
            del modified_data[field]
    
    # Process SCQ questions with enhanced H3 wrapper
    if 'scq' in modified_data and modified_data['scq'] and 'question' in modified_data['scq']:
        question_html = modified_data['scq']['question']
        if question_html:
            result_data = enhanced_extract_and_preserve_images_fixed(question_html)
            
            if len(result_data) == 3:  # Complex processing - already has H3
                clean_text, all_images, enhanced_html = result_data
                modified_data['scq']['question'] = enhanced_html
            else:  # Simple processing - ensure H3 wrapper
                clean_text, preserved_images = result_data
                
                if clean_text.strip():
                    question_text = extract_main_question(clean_text)
                else:
                    question_text = "Visual Question"
                
                # Extract options from original HTML to preserve images
                options_list = extract_options_with_labels_from_html(question_html)
                options_text = '\n'.join(f'<div class="option">{opt}</div>' for opt in options_list) if options_list else ''
                
                # Build H3 formatted version
                h3_formatted = f'<h3>{question_text}</h3>\n'
                
                # Add preserved images after H3
                if preserved_images:
                    for img in preserved_images:
                        h3_formatted += f'{img}\n'
                    h3_formatted += '\n'
                
                # Add options if found
                if options_text:
                    h3_formatted += options_text
                
                modified_data['scq']['question'] = h3_formatted
    
    # Process MCQ questions with enhanced H3 wrapper
    if 'mcq' in modified_data and modified_data['mcq'] and 'question' in modified_data['mcq']:
        question_html = modified_data['mcq']['question']
        if question_html:
            result_data = enhanced_extract_and_preserve_images_fixed(question_html)
            
            if len(result_data) == 3:  # Complex processing - already has H3
                clean_text, all_images, enhanced_html = result_data
                modified_data['mcq']['question'] = enhanced_html
            else:  # Simple processing - ensure H3 wrapper
                clean_text, preserved_images = result_data
                
                if clean_text.strip():
                    question_text = extract_main_question(clean_text)
                else:
                    question_text = "Visual Question"
                    
                options_text = format_options_advanced(clean_text)
                
                h3_formatted = f'<h3>{question_text}</h3>\n'
                if preserved_images:
                    for img in preserved_images:
                        h3_formatted += f'{img}\n'
                    h3_formatted += '\n'
                if options_text:
                    h3_formatted += options_text
                    
                modified_data['mcq']['question'] = h3_formatted
    
    # Process Passage Questions with enhanced H3 wrapper
    if 'passageQuestion' in modified_data and modified_data['passageQuestion'].get('questions'):
        for question in modified_data['passageQuestion']['questions']:
            if 'scq' in question and question['scq'].get('ques'):
                ques_html = question['scq']['ques']
                result_data = enhanced_extract_and_preserve_images_fixed(ques_html)
                
                if len(result_data) == 3:  # Complex processing - already has H3
                    clean_text, all_images, enhanced_html = result_data
                    question['scq']['ques'] = enhanced_html
                else:  # Simple processing - ensure H3 wrapper
                    clean_text, preserved_images = result_data
                    
                    if clean_text.strip():
                        question_text = extract_main_question(clean_text)
                    else:
                        question_text = "Visual Question"
                        
                    options_text = format_options_advanced(clean_text)
                    
                    h3_formatted = f'<h3>{question_text}</h3>\n'
                    if preserved_images:
                        for img in preserved_images:
                            h3_formatted += f'{img}\n'
                        h3_formatted += '\n'
                    if options_text:
                        h3_formatted += options_text
                        
                    question['scq']['ques'] = h3_formatted
    
    return modified_data


def universal_input_analyzer(input_content):
    """
    ENHANCED ANALYZER: Provides detailed insights about input structure with chemistry detection and paragraph option support
    """
    analysis = {
        'primary_type': 'Unknown',
        'sub_types': [],
        'structure': 'Simple',
        'question_count': 0,
        'image_count': 0,
        'images': [],
        'strategy': 'Basic extraction',
        'chemistry_indicators': 0,
        'inline_formula_count': 0,
        'complex_layout': False,
        'paragraph_options_detected': False,
        'option_format': 'unknown'
    }
    
    try:
        if input_content.strip().startswith('{'):
            data = json.loads(input_content)
            analysis['primary_type'] = 'JSON'
            analysis['structure'] = 'Structured'
            
            # SCQ Analysis with chemistry detection and paragraph option support
            if 'scq' in data and data['scq'].get('question'):
                analysis['sub_types'].append('SCQ')
                analysis['question_count'] = 1
                analysis['strategy'] = 'Enhanced JSON SCQ extraction with paragraph option support'
                
                question_html = data['scq']['question']
                img_count = len(re.findall(r'<img[^>]*>', question_html, re.IGNORECASE))
                analysis['image_count'] = img_count
                
                # Check for paragraph-wrapped options
                paragraph_options = re.findall(r'<p[^>]*>\s*\([A-E]\)', question_html, re.IGNORECASE)
                if paragraph_options:
                    analysis['paragraph_options_detected'] = True
                    analysis['option_format'] = 'paragraph_wrapped'
                    analysis['sub_types'].append('Paragraph Options')
                    analysis['strategy'] = 'Enhanced JSON SCQ extraction with paragraph option parsing'
                
                # Check for chemistry-specific patterns
                chemistry_patterns = [
                    r'compound[s]?', r'molecule[s]?', r'formula', r'structure[s]?',
                    r'boiling point', r'melting point', r'alcohol', r'ether',
                    r'among.*and', r'between.*and', r'molecular formula',
                    r'C\d+H\d+O\d+', r'organic', r'reaction', r'assertion.*reason'
                ]
                
                for pattern in chemistry_patterns:
                    if re.search(pattern, question_html, re.IGNORECASE):
                        analysis['chemistry_indicators'] += 1
                
                # Detect small inline formula images
                small_img_pattern = r'<img[^>]*(?:width=["\'](?:[1-9]?\d|1[0-4]\d)["\']|height=["\'](?:[1-4]?\d)["\'])[^>]*>'
                small_images = re.findall(small_img_pattern, question_html, re.IGNORECASE)
                analysis['inline_formula_count'] = len(small_images)
                
                if img_count > 0:
                    text_len = len(clean_html_to_text(question_html).strip())
                    if text_len < 50:
                        analysis['sub_types'].append('Image-Heavy')
                    if analysis['chemistry_indicators'] > 0:
                        analysis['sub_types'].append('Chemistry')
                        analysis['strategy'] = 'Chemistry-optimized extraction with paragraph option support'
            
            # MCQ Analysis
            if 'mcq' in data and (data['mcq'].get('question') or data['mcq'].get('answer')):
                analysis['sub_types'].append('MCQ')
                if 'SCQ' not in analysis['sub_types']:
                    analysis['question_count'] = 1
                analysis['strategy'] = 'Enhanced JSON MCQ extraction with paragraph option support'
            
            # Passage Analysis
            if 'passageQuestion' in data and data['passageQuestion'].get('questions'):
                analysis['sub_types'].append('Passage')
                analysis['question_count'] = len(data['passageQuestion']['questions'])
                if data['passageQuestion'].get('passage'):
                    analysis['question_count'] += 1
                analysis['strategy'] = 'Enhanced JSON Passage extraction with paragraph option support'
                analysis['structure'] = 'Complex'
                analysis['complex_layout'] = True
            
            # Match Analysis
            if 'matchQuestion' in data and data['matchQuestion'].get('rows'):
                analysis['sub_types'].append('Matching')
                if analysis['question_count'] == 0:
                    analysis['question_count'] = 1
                analysis['strategy'] = 'Enhanced JSON Match extraction'
                analysis['structure'] = 'Tabular'
                
        else:
            # Check for paragraph-wrapped options in HTML content
            if '<p' in input_content and re.search(r'<p[^>]*>\s*\([A-E]\)', input_content, re.IGNORECASE):
                analysis['paragraph_options_detected'] = True
                analysis['option_format'] = 'paragraph_wrapped'
                
            if '<' in input_content and '>' in input_content:
                analysis['primary_type'] = 'HTML'
                analysis['strategy'] = 'Enhanced HTML parsing with context-aware image processing and paragraph option support'
                
                img_count = len(re.findall(r'<img[^>]*>', input_content, re.IGNORECASE))
                analysis['image_count'] = img_count
                
                if '<table>' in input_content or '<tr>' in input_content:
                    analysis['sub_types'].append('Table Format')
                    analysis['structure'] = 'Tabular'
                    analysis['complex_layout'] = True
                
                # Check for chemistry patterns in HTML
                chemistry_patterns = [
                    r'compound[s]?', r'molecule[s]?', r'formula', r'structure[s]?',
                    r'boiling point', r'melting point', r'alcohol', r'ether',
                    r'assertion.*reason'
                ]
                
                for pattern in chemistry_patterns:
                    if re.search(pattern, input_content, re.IGNORECASE):
                        analysis['chemistry_indicators'] += 1
                
                if analysis['chemistry_indicators'] > 0:
                    analysis['sub_types'].append('Chemistry')
                    analysis['strategy'] = 'Chemistry-optimized HTML extraction with paragraph option support'
                
                if analysis['paragraph_options_detected']:
                    analysis['sub_types'].append('Paragraph Options')
                    analysis['strategy'] += ' with paragraph option parsing'
                
            else:
                analysis['primary_type'] = 'Plain Text'
                analysis['strategy'] = 'Enhanced text pattern matching with paragraph option support'
            
            if analysis['question_count'] == 0:
                analysis['question_count'] = 1
        
        if not analysis['sub_types']:
            analysis['sub_types'].append('Standard')
            
    except json.JSONDecodeError:
        analysis['primary_type'] = 'Malformed JSON'
        analysis['strategy'] = 'Enhanced fallback text extraction with paragraph option support'
        analysis['question_count'] = 1
    except Exception:
        analysis['primary_type'] = 'Error'
        analysis['strategy'] = 'Enhanced error recovery'
    
    return analysis