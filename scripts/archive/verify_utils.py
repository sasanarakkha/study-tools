"""Shared utilities for counting content cells and translations in Pāḷi grammar table Markdown files."""
import re

def count_content(content):
    """
    Counts Pāli words (non-empty cells in 1st or 2nd col), 
    POS tags (2nd or 3rd col), and translations.
    This is a rough heuristic for verification.
    """
    # Remove table formatting to count "words"
    # Actually, let's just count total non-empty cells in table rows
    lines = content.splitlines()
    total_cells = 0
    translation_cells = 0
    bold_translations = 0
    
    for line in lines:
        if line.strip().startswith('|') and '---' not in line:
            cells = [c.strip() for c in line.strip('|').split('|')]
            non_empty = [c for c in cells if c]
            total_cells += len(non_empty)
            if len(non_empty) == 1:
                translation_cells += 1
        
        # Count bold blocks (translations outside tables)
        if re.match(r'^\*\*(.*?)\*\*$', line.strip()):
            bold_translations += 1
            
    return {
        'total_cells': total_cells,
        'translation_rows': translation_cells,
        'bold_translations': bold_translations
    }

def verify_transformation(old_content, new_content):
    old_stats = count_content(old_content)
    new_stats = count_content(new_content)
    
    # In new format, translation rows move from inside table (translation_rows)
    # to outside table (bold_translations).
    # So old_stats['translation_rows'] should roughly match new_stats['bold_translations']
    
    # Words in analysis rows should stay same.
    # But some cells might be normalized (empty cells removed or added)
    
    # A more robust way: extract all text content and compare sets of words?
    # No, that's too complex.
    
    # Let's just compare total non-translation text.
    return old_stats, new_stats
