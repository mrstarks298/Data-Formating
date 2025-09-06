# import re
# from html import unescape
# from bs4 import BeautifulSoup
# import json


# def clean_html_to_text(html):
#     """Clean HTML tags and return plain text - MAIN FUNCTION TO KEEP"""
#     if not html:
#         return ''
    
#     try:
#         soup = BeautifulSoup(html, 'html.parser')
        
#         # Handle ordered and unordered lists specially
#         for li in soup.find_all('li'):
#             li_text = li.get_text()
#             if li_text:
#                 new_string = ' ' + li_text.strip() + ' '
#                 li.string = new_string
        
#         text = soup.get_text(separator=' ')
#     except Exception as e:
#         print(f"DEBUG: BeautifulSoup failed: {e}")
#         # Fallback: simple regex cleaning
#         text = re.sub(r'<[^>]+>', '', html)
    
#     # Unescape HTML entities
#     text = unescape(text)
    
#     # Clean up whitespace and newlines
#     text = re.sub(r'\s+', ' ', text).strip()
#     text = text.replace('\r\n', ' ').replace('\n', ' ')
#     text = text.replace('\t', ' ')
    
#     return text


# def extract_main_question(text):
#     """Extract main question from text - ENSURES something is always returned for H3"""
#     if not text:
#         return 'Question'  # Always return something for H3
    
#     print(f"DEBUG: Cleaned text: '{text[:200]}...'")
    
#     # Handle numbered list items
#     text = re.sub(r'^\d+\.\s*', '', text.strip())
    
#     # Handle reference info (NCERT references and markdown)
#     text = re.sub(r'\*\*\*\([^)]*\)\*\*\*', '', text, flags=re.IGNORECASE)
#     text = re.sub(r'^\s*\([^)]*Page[^)]*\)\s*', '', text, flags=re.IGNORECASE)
#     text = re.sub(r'\([^)]*(?:NCERT|Page|N-\d+)[^)]*\)', '', text, flags=re.IGNORECASE)
    
#     # Find where options start with improved patterns
#     option_patterns = [
#         r'\s*\(A\)\s*', r'\s*\(1\)\s*', r'\s*\(i\)\s*', 
#         r'\s*A\.\s*', r'\s*1\.\s*', r'\s*\(a\)\s*',
#         r'Option\s*A', r'Choice\s*A', r'\bA\)\s*', r'\ba\)\s*',
#         r'<br[^>]*>\s*\([A-E]\)', r'<p[^>]*>\s*\([A-E]\)',
#     ]
    
#     question_end = len(text)
#     for pattern in option_patterns:
#         match = re.search(pattern, text, re.IGNORECASE)
#         if match and match.start() < question_end:
#             question_end = match.start()
    
#     question = text[:question_end].strip()
    
#     # Clean up common prefixes
#     question = re.sub(r'^(Q\.|Question:|Q\d+\.?|Q\d+:|\d+\.|\d+\))\s*', '', question, flags=re.IGNORECASE)
    
#     # Remove reference information in parentheses
#     question = re.sub(r'\([^)]*(?:NCERT|Page|N-\d+)[^)]*\)', '', question, flags=re.IGNORECASE)
    
#     # Remove trailing punctuation and add appropriate ending
#     question = question.rstrip('.:;,').strip()
    
#     # Add question mark if needed
#     if question and not question.endswith(('?', '.', ':')):
#         if any(word in question.lower() for word in ['which', 'what', 'how', 'when', 'where', 'why', 'who']):
#             question += '?'
    
#     # ENSURE we always return something meaningful for H3
#     final_question = question.strip() if question.strip() else 'Question'
    
#     # If final question is too short, make it more descriptive
#     if len(final_question) < 5:
#         final_question = 'Question'
    
#     print(f"DEBUG: Final question: '{final_question}'")
#     return final_question


# def format_options_advanced(text):
#     """MAIN OPTION FORMATTING - Handles complex HTML structures with mixed content"""
#     if not text:
#         return ''
    
#     print(f"DEBUG: Processing options from: '{text[-200:]}'")
    
#     # Enhanced patterns that handle spacing and boundary issues better
#     patterns_to_try = [
#         r'(\([A-E]\))\s*([^(]*?)(?=\s*\([A-E]\)|$)',    # Basic with flexible spacing
#         r'(\([A-E]\))\s*([^()]*?)(?=\s*\([A-E]\)|\s*$)',  # Allow parens in content
#         r'(\([A-E]\))\s*(.*?)(?=\s*\([A-E]\)|$)',       # Greedy matching
#     ]
    
#     for pattern in patterns_to_try:
#         matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
        
#         if matches and len(matches) >= 2:
#             # Validate matches aren't Roman numeral explanations
#             valid_matches = []
#             for label, content in matches:
#                 cleaned = re.sub(r'\s+', ' ', content.strip())
#                 cleaned = re.sub(r'^[.,:;-]\s*', '', cleaned)
                
#                 # Skip overly long content (Roman numeral explanations)
#                 if cleaned and len(cleaned) < 200:
#                     valid_matches.append((label, cleaned))
            
#             # If we have good options, format them
#             if len(valid_matches) >= 2:
#                 formatted_options = []
#                 for label, content in valid_matches:
#                     full_option = f"{label} {content}".strip()
#                     formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{full_option}</div>')
                
#                 return '\n'.join(formatted_options)
    
#     return ''


# def format_options_preserve_vertical_layout(text):
#     """SPECIALIZED FORMAT - Preserves vertical layout for specific cases"""
#     if not text:
#         return ''
        
#     print(f"DEBUG: Formatting options preserving vertical layout: '{text[:200]}...'" )
    
#     # First, handle HTML paragraph tags properly
#     p_tag_pattern = r'<p[^>]*>(.*?)</p>'
#     p_matches = re.findall(p_tag_pattern, text, re.IGNORECASE | re.DOTALL)
    
#     options = []
    
#     if p_matches:
#         print(f"DEBUG: Found {len(p_matches)} paragraph-wrapped options")
#         for match in p_matches:
#             # Clean the content from paragraph tags
#             clean_content = match.strip()
#             # Remove any remaining HTML tags except preserve important formatting
#             clean_content = re.sub(r'<(?!br\s*/?)[^>]+>', '', clean_content)
#             clean_content = re.sub(r'&nbsp;', ' ', clean_content)
#             clean_content = re.sub(r'\s+', ' ', clean_content).strip()
            
#             if clean_content and len(clean_content) > 2:
#                 # Check if this looks like an option (has letter in parentheses or actual content)
#                 if re.search(r'\([A-E]\)', clean_content, re.IGNORECASE) or len(clean_content.split()) > 1:
#                     options.append(clean_content)
#                     print(f"DEBUG: Added paragraph option: '{clean_content}'")
    
#     # If paragraph parsing didn't work well, fall back to original parsing
#     if len(options) < 2:
#         print("DEBUG: Paragraph parsing insufficient, trying line-based parsing")
        
#         # Remove paragraph tags and split by line breaks
#         text_no_p = re.sub(r'</?p[^>]*>', '\n', text)
#         text_no_p = re.sub(r'<br\s*/?>', '\n', text_no_p)
#         lines = text_no_p.split('\n')
        
#         options = []
#         for line in lines:
#             line = line.strip()
#             if not line:
#                 continue
                
#             # Clean HTML and entities
#             clean_line = re.sub(r'<[^>]+>', '', line)
#             clean_line = re.sub(r'&nbsp;', ' ', clean_line)
#             clean_line = re.sub(r'\s+', ' ', clean_line).strip()
            
#             # Check if this is an option line
#             if clean_line and (re.search(r'\([A-E]\)', clean_line, re.IGNORECASE) or 
#                               any(word in clean_line.lower() for word in ['plantae', 'fungi', 'animalia', 'protista', 'cell', 'nuclear', 'body', 'mode'])):
#                 options.append(clean_line)
#                 print(f"DEBUG: Added line option: '{clean_line}'")
    
#     # Format options with proper vertical spacing
#     if options:
#         formatted_options = []
#         for opt in options:
#             clean_opt = opt.strip()
#             if clean_opt:
#                 # Format as block element to preserve vertical spacing
#                 formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{clean_opt}</div>')
        
#         result = '\n'.join(formatted_options)
#         print(f"DEBUG: Final formatted options:\n{result}")
#         return result
    
#     print("DEBUG: No options found")
#     return ''


# def enhanced_extract_and_preserve_images_fixed(html):
#     """
#     MAIN IMAGE PROCESSING FUNCTION - Preserves EXACT image positions with H3 wrapper
#     Handles all cases: chemistry, biology, complex structures, inline images
#     """
#     if not html:
#         return '', [], '<h3>Question text not found</h3>'
    
#     # Check if input is JSON and extract the question HTML
#     if 'quesImages' in html and 'solutionImages' in html and '"questionType":' in html:
#         try:
#             import json
#             data = json.loads(html)
#             question_html = data.get('scq', {}).get('question', '')
#             if question_html:
#                 html = question_html
#             else:
#                 return '', [], ''
#         except:
#             return '', [], ''
    
#     # If HTML contains <ol> tags, return as-is since H3 wrapper doesn't work
#     if '<ol>' in html or '<ol ' in html:
#         return clean_html_to_text(html), re.findall(r'<img[^>]*>', html, re.IGNORECASE), html
    
#     print(f"DEBUG: Processing HTML: '{html[:200]}...'")
    
#     # Step 1: Clean up HTML while preserving ALL images in their exact positions
#     processed_html = html
    
#     # Only remove wrapper spans and paragraphs, but keep ALL content structure
#     processed_html = re.sub(r'<span[^>]*style="[^"]*"[^>]*>', '<span>', processed_html)
#     processed_html = re.sub(r'</?span[^>]*>', '', processed_html)
#     processed_html = re.sub(r'<p[^>]*>', '', processed_html)
#     processed_html = re.sub(r'</p>', '', processed_html)
#     processed_html = re.sub(r'\r\n\r\n', '\n', processed_html)
#     processed_html = re.sub(r'\r\n', '\n', processed_html)
#     processed_html = re.sub(r'&nbsp;', ' ', processed_html)
    
#     # Normalize image tags (convert height/width attributes to style)
#     processed_html = re.sub(
#         r'<img([^>]*?)height="([^"]*)"([^>]*?)width="([^"]*)"([^>]*?)>',
#         r'<img\1\3\5 style="height:\2px; width:\4px" />',
#         processed_html
#     )
#     processed_html = re.sub(
#         r'<img([^>]*?)width="([^"]*)"([^>]*?)height="([^"]*)"([^>]*?)>',
#         r'<img\1\3\5 style="height:\4px; width:\2px" />',
#         processed_html
#     )
    
#     # Clean up extra whitespace but preserve structure
#     processed_html = re.sub(r'\s+', ' ', processed_html).strip()
    
#     # Step 2: Detect chemistry-specific patterns for inline formula handling
#     chemistry_patterns = [
#         r'compound[s]?', r'molecule[s]?', r'formula', r'structure[s]?',
#         r'boiling point', r'melting point', r'alcohol', r'ether',
#         r'among.*and', r'between.*and', r'molecular formula',
#         r'C\d+H\d+O\d+', r'organic', r'reaction', r'products?'
#     ]
    
#     is_chemistry = any(re.search(pattern, processed_html, re.IGNORECASE) for pattern in chemistry_patterns)
    
#     # Step 3: Find where the actual question text ends and options begin
#     option_patterns = [
#         r'<br\s*/?>\s*\(([A-E])\)',  # (A) after <br />
#         r'\n\s*\(([A-E])\)',         # (A) after newline
#         r'\s+\(([A-E])\)',           # (A) after whitespace
#         r'\(([A-E])\)'               # Simple (A) pattern
#     ]
    
#     option_match = None
#     for pattern in option_patterns:
#         option_match = re.search(pattern, processed_html, re.IGNORECASE)
#         if option_match:
#             break
    
#     if option_match:
#         question_end_pos = option_match.start()
#         question_part = processed_html[:question_end_pos].strip()
#         options_part = processed_html[question_end_pos:].strip()
#     else:
#         # No options found, treat entire content as question
#         question_part = processed_html
#         options_part = ""
    
#     print(f"DEBUG: Question part: '{question_part[:100]}...'")
#     print(f"DEBUG: Options part: '{options_part[:100]}...'")
    
#     # Step 4: Handle chemistry questions with inline formulas
#     if is_chemistry and question_part:
#         # For chemistry, preserve inline images exactly where they are
#         question_text_for_h3 = re.sub(r'<img[^>]*/?>', ' ', question_part)
#         clean_question_text = clean_html_to_text(question_text_for_h3)
#         main_question = extract_main_question(clean_question_text) if clean_question_text.strip() else "Chemistry Question"
        
#         # Build result with H3 wrapper but preserve ALL original positioning
#         result_html = f'<h3>{question_part}</h3>'
#     else:
#         # For non-chemistry, use standard processing
#         question_text_only = re.sub(r'<img[^>]*/?>', ' ', question_part)
#         clean_question_text = clean_html_to_text(question_text_only)
#         main_question = extract_main_question(clean_question_text) if clean_question_text.strip() else "Question"
        
#         if question_part.strip():
#             result_html = f'<h3>{question_part}</h3>'
#         else:
#             result_html = f'<h3>{main_question}</h3>'
    
#     # Step 5: Add any large standalone images that appear between question and options
#     if options_part:
#         # Check if there are standalone images before the options
#         parts = options_part.split('(')
#         if len(parts) > 1:
#             before_first_option = parts[0].strip()
#             if before_first_option and '<img' in before_first_option:
#                 # This is a standalone image section
#                 result_html += f'\n<div class="standalone-image">{before_first_option}</div>'
#                 # Reconstruct options part
#                 remaining_content = '(' + '('.join(parts[1:])
#             else:
#                 remaining_content = options_part
#         else:
#             remaining_content = options_part
#     else:
#         remaining_content = ""
    
#     # Step 6: Add formatted options
#     if remaining_content.strip():
#         # Try vertical layout first for biology-type questions
#         if any(keyword in processed_html.lower() for keyword in ['plantae', 'fungi', 'animalia', 'protista', 'cell', 'nuclear', 'body', 'mode']):
#             formatted_options = format_options_preserve_vertical_layout(remaining_content)
#         else:
#             formatted_options = format_options_advanced(remaining_content)
        
#         if formatted_options:
#             result_html += f'\n{formatted_options}'
    
#     # Step 7: Extract all images for compatibility
#     all_images = re.findall(r'<img[^>]*/?>', html, re.IGNORECASE)
#     clean_text = clean_html_to_text(html)
    
#     print(f"DEBUG: Final result: '{result_html[:300]}...'")
#     return clean_text, all_images, result_html


# def extract_options_with_labels_from_html(html):
#     """Extract options from HTML while preserving labels and images"""
#     if not html:
#         return []
    
#     print(f"DEBUG: Extracting options from HTML: '{html[:200]}...'")
    
#     # Pattern to match (A), (B), (C), (D) with everything until next option or end
#     pattern = r'(\([A-E]\))(.*?)(?=\([A-E]\)|$)'
#     matches = re.findall(pattern, html, re.IGNORECASE | re.DOTALL)
    
#     options = []
#     for label, content in matches:
#         # Clean up whitespace but preserve HTML tags (including images)
#         content = re.sub(r'\s+', ' ', content.strip())
#         content = re.sub(r'^\s*[-–—]\s*', '', content)  # Remove leading dashes
#         content = re.sub(r'&nbsp;', ' ', content)  # Convert &nbsp; to spaces
        
#         # Remove excess tags but keep images and important formatting
#         content = re.sub(r'</?p[^>]*>', '', content)  # Remove paragraph tags
#         content = re.sub(r'</?span[^>]*>', '', content)  # Remove span tags
#         content = re.sub(r'<br\s*/?>', ' ', content)  # Convert breaks to spaces
        
#         # Clean up multiple spaces
#         content = re.sub(r'\s+', ' ', content).strip()
        
#         # Combine label with content
#         full_option = f"{label} {content}".strip()
        
#         if len(full_option) > 3:  # Must have meaningful content beyond just "(A)"
#             options.append(full_option)
#             print(f"DEBUG: Extracted option with images: '{full_option[:100]}...'")
    
#     # Enhanced fallback for complex cases
#     if len(options) < 2:
#         print("DEBUG: Trying enhanced option extraction for complex cases")
        
#         # Try splitting by paragraphs and line breaks
#         parts = re.split(r'</?p[^>]*>|<br[^>]*>', html, flags=re.IGNORECASE)
        
#         for part in parts:
#             part = part.strip()
#             if re.match(r'^\s*\([A-E]\)', part, re.IGNORECASE):
#                 # Clean this part similar to original method
#                 clean_part = re.sub(r'</?(?!img)[^>]*>', '', part)  # Remove all tags except img
#                 clean_part = re.sub(r'&nbsp;', ' ', clean_part)
#                 clean_part = re.sub(r'\s+', ' ', clean_part).strip()
#                 if len(clean_part) > 3:
#                     options.append(clean_part)
#                     print(f"DEBUG: Enhanced extraction option: '{clean_part[:100]}...'")
    
#     return options


# # JSON processing helper function
# def parse_json_question(json_input):
#     """Parse JSON structure and extract question content"""
#     try:
#         if isinstance(json_input, str):
#             data = json.loads(json_input)
#         else:
#             data = json_input
        
#         # Extract the question text from SCQ
#         question_text = data.get('scq', {}).get('question', '')
#         if not question_text:
#             return None, "No question found in JSON structure"
        
#         print(f"DEBUG: Extracted question from JSON: '{question_text[:200]}...'")
#         return question_text, None
        
#     except json.JSONDecodeError as e:
#         return None, f"JSON parsing error: {e}"
#     except Exception as e:
#         return None, f"Error extracting question: {e}"


# import re
# from html import unescape
# from bs4 import BeautifulSoup
# import json


# def clean_html_to_text(html):
#     """Clean HTML tags and return plain text - MAIN FUNCTION TO KEEP"""
#     if not html:
#         return ''
    
#     try:
#         soup = BeautifulSoup(html, 'html.parser')
        
#         # Handle ordered and unordered lists specially
#         for li in soup.find_all('li'):
#             li_text = li.get_text()
#             if li_text:
#                 new_string = ' ' + li_text.strip() + ' '
#                 li.string = new_string
        
#         text = soup.get_text(separator=' ')
#     except Exception as e:
#         print(f"DEBUG: BeautifulSoup failed: {e}")
#         # Fallback: simple regex cleaning
#         text = re.sub(r'<[^>]+>', '', html)
    
#     # Unescape HTML entities
#     text = unescape(text)
    
#     # Clean up whitespace and newlines
#     text = re.sub(r'\s+', ' ', text).strip()
#     text = text.replace('\r\n', ' ').replace('\n', ' ')
#     text = text.replace('\t', ' ')
    
#     return text


# def extract_main_question(text):
#     """Extract main question from text - ENSURES something is always returned for H3"""
#     if not text:
#         return 'Question'  # Always return something for H3
    
#     print(f"DEBUG: Cleaned text: '{text[:200]}...'")
    
#     # Handle numbered list items
#     text = re.sub(r'^\d+\.\s*', '', text.strip())
    
#     # Handle reference info (NCERT references and markdown)
#     text = re.sub(r'\*\*\*\([^)]*\)\*\*\*', '', text, flags=re.IGNORECASE)
#     text = re.sub(r'^\s*\([^)]*Page[^)]*\)\s*', '', text, flags=re.IGNORECASE)
#     text = re.sub(r'\([^)]*(?:NCERT|Page|N-\d+)[^)]*\)', '', text, flags=re.IGNORECASE)
    
#     # ENHANCED: Find where options start with improved patterns including paragraph-wrapped options
#     option_patterns = [
#         r'\s*\(A\)\s*', r'\s*\(1\)\s*', r'\s*\(i\)\s*', 
#         r'\s*A\.\s*', r'\s*1\.\s*', r'\s*\(a\)\s*',
#         r'Option\s*A', r'Choice\s*A', r'\bA\)\s*', r'\ba\)\s*',
#         r'<br[^>]*>\s*\([A-E]\)', r'<p[^>]*>\s*\([A-E]\)',
#         r'</p>\s*<p[^>]*>\s*\([A-E]\)',  # NEW: Handle paragraph-wrapped options
#         r'<p[^>]*>\([A-E]\)',  # NEW: Direct paragraph start with option
#     ]
    
#     question_end = len(text)
#     for pattern in option_patterns:
#         match = re.search(pattern, text, re.IGNORECASE)
#         if match and match.start() < question_end:
#             question_end = match.start()
    
#     question = text[:question_end].strip()
    
#     # Clean up common prefixes
#     question = re.sub(r'^(Q\.|Question:|Q\d+\.?|Q\d+:|\d+\.|\d+\))\s*', '', question, flags=re.IGNORECASE)
    
#     # Remove reference information in parentheses
#     question = re.sub(r'\([^)]*(?:NCERT|Page|N-\d+)[^)]*\)', '', question, flags=re.IGNORECASE)
    
#     # Remove trailing punctuation and add appropriate ending
#     question = question.rstrip('.:;,').strip()
    
#     # Add question mark if needed
#     if question and not question.endswith(('?', '.', ':')):
#         if any(word in question.lower() for word in ['which', 'what', 'how', 'when', 'where', 'why', 'who']):
#             question += '?'
    
#     # ENSURE we always return something meaningful for H3
#     final_question = question.strip() if question.strip() else 'Question'
    
#     # If final question is too short, make it more descriptive
#     if len(final_question) < 5:
#         final_question = 'Question'
    
#     print(f"DEBUG: Final question: '{final_question}'")
#     return final_question


# def format_options_advanced(text):
#     """ENHANCED OPTION FORMATTING - Now handles paragraph-wrapped options properly"""
#     if not text:
#         return ''
    
#     print(f"DEBUG: Processing options from: '{text[-200:]}'")
    
#     # NEW: First try to handle paragraph-wrapped options
#     paragraph_pattern = r'<p[^>]*>\s*\(([A-E])\)\s*(.*?)</p>'
#     paragraph_matches = re.findall(paragraph_pattern, text, re.IGNORECASE | re.DOTALL)
    
#     if paragraph_matches and len(paragraph_matches) >= 2:
#         print(f"DEBUG: Found {len(paragraph_matches)} paragraph-wrapped options")
#         formatted_options = []
        
#         for label, content in paragraph_matches:
#             # Clean the content
#             content = re.sub(r'<[^>]+>', '', content)  # Remove any remaining HTML tags
#             content = re.sub(r'&nbsp;', ' ', content)
#             content = re.sub(r'\s+', ' ', content.strip())
            
#             if content:  # Only add if there's actual content
#                 full_option = f"({label}) {content}".strip()
#                 formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{full_option}</div>')
#                 print(f"DEBUG: Added paragraph option: '({label}) {content[:50]}...'")
        
#         if formatted_options:
#             return '\n'.join(formatted_options)
    
#     # Fallback to original patterns if paragraph parsing didn't work
#     patterns_to_try = [
#         r'(\([A-E]\))\s*([^(]*?)(?=\s*\([A-E]\)|$)',    # Basic with flexible spacing
#         r'(\([A-E]\))\s*([^()]*?)(?=\s*\([A-E]\)|\s*$)',  # Allow parens in content
#         r'(\([A-E]\))\s*(.*?)(?=\s*\([A-E]\)|$)',       # Greedy matching
#     ]
    
#     for pattern in patterns_to_try:
#         matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
        
#         if matches and len(matches) >= 2:
#             # Validate matches aren't Roman numeral explanations
#             valid_matches = []
#             for label, content in matches:
#                 cleaned = re.sub(r'\s+', ' ', content.strip())
#                 cleaned = re.sub(r'^[.,:;-]\s*', '', cleaned)
                
#                 # Skip overly long content (Roman numeral explanations)
#                 if cleaned and len(cleaned) < 200:
#                     valid_matches.append((label, cleaned))
            
#             # If we have good options, format them
#             if len(valid_matches) >= 2:
#                 formatted_options = []
#                 for label, content in valid_matches:
#                     full_option = f"{label} {content}".strip()
#                     formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{full_option}</div>')
                
#                 return '\n'.join(formatted_options)
    
#     return ''


# def format_options_preserve_vertical_layout(text):
#     """SPECIALIZED FORMAT - Preserves vertical layout for specific cases"""
#     if not text:
#         return ''
        
#     print(f"DEBUG: Formatting options preserving vertical layout: '{text[:200]}...'" )
    
#     # First, handle HTML paragraph tags properly
#     p_tag_pattern = r'<p[^>]*>(.*?)</p>'
#     p_matches = re.findall(p_tag_pattern, text, re.IGNORECASE | re.DOTALL)
    
#     options = []
    
#     if p_matches:
#         print(f"DEBUG: Found {len(p_matches)} paragraph-wrapped options")
#         for match in p_matches:
#             # Clean the content from paragraph tags
#             clean_content = match.strip()
#             # Remove any remaining HTML tags except preserve important formatting
#             clean_content = re.sub(r'<(?!br\s*/?)[^>]+>', '', clean_content)
#             clean_content = re.sub(r'&nbsp;', ' ', clean_content)
#             clean_content = re.sub(r'\s+', ' ', clean_content).strip()
            
#             if clean_content and len(clean_content) > 2:
#                 # Check if this looks like an option (has letter in parentheses or actual content)
#                 if re.search(r'\([A-E]\)', clean_content, re.IGNORECASE) or len(clean_content.split()) > 1:
#                     options.append(clean_content)
#                     print(f"DEBUG: Added paragraph option: '{clean_content}'")
    
#     # If paragraph parsing didn't work well, fall back to original parsing
#     if len(options) < 2:
#         print("DEBUG: Paragraph parsing insufficient, trying line-based parsing")
        
#         # Remove paragraph tags and split by line breaks
#         text_no_p = re.sub(r'</?p[^>]*>', '\n', text)
#         text_no_p = re.sub(r'<br\s*/?>', '\n', text_no_p)
#         lines = text_no_p.split('\n')
        
#         options = []
#         for line in lines:
#             line = line.strip()
#             if not line:
#                 continue
                
#             # Clean HTML and entities
#             clean_line = re.sub(r'<[^>]+>', '', line)
#             clean_line = re.sub(r'&nbsp;', ' ', clean_line)
#             clean_line = re.sub(r'\s+', ' ', clean_line).strip()
            
#             # Check if this is an option line
#             if clean_line and (re.search(r'\([A-E]\)', clean_line, re.IGNORECASE) or 
#                               any(word in clean_line.lower() for word in ['plantae', 'fungi', 'animalia', 'protista', 'cell', 'nuclear', 'body', 'mode'])):
#                 options.append(clean_line)
#                 print(f"DEBUG: Added line option: '{clean_line}'")
    
#     # Format options with proper vertical spacing
#     if options:
#         formatted_options = []
#         for opt in options:
#             clean_opt = opt.strip()
#             if clean_opt:
#                 # Format as block element to preserve vertical spacing
#                 formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{clean_opt}</div>')
        
#         result = '\n'.join(formatted_options)
#         print(f"DEBUG: Final formatted options:\n{result}")
#         return result
    
#     print("DEBUG: No options found")
#     return ''


# def enhanced_extract_and_preserve_images_fixed(html):
#     """
#     ENHANCED MAIN IMAGE PROCESSING FUNCTION - Now properly handles paragraph-wrapped options
#     """
#     if not html:
#         return '', [], '<h3>Question text not found</h3>'
    
#     # Check if input is JSON and extract the question HTML
#     if 'quesImages' in html and 'solutionImages' in html and '"questionType":' in html:
#         try:
#             import json
#             data = json.loads(html)
#             question_html = data.get('scq', {}).get('question', '')
#             if question_html:
#                 html = question_html
#             else:
#                 return '', [], ''
#         except:
#             return '', [], ''
    
#     # If HTML contains <ol> tags, return as-is since H3 wrapper doesn't work
#     if '<ol>' in html or '<ol ' in html:
#         return clean_html_to_text(html), re.findall(r'<img[^>]*>', html, re.IGNORECASE), html
    
#     print(f"DEBUG: Processing HTML: '{html[:200]}...'")
    
#     # Step 1: Clean up HTML while preserving ALL images in their exact positions
#     processed_html = html
    
#     # Only remove wrapper spans, but keep paragraph structure for option detection
#     processed_html = re.sub(r'<span[^>]*style="[^"]*"[^>]*>', '<span>', processed_html)
#     processed_html = re.sub(r'</?span[^>]*>', '', processed_html)
#     processed_html = re.sub(r'\r\n\r\n', '\n', processed_html)
#     processed_html = re.sub(r'\r\n', '\n', processed_html)
#     processed_html = re.sub(r'&nbsp;', ' ', processed_html)
    
#     # Normalize image tags (convert height/width attributes to style)
#     processed_html = re.sub(
#         r'<img([^>]*?)height="([^"]*)"([^>]*?)width="([^"]*)"([^>]*?)>',
#         r'<img\1\3\5 style="height:\2px; width:\4px" />',
#         processed_html
#     )
#     processed_html = re.sub(
#         r'<img([^>]*?)width="([^"]*)"([^>]*?)height="([^"]*)"([^>]*?)>',
#         r'<img\1\3\5 style="height:\4px; width:\2px" />',
#         processed_html
#     )
    
#     # Clean up extra whitespace but preserve structure
#     processed_html = re.sub(r'\s+', ' ', processed_html).strip()
    
#     # Step 2: ENHANCED option detection - now handles paragraph-wrapped options
#     option_patterns = [
#         r'<p[^>]*>\s*\([A-E]\)',      # NEW: Paragraph-wrapped options (priority)
#         r'</p>\s*<p[^>]*>\s*\([A-E]\)', # NEW: Between paragraphs
#         r'<br\s*/?>\s*\([A-E]\)',     # (A) after <br />
#         r'\n\s*\([A-E]\)',            # (A) after newline
#         r'\s+\([A-E]\)',              # (A) after whitespace
#         r'\([A-E]\)'                  # Simple (A) pattern
#     ]
    
#     option_match = None
#     for pattern in option_patterns:
#         option_match = re.search(pattern, processed_html, re.IGNORECASE)
#         if option_match:
#             print(f"DEBUG: Found options using pattern: {pattern}")
#             break
    
#     if option_match:
#         question_end_pos = option_match.start()
#         question_part = processed_html[:question_end_pos].strip()
#         options_part = processed_html[question_end_pos:].strip()
#     else:
#         # No options found, treat entire content as question
#         question_part = processed_html
#         options_part = ""
    
#     print(f"DEBUG: Question part: '{question_part[:100]}...'")
#     print(f"DEBUG: Options part: '{options_part[:100]}...'")
    
#     # Step 3: Extract main question for H3
#     question_text_for_h3 = re.sub(r'<img[^>]*/?>', ' ', question_part)
#     # Also remove paragraph tags for cleaner H3 text
#     question_text_for_h3 = re.sub(r'</?p[^>]*>', ' ', question_text_for_h3)
#     clean_question_text = clean_html_to_text(question_text_for_h3)
#     main_question = extract_main_question(clean_question_text) if clean_question_text.strip() else "Question"
    
#     # Step 4: Build result with H3 wrapper
#     # Step 4: Build result with H3 wrapper
#     # if question_part.strip():
#     #     # Remove paragraph tags from question part but keep content and images
#     #     question_content = re.sub(r'</?p[^>]*>', '', question_part)
#     #     # Only add question-content div if it has different content than H3
#     #     clean_question_content = clean_html_to_text(question_content).strip()
#     #     if clean_question_content and clean_question_content != main_question:
#     #         result_html = f'<h3>{main_question}</h3>\n<div class="question-content">{question_content}</div>'
#     #     else:
#     #         result_html = f'<h3>{main_question}</h3>'
#     # else:
#     #     result_html = f'<h3>{main_question}</h3>'

#     # Step 4: Build result with H3 wrapper
#     if question_part.strip():
#         # For assertion-reason type questions, make them horizontal
#         if any(keyword in clean_question_text.lower() for keyword in ['assertion', 'reason']):
#             # Convert paragraphs to inline spans for horizontal layout
#             question_content = re.sub(r'<p([^>]*)>', '<span style="display: inline; margin-right: 10px;">', question_part)
#             question_content = re.sub(r'</p>', '</span>', question_content)
#             question_content = re.sub(r'\s*<span[^>]*>\s*</span>\s*', '', question_content)  # Remove empty spans
#             result_html = f'<h3>Assertion and Reason Question</h3>\n<div class="question-content" style="line-height: 1.5;">{question_content}</div>'
#         else:
#             # For other questions, use the existing logic
#             question_content = re.sub(r'</?p[^>]*>', '', question_part)
#             clean_question_content = clean_html_to_text(question_content).strip()
#             if clean_question_content and len(clean_question_content) > len(main_question) + 20:
#                 result_html = f'<h3>{main_question}</h3>\n<div class="question-content">{question_content}</div>'
#             else:
#                 result_html = f'<h3>{main_question}</h3>'
#     else:
#         result_html = f'<h3>{main_question}</h3>'
         
    
#     # Step 5: Add formatted options using enhanced option processing
#     if options_part.strip():
#         print("DEBUG: Processing options part...")
        
#         # Use the enhanced option formatting that handles paragraphs
#         formatted_options = format_options_advanced(options_part)
        
#         if not formatted_options:
#             # Try vertical layout preservation as fallback
#             formatted_options = format_options_preserve_vertical_layout(options_part)
        
#         if formatted_options:
#             result_html += f'\n{formatted_options}'
#             print(f"DEBUG: Added formatted options: {len(formatted_options)} characters")
#         else:
#             print("DEBUG: No options could be formatted, adding raw options")
#             # Last resort: add raw options content (cleaned of paragraph tags)
#             clean_options = re.sub(r'</?p[^>]*>', '<br/>', options_part)
#             result_html += f'\n<div class="raw-options">{clean_options}</div>'
    
#     # Step 6: Extract all images for compatibility
#     all_images = re.findall(r'<img[^>]*/?>', html, re.IGNORECASE)
#     clean_text = clean_html_to_text(html)
    
#     print(f"DEBUG: Final result: '{result_html[:300]}...'")
#     return clean_text, all_images, result_html


# def extract_options_with_labels_from_html(html):
#     """ENHANCED - Extract options from HTML while preserving labels and images"""
#     if not html:
#         return []
    
#     print(f"DEBUG: Extracting options from HTML: '{html[:200]}...'")
    
#     # NEW: First try paragraph-wrapped options
#     paragraph_pattern = r'<p[^>]*>\s*\(([A-E])\)\s*(.*?)</p>'
#     paragraph_matches = re.findall(paragraph_pattern, html, re.IGNORECASE | re.DOTALL)
    
#     if paragraph_matches and len(paragraph_matches) >= 2:
#         print(f"DEBUG: Found {len(paragraph_matches)} paragraph-wrapped options")
#         options = []
        
#         for label, content in paragraph_matches:
#             # Clean the content but preserve images
#             content = re.sub(r'</?(?!img)[^>]*>', '', content)  # Remove all tags except img
#             content = re.sub(r'&nbsp;', ' ', content)
#             content = re.sub(r'\s+', ' ', content.strip())
            
#             full_option = f"({label}) {content}".strip()
#             if len(full_option) > 3:
#                 options.append(full_option)
#                 print(f"DEBUG: Extracted paragraph option: '{full_option[:100]}...'")
        
#         if options:
#             return options
    
#     # Fallback to original pattern matching
#     pattern = r'(\([A-E]\))(.*?)(?=\([A-E]\)|$)'
#     matches = re.findall(pattern, html, re.IGNORECASE | re.DOTALL)
    
#     options = []
#     for label, content in matches:
#         # Clean up whitespace but preserve HTML tags (including images)
#         content = re.sub(r'\s+', ' ', content.strip())
#         content = re.sub(r'^\s*[-–—]\s*', '', content)  # Remove leading dashes
#         content = re.sub(r'&nbsp;', ' ', content)  # Convert &nbsp; to spaces
        
#         # Remove excess tags but keep images and important formatting
#         content = re.sub(r'</?p[^>]*>', '', content)  # Remove paragraph tags
#         content = re.sub(r'</?span[^>]*>', '', content)  # Remove span tags
#         content = re.sub(r'<br\s*/?>', ' ', content)  # Convert breaks to spaces
        
#         # Clean up multiple spaces
#         content = re.sub(r'\s+', ' ', content).strip()
        
#         # Combine label with content
#         full_option = f"{label} {content}".strip()
        
#         if len(full_option) > 3:  # Must have meaningful content beyond just "(A)"
#             options.append(full_option)
#             print(f"DEBUG: Extracted option: '{full_option[:100]}...'")
    
#     return options


# # JSON processing helper function
# def parse_json_question(json_input):
#     """Parse JSON structure and extract question content"""
#     try:
#         if isinstance(json_input, str):
#             data = json.loads(json_input)
#         else:
#             data = json_input
        
#         # Extract the question text from SCQ
#         question_text = data.get('scq', {}).get('question', '')
#         if not question_text:
#             return None, "No question found in JSON structure"
        
#         print(f"DEBUG: Extracted question from JSON: '{question_text[:200]}...'")
#         return question_text, None
        
#     except json.JSONDecodeError as e:
#         return None, f"JSON parsing error: {e}"
#     except Exception as e:
#         return None, f"Error extracting question: {e}"



import re
from html import unescape
from bs4 import BeautifulSoup
import json


def clean_html_to_text(html):
    """Clean HTML tags and return plain text - MAIN FUNCTION TO KEEP"""
    if not html:
        return ''
    
    try:
        soup = BeautifulSoup(html, 'html.parser')
        
        # Handle ordered and unordered lists specially
        for li in soup.find_all('li'):
            li_text = li.get_text()
            if li_text:
                new_string = ' ' + li_text.strip() + ' '
                li.string = new_string
        
        text = soup.get_text(separator=' ')
    except Exception as e:
        print(f"DEBUG: BeautifulSoup failed: {e}")
        # Fallback: simple regex cleaning
        text = re.sub(r'<[^>]+>', '', html)
    
    # Unescape HTML entities
    text = unescape(text)
    
    # Clean up whitespace and newlines
    text = re.sub(r'\s+', ' ', text).strip()
    text = text.replace('\r\n', ' ').replace('\n', ' ')
    text = text.replace('\t', ' ')
    
    return text


def extract_main_question(text):
    """Extract main question from text - ENSURES something is always returned for H3"""
    if not text:
        return 'Question'  # Always return something for H3
    
    print(f"DEBUG: Cleaned text: '{text[:200]}...'")
    
    # Handle numbered list items
    text = re.sub(r'^\d+\.\s*', '', text.strip())
    
    # Handle reference info (NCERT references and markdown)
    text = re.sub(r'\*\*\*\([^)]*\)\*\*\*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'^\s*\([^)]*Page[^)]*\)\s*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\([^)]*(?:NCERT|Page|N-\d+)[^)]*\)', '', text, flags=re.IGNORECASE)
    
    # NEW: Handle chemistry reaction questions better
    text = re.sub(r'^(major|minor)\s+(product|compound)\s+(obtained|formed|produced)\s+(in\s+the\s+reaction\s+is:?)\s*', 
                  'Major product obtained in the reaction', text, flags=re.IGNORECASE)
    text = re.sub(r'^(product|compound)\s+(obtained|formed|produced)\s+(in\s+the\s+reaction\s+is:?)\s*', 
                  'Product obtained in the reaction', text, flags=re.IGNORECASE)
    text = re.sub(r'^(the\s+)?(major|minor)\s+(product)\s+(is:?)\s*', 
                  'Major product', text, flags=re.IGNORECASE)
    
    # ENHANCED: Find where options start with improved patterns including paragraph-wrapped options
    option_patterns = [
        r'\s*\(A\)\s*', r'\s*\(1\)\s*', r'\s*\(i\)\s*', 
        r'\s*A\.\s*', r'\s*1\.\s*', r'\s*\(a\)\s*',
        r'Option\s*A', r'Choice\s*A', r'\bA\)\s*', r'\ba\)\s*',
        r'<br[^>]*>\s*\([A-E]\)', r'<p[^>]*>\s*\([A-E]\)',
        r'</p>\s*<p[^>]*>\s*\([A-E]\)',  # Handle paragraph-wrapped options
        r'<p[^>]*>\([A-E]\)',  # Direct paragraph start with option
    ]
    
    question_end = len(text)
    for pattern in option_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match and match.start() < question_end:
            question_end = match.start()
    
    question = text[:question_end].strip()
    
    # Clean up common prefixes
    question = re.sub(r'^(Q\.|Question:|Q\d+\.?|Q\d+:|\d+\.|\d+\))\s*', '', question, flags=re.IGNORECASE)
    
    # Remove reference information in parentheses
    question = re.sub(r'\([^)]*(?:NCERT|Page|N-\d+)[^)]*\)', '', question, flags=re.IGNORECASE)
    
    # Remove trailing punctuation and add appropriate ending
    question = question.rstrip('.:;,').strip()
    
    # Add question mark if needed for question words
    if question and not question.endswith(('?', '.', ':')):
        if any(word in question.lower() for word in ['which', 'what', 'how', 'when', 'where', 'why', 'who']):
            question += '?'
    
    # ENSURE we always return something meaningful for H3
    final_question = question.strip() if question.strip() else 'Question'
    
    # If final question is too short, make it more descriptive
    if len(final_question) < 5:
        final_question = 'Question'
    
    print(f"DEBUG: Final question: '{final_question}'")
    return final_question


def format_options_advanced(text):
    """ENHANCED OPTION FORMATTING - Now handles paragraph-wrapped options properly"""
    if not text:
        return ''
    
    print(f"DEBUG: Processing options from: '{text[-200:]}'")
    
    # NEW: First try to handle paragraph-wrapped options
    paragraph_pattern = r'<p[^>]*>\s*\(([A-E])\)\s*(.*?)</p>'
    paragraph_matches = re.findall(paragraph_pattern, text, re.IGNORECASE | re.DOTALL)
    
    if paragraph_matches and len(paragraph_matches) >= 2:
        print(f"DEBUG: Found {len(paragraph_matches)} paragraph-wrapped options")
        formatted_options = []
        
        for label, content in paragraph_matches:
            # Clean the content
            content = re.sub(r'<[^>]+>', '', content)  # Remove any remaining HTML tags
            content = re.sub(r'&nbsp;', ' ', content)
            content = re.sub(r'\s+', ' ', content.strip())
            
            if content:  # Only add if there's actual content
                full_option = f"({label}) {content}".strip()
                formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{full_option}</div>')
                print(f"DEBUG: Added paragraph option: '({label}) {content[:50]}...'")
        
        if formatted_options:
            return '\n'.join(formatted_options)
    
    # Fallback to original patterns if paragraph parsing didn't work
    patterns_to_try = [
        r'(\([A-E]\))\s*([^(]*?)(?=\s*\([A-E]\)|$)',    # Basic with flexible spacing
        r'(\([A-E]\))\s*([^()]*?)(?=\s*\([A-E]\)|\s*$)',  # Allow parens in content
        r'(\([A-E]\))\s*(.*?)(?=\s*\([A-E]\)|$)',       # Greedy matching
    ]
    
    for pattern in patterns_to_try:
        matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
        
        if matches and len(matches) >= 2:
            # Validate matches aren't Roman numeral explanations
            valid_matches = []
            for label, content in matches:
                cleaned = re.sub(r'\s+', ' ', content.strip())
                cleaned = re.sub(r'^[.,:;-]\s*', '', cleaned)
                
                # Skip overly long content (Roman numeral explanations)
                if cleaned and len(cleaned) < 200:
                    valid_matches.append((label, cleaned))
            
            # If we have good options, format them
            if len(valid_matches) >= 2:
                formatted_options = []
                for label, content in valid_matches:
                    full_option = f"{label} {content}".strip()
                    formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{full_option}</div>')
                
                return '\n'.join(formatted_options)
    
    return ''


def format_options_preserve_vertical_layout(text):
    """SPECIALIZED FORMAT - Preserves vertical layout for specific cases"""
    if not text:
        return ''
        
    print(f"DEBUG: Formatting options preserving vertical layout: '{text[:200]}...'" )
    
    # First, handle HTML paragraph tags properly
    p_tag_pattern = r'<p[^>]*>(.*?)</p>'
    p_matches = re.findall(p_tag_pattern, text, re.IGNORECASE | re.DOTALL)
    
    options = []
    
    if p_matches:
        print(f"DEBUG: Found {len(p_matches)} paragraph-wrapped options")
        for match in p_matches:
            # Clean the content from paragraph tags
            clean_content = match.strip()
            # Remove any remaining HTML tags except preserve important formatting
            clean_content = re.sub(r'<(?!br\s*/?)[^>]+>', '', clean_content)
            clean_content = re.sub(r'&nbsp;', ' ', clean_content)
            clean_content = re.sub(r'\s+', ' ', clean_content).strip()
            
            if clean_content and len(clean_content) > 2:
                # Check if this looks like an option (has letter in parentheses or actual content)
                if re.search(r'\([A-E]\)', clean_content, re.IGNORECASE) or len(clean_content.split()) > 1:
                    options.append(clean_content)
                    print(f"DEBUG: Added paragraph option: '{clean_content}'")
    
    # If paragraph parsing didn't work well, fall back to original parsing
    if len(options) < 2:
        print("DEBUG: Paragraph parsing insufficient, trying line-based parsing")
        
        # Remove paragraph tags and split by line breaks
        text_no_p = re.sub(r'</?p[^>]*>', '\n', text)
        text_no_p = re.sub(r'<br\s*/?>', '\n', text_no_p)
        lines = text_no_p.split('\n')
        
        options = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Clean HTML and entities
            clean_line = re.sub(r'<[^>]+>', '', line)
            clean_line = re.sub(r'&nbsp;', ' ', clean_line)
            clean_line = re.sub(r'\s+', ' ', clean_line).strip()
            
            # Check if this is an option line
            if clean_line and (re.search(r'\([A-E]\)', clean_line, re.IGNORECASE) or 
                              any(word in clean_line.lower() for word in ['plantae', 'fungi', 'animalia', 'protista', 'cell', 'nuclear', 'body', 'mode'])):
                options.append(clean_line)
                print(f"DEBUG: Added line option: '{clean_line}'")
    
    # Format options with proper vertical spacing
    if options:
        formatted_options = []
        for opt in options:
            clean_opt = opt.strip()
            if clean_opt:
                # Format as block element to preserve vertical spacing
                formatted_options.append(f'<div class="option" style="margin-bottom: 10px;">{clean_opt}</div>')
        
        result = '\n'.join(formatted_options)
        print(f"DEBUG: Final formatted options:\n{result}")
        return result
    
    print("DEBUG: No options found")
    return ''


def enhanced_extract_and_preserve_images_fixed(html):
    """
    ENHANCED MAIN IMAGE PROCESSING FUNCTION - Now properly handles mixed content with better preservation
    """
    if not html:
        return '', [], '<h3>Question text not found</h3>'
    
    # Check if input is JSON and extract the question HTML
    if 'quesImages' in html and 'solutionImages' in html and '"questionType":' in html:
        try:
            import json
            data = json.loads(html)
            question_html = data.get('scq', {}).get('question', '')
            if question_html:
                html = question_html
            else:
                return '', [], ''
        except:
            return '', [], ''
    
    # If HTML contains <ol> tags, return as-is since H3 wrapper doesn't work
    if '<ol>' in html or '<ol ' in html:
        return clean_html_to_text(html), re.findall(r'<img[^>]*>', html, re.IGNORECASE), html
    
    print(f"DEBUG: Processing HTML: '{html[:200]}...'")
    
    # Step 1: Clean up HTML while preserving ALL images in their exact positions
    processed_html = html
    
    # Only remove wrapper spans, but keep paragraph structure for option detection
    processed_html = re.sub(r'<span[^>]*style="[^"]*"[^>]*>', '<span>', processed_html)
    processed_html = re.sub(r'</?span[^>]*>', '', processed_html)
    processed_html = re.sub(r'\r\n\r\n', '\n', processed_html)
    processed_html = re.sub(r'\r\n', '\n', processed_html)
    processed_html = re.sub(r'&nbsp;', ' ', processed_html)
    
    # Normalize image tags (convert height/width attributes to style) - PRESERVE ALL STYLING
    processed_html = re.sub(
        r'<img([^>]*?)height="([^"]*)"([^>]*?)width="([^"]*)"([^>]*?)>',
        r'<img\1\3\5 style="height:\2px; width:\4px" />',
        processed_html
    )
    processed_html = re.sub(
        r'<img([^>]*?)width="([^"]*)"([^>]*?)height="([^"]*)"([^>]*?)>',
        r'<img\1\3\5 style="height:\4px; width:\2px" />',
        processed_html
    )
    
    # Clean up extra whitespace but preserve structure - LESS AGGRESSIVE
    processed_html = re.sub(r'\s+', ' ', processed_html).strip()
    # Preserve line breaks between images and text
    processed_html = re.sub(r'(<br\s*/?>\s*)+', '<br />', processed_html)
    
    # Step 2: ENHANCED option detection - now handles paragraph-wrapped options
    option_patterns = [
        r'<p[^>]*>\s*\([A-E]\)',      # NEW: Paragraph-wrapped options (priority)
        r'</p>\s*<p[^>]*>\s*\([A-E]\)', # NEW: Between paragraphs
        r'<br\s*/?>\s*\([A-E]\)',     # (A) after <br />
        r'\n\s*\([A-E]\)',            # (A) after newline
        r'\s+\([A-E]\)',              # (A) after whitespace  
        r'\([A-E]\)'                  # Simple (A) pattern
    ]
    
    option_match = None
    # For assertion-reason questions, look more carefully for options
    if any(keyword in clean_html_to_text(processed_html).lower() for keyword in ['assertion', 'reason']):
        print("DEBUG: Assertion-reason detected - using specialized option detection")
        # Look for the first option after both assertion and reason are complete
        assertion_reason_end = 0
        reason_match = re.search(r'reason\s*:.*?</p>', processed_html, re.IGNORECASE | re.DOTALL)
        if reason_match:
            assertion_reason_end = reason_match.end()
        
        # Now look for options starting from after the reason
        remaining_html = processed_html[assertion_reason_end:]
        for pattern in option_patterns:
            option_match = re.search(pattern, remaining_html, re.IGNORECASE)
            if option_match:
                # Adjust position to account for the offset
                class FakeMatch:
                    def __init__(self, start_pos):
                        self._start = assertion_reason_end + start_pos
                    def start(self):
                        return self._start
                option_match = FakeMatch(option_match.start())
                print(f"DEBUG: Found assertion-reason options at position {option_match.start()}")
                break
    else:
        # Regular option detection
        for pattern in option_patterns:
            option_match = re.search(pattern, processed_html, re.IGNORECASE)
            if option_match:
                print(f"DEBUG: Found options using pattern: {pattern}")
                break
    
    if option_match:
        question_end_pos = option_match.start()
        question_part = processed_html[:question_end_pos].strip()
        options_part = processed_html[question_end_pos:].strip()
    else:
        # No options found, treat entire content as question
        question_part = processed_html
        options_part = ""
    
    print(f"DEBUG: Question part: '{question_part[:100]}...'")
    print(f"DEBUG: Options part: '{options_part[:100]}...'")
    
    # Step 3: Extract main question for H3 - IMPROVED FOR CHEMISTRY
    question_text_for_h3 = re.sub(r'<img[^>]*/?>', ' ', question_part)
    # Also remove paragraph tags for cleaner H3 text
    question_text_for_h3 = re.sub(r'</?p[^>]*>', ' ', question_text_for_h3)
    # Remove excessive <br> tags for H3
    question_text_for_h3 = re.sub(r'<br\s*/?>', ' ', question_text_for_h3)
    clean_question_text = clean_html_to_text(question_text_for_h3)
    main_question = extract_main_question(clean_question_text) if clean_question_text.strip() else "Question"
    
    # Step 4: Build result with H3 wrapper - ENHANCED FOR MIXED CONTENT
    if question_part.strip():
        clean_text_check = clean_html_to_text(question_part)
        
        # NEW: Special handling for chemistry reaction questions
        if any(word in clean_text_check.lower() for word in ['reaction', 'product', 'compound', 'obtained', 'formed']):
            print("DEBUG: Chemistry reaction detected - preserving original structure")
            # For chemistry reactions with images, preserve all content after H3
            # Remove only excessive <br> tags at start/end
            question_content = re.sub(r'^(<br\s*/?>\s*)+', '', question_part)
            question_content = re.sub(r'(<br\s*/?>\s*)+$', '', question_content)
            result_html = f'<h3>{main_question}</h3>\n{question_content}'
            
        # For assertion-reason type questions, preserve vertical structure but format nicely
        elif any(keyword in clean_text_check.lower() for keyword in ['assertion', 'reason']):
            print("DEBUG: Assertion-Reason question detected - preserving vertical structure")
            # Keep paragraphs but style them for better readability
            question_content = re.sub(r'<p([^>]*)>', '<div class="assertion-reason-item" style="margin-bottom: 15px; padding: 8px; background-color: #f9f9f9; border-left: 3px solid #007bff;">', question_part)
            question_content = re.sub(r'</p>', '</div>', question_content)
            # Clean up any empty divs
            question_content = re.sub(r'\s*<div[^>]*>\s*</div>\s*', '', question_content)
            # Preserve NCERT references with special styling
            question_content = re.sub(r'<em><strong>\(([^)]*(?:NCERT|Page|N-\d+)[^)]*)\)</strong></em>', 
                                    r'<small style="color: #666; font-style: italic;">(\1)</small>', question_content)
            result_html = f'<h3>Assertion and Reason Question</h3>\n<div class="question-content" style="line-height: 1.6;">{question_content}</div>'
            
        else:
            # For other questions, use existing logic but be more conservative
            question_content = re.sub(r'</?p[^>]*>', '', question_part)
            clean_question_content = clean_html_to_text(question_content).strip()
            
            # Only wrap in div if there's substantial additional content
            if clean_question_content and len(clean_question_content) > len(main_question) + 30:
                result_html = f'<h3>{main_question}</h3>\n<div class="question-content">{question_content}</div>'
            else:
                # Just H3 if content is minimal or mostly covered by H3
                result_html = f'<h3>{main_question}</h3>'
                # But if there are images in question_part, include them
                if '<img' in question_part:
                    image_only_content = re.sub(r'<(?!img)[^>]*>', '', question_part)
                    image_only_content = re.sub(r'[^<>]*(?=<img)', '', image_only_content)
                    if '<img' in image_only_content:
                        result_html += f'\n{image_only_content}'
    else:
        result_html = f'<h3>{main_question}</h3>'
         
    
    # Step 5: Add formatted options using enhanced option processing
    if options_part.strip():
        print("DEBUG: Processing options part...")
        
        # Use the enhanced option formatting that handles paragraphs
        formatted_options = format_options_advanced(options_part)
        
        if not formatted_options:
            # Try vertical layout preservation as fallback
            formatted_options = format_options_preserve_vertical_layout(options_part)
        
        if formatted_options:
            result_html += f'\n{formatted_options}'
            print(f"DEBUG: Added formatted options: {len(formatted_options)} characters")
        else:
            print("DEBUG: No options could be formatted, adding raw options")
            # Last resort: add raw options content (cleaned of paragraph tags)
            clean_options = re.sub(r'</?p[^>]*>', '<br/>', options_part)
            result_html += f'\n<div class="raw-options">{clean_options}</div>'
    
    # Step 6: Extract all images for compatibility
    all_images = re.findall(r'<img[^>]*/?>', html, re.IGNORECASE)
    clean_text = clean_html_to_text(html)
    
    print(f"DEBUG: Final result: '{result_html[:300]}...'")
    print(f"DEBUG: Found {len(all_images)} images total")
    return clean_text, all_images, result_html


def extract_options_with_labels_from_html(html):
    """ENHANCED - Extract options from HTML while preserving labels and images"""
    if not html:
        return []
    
    print(f"DEBUG: Extracting options from HTML: '{html[:200]}...'")
    
    # NEW: First try paragraph-wrapped options
    paragraph_pattern = r'<p[^>]*>\s*\(([A-E])\)\s*(.*?)</p>'
    paragraph_matches = re.findall(paragraph_pattern, html, re.IGNORECASE | re.DOTALL)
    
    if paragraph_matches and len(paragraph_matches) >= 2:
        print(f"DEBUG: Found {len(paragraph_matches)} paragraph-wrapped options")
        options = []
        
        for label, content in paragraph_matches:
            # Clean the content but preserve images
            content = re.sub(r'</?(?!img)[^>]*>', '', content)  # Remove all tags except img
            content = re.sub(r'&nbsp;', ' ', content)
            content = re.sub(r'\s+', ' ', content.strip())
            
            full_option = f"({label}) {content}".strip()
            if len(full_option) > 3:
                options.append(full_option)
                print(f"DEBUG: Extracted paragraph option: '{full_option[:100]}...'")
        
        if options:
            return options
    
    # Fallback to original pattern matching
    pattern = r'(\([A-E]\))(.*?)(?=\([A-E]\)|$)'
    matches = re.findall(pattern, html, re.IGNORECASE | re.DOTALL)
    
    options = []
    for label, content in matches:
        # Clean up whitespace but preserve HTML tags (including images)
        content = re.sub(r'\s+', ' ', content.strip())
        content = re.sub(r'^\s*[-–—]\s*', '', content)  # Remove leading dashes
        content = re.sub(r'&nbsp;', ' ', content)  # Convert &nbsp; to spaces
        
        # Remove excess tags but keep images and important formatting
        content = re.sub(r'</?p[^>]*>', '', content)  # Remove paragraph tags
        content = re.sub(r'</?span[^>]*>', '', content)  # Remove span tags
        content = re.sub(r'<br\s*/?>', ' ', content)  # Convert breaks to spaces
        
        # Clean up multiple spaces
        content = re.sub(r'\s+', ' ', content).strip()
        
        # Combine label with content
        full_option = f"{label} {content}".strip()
        
        if len(full_option) > 3:  # Must have meaningful content beyond just "(A)"
            options.append(full_option)
            print(f"DEBUG: Extracted option: '{full_option[:100]}...'")
    
    return options


# JSON processing helper function
def parse_json_question(json_input):
    """Parse JSON structure and extract question content"""
    try:
        if isinstance(json_input, str):
            data = json.loads(json_input)
        else:
            data = json_input
        
        # Extract the question text from SCQ
        question_text = data.get('scq', {}).get('question', '')
        if not question_text:
            return None, "No question found in JSON structure"
        
        print(f"DEBUG: Extracted question from JSON: '{question_text[:200]}...'")
        return question_text, None
        
    except json.JSONDecodeError as e:
        return None, f"JSON parsing error: {e}"
    except Exception as e:
        return None, f"Error extracting question: {e}"