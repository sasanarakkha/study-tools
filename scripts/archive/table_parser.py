"""Shared utility functions for extracting and inspecting Pāḷi grammar table blocks from Markdown source."""
import re

def extract_table_block(lines, start_index):
    """
    Finds a contiguous table block starting from start_index.
    Returns a dictionary with table components or None if not a table.
    """
    if start_index >= len(lines):
        return None
    
    if not lines[start_index].strip().startswith('|'):
        return None
    
    end_index = start_index
    while end_index < len(lines) and lines[end_index].strip().startswith('|'):
        end_index += 1
    
    table_lines = lines[start_index:end_index]
    
    if len(table_lines) < 2:
        return None
    
    # Identify divider row
    divider_index = -1
    for i, line in enumerate(table_lines):
        if re.match(r'^\|\s*:?---', line.strip()):
            divider_index = i
            break
    
    if divider_index == -1:
        return None
    
    header_rows = table_lines[:divider_index]
    divider_row = table_lines[divider_index]
    body_rows = table_lines[divider_index+1:]
    
    # Determine column count from divider
    column_count = divider_row.count('|') - 1
    
    return {
        'start_index': start_index,
        'end_index': end_index,
        'header_rows': header_rows,
        'divider_row': divider_row,
        'body_rows': body_rows,
        'column_count': column_count
    }

def rebuild_table_header(column_count):
    """Returns a uniform divider | --- | --- | ... |"""
    return '| ' + ' | '.join(['---'] * column_count) + ' |'

def rebuild_table(header_rows, body_rows, column_count=None):
    """Reconstructs table lines from components."""
    if column_count is None:
        # Try to infer from header or body
        if header_rows:
            column_count = header_rows[0].count('|') - 1
        elif body_rows:
            column_count = body_rows[0].count('|') - 1
        else:
            column_count = 4 # Default
            
    divider = rebuild_table_header(column_count)
    return header_rows + [divider] + body_rows

def is_empty_row(line, column_count=None):
    """Checks if a table row is empty (all cells whitespace)."""
    cells = [c.strip() for c in line.strip('|').split('|')]
    return all(not cell for cell in cells)

def get_cell_content(line, column_index):
    """Returns content of a specific cell in a table row."""
    cells = [c.strip() for c in line.strip('|').split('|')]
    if column_index < len(cells):
        return cells[column_index]
    return ""

def is_likely_pali(text):
    """Heuristic to check if text is likely Pāli (no English common words)."""
    # Very simple heuristic: if it has many common English words, it's not Pāli
    english_common = {'is', 'the', 'and', 'to', 'in', 'that', 'it', 'for', 'was', 'on', 'with'}
    words = set(re.sub(r'[^\w\s]', '', text.lower()).split())
    if words.intersection(english_common):
        return False
    # If it has many spaces, it's likely a sentence (Pāli or English)
    # If it's a single word, it's likely a Pāli word/compound
    return ' ' not in text.strip()

def is_translation_row(line, column_count=None):
    """
    Heuristic: translation row has content in first cell and 
    all other cells are empty.
    """
    cells = [c.strip() for c in line.strip('|').split('|')]
    if not cells:
        return False
    
    first_cell = cells[0]
    other_cells = cells[1:]
    
    if not first_cell:
        return False
    
    if any(cell for cell in other_cells):
        return False
        
    # If it's a single word without spaces, it's likely a Pāli compound header, not translation
    if ' ' not in first_cell and not is_empty_row(line):
        # Exception: very short translations? Unlikely to be single word without space
        return False

    return True
