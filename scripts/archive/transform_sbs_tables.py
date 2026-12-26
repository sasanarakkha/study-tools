"""One-time migration: restructure SBS per-analysis grammar tables to move sentences and translations outside the table."""
import os
import sys
import argparse
import re
from pathlib import Path

# Add project root to path
sys.path.append(os.getcwd())

from scripts.table_parser import extract_table_block, is_translation_row, is_empty_row, get_cell_content, rebuild_table_header
from tools.printer import printer as pr

def get_all_words(content):
    # Remove all table pipes and dividers
    text = content.replace('|', ' ')
    # Remove markers like #
    text = text.replace('#', ' ')
    # Remove asterisks and underscores (formatting)
    text = text.replace('*', '').replace('_', '')
    # Remove HTML tags like <br>
    text = re.sub(r'<.*?>', ' ', text)
    # Split into words
    words = text.split()
    # Filter out dividers
    words = [w for w in words if not re.match(r'^-+$', w)]
    return sorted(words)

def transform_sbs_file(file_path, dry_run=False, verify=False):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.splitlines()
    new_lines = []
    i = 0
    
    transformed_count = 0
    
    while i < len(lines):
        block = extract_table_block(lines, i)
        if block:
            transformed_lines = transform_sbs_table(block)
            new_lines.extend(transformed_lines)
            i = block['end_index']
            transformed_count += 1
        else:
            new_lines.append(lines[i])
            i += 1
            
    new_content = '\n'.join(new_lines)
    
    if verify:
        old_words = get_all_words(content)
        new_words = get_all_words(new_content)
        if old_words == new_words:
            pr.yes(f"Verification passed for {file_path}: {len(old_words)} words preserved.")
        else:
            pr.no(f"Verification FAILED for {file_path}: {len(old_words)} vs {len(new_words)} words.")
            old_set = set(old_words)
            new_set = set(new_words)
            missing = old_set - new_set
            added = new_set - old_set
            if missing:
                pr.amber(f"Missing words: {list(missing)[:10]}")
            if added:
                pr.amber(f"Added words: {list(added)[:10]}")
            return 0
        
    if not dry_run:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
    else:
        print(new_content)
    
    return transformed_count

def clean_content(text):
    """Remove bolding and extra whitespace from extracted content."""
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'__(.*?)__', r'\1', text)
    text = text.replace('<br>', '\n')
    return text.strip()

def transform_sbs_table(block):
    # sbs pattern:
    # Row 0: Sentence (in header_rows)
    # Divider
    # Body rows: Analysis... then Translation (bold), then next Sentence...
    
    all_rows = block['header_rows'] + block['body_rows']
    
    # If header_rows is empty and divider is at the top, and all rows have analysis format,
    # we should check if this table even needs transformation.
    # An analysis row has content in multiple columns.
    has_sentence_or_translation = False
    for row in all_rows:
        if is_translation_row(row, block['column_count']):
            has_sentence_or_translation = True
            break
    
    if not has_sentence_or_translation:
        # If it's already just an analysis table, rebuild it with standard divider
        output = []
        output.extend(block['header_rows'])
        output.append(rebuild_table_header(block['column_count']))
        output.extend(block['body_rows'])
        return output

    items = []
    current_item = {
        'label': "",
        'sentence': "",
        'analysis_blocks': []
    }
    
    current_analysis = []
    
    # State machine
    # 0: seeking sentence
    # 1: collecting analysis
    state = 0
    
    for row in all_rows:
        if is_empty_row(row, block['column_count']):
            continue
            
        content = get_cell_content(row, 0)
        
        if is_translation_row(row, block['column_count']):
            # In SBS, bold usually means translation, non-bold usually means sentence
            # But sometimes sentence is bold too? Let's check.
            is_bold = "**" in row or "__" in row
            
            if not current_item['sentence']:
                # First row of item is the sentence
                current_item['sentence'] = content
                state = 1
            elif is_bold:
                # This is a translation
                current_item['analysis_blocks'].append({
                    'analysis': current_analysis,
                    'translation': content
                })
                current_analysis = []
                # After translation, we expect a new sentence or end of table
                state = 0
            elif state == 0:
                # We were seeking a new sentence
                if current_item['sentence']:
                    items.append(current_item)
                current_item = {'label': "", 'sentence': content, 'analysis_blocks': []}
                current_analysis = []
                state = 1
            else:
                # State 1 (collecting analysis), but it's a single-cell row and not bold
                # Likely more sentence lines if we just started, or a non-bold translation
                if not current_analysis:
                    current_item['sentence'] += "\n" + content
                else:
                    # Treat as non-bold translation
                    current_item['analysis_blocks'].append({
                        'analysis': current_analysis,
                        'translation': content
                    })
                    current_analysis = []
                    state = 0
        else:
            # Analysis row
            current_analysis.append(row)
            state = 1
            
    if current_item['sentence']:
        if current_analysis:
            current_item['analysis_blocks'].append({'analysis': current_analysis, 'translation': ""})
        items.append(current_item)
        
    output = []
    for item in items:
        if item['sentence']:
            output.append(clean_content(item['sentence']))
            output.append("")
            
        for ab in item['analysis_blocks']:
            if ab['analysis']:
                divider = rebuild_table_header(4)
                output.append(divider)
                for row in ab['analysis']:
                    cells = [c.strip() for c in row.strip('|').split('|')]
                    if len(cells) > 4:
                        cells = cells[:4]
                    while len(cells) < 4:
                        cells.append("")
                    output.append("| " + " | ".join(cells) + " |")
                output.append("")
                
            if ab['translation']:
                # Ensure translation is bold as per spec
                clean_trans = clean_content(ab['translation'])
                output.append(f"**{clean_trans}**")
                output.append("")
                
    return output

def main():
    parser = argparse.ArgumentParser(description='Transform SBS Pāli tables.')
    parser.add_argument('--dry-run', action='store_true', help='Preview changes without writing')
    parser.add_argument('--verify', action='store_true', help='Verify content preservation')
    parser.add_argument('files', nargs='*', help='Specific files to transform')
    
    args = parser.parse_args()
    
    target_dir = "docs/6-pali-class/sbs-per-analysis/"
    if args.files:
        files = [Path(f) for f in args.files]
    else:
        files = list(Path(target_dir).glob("*.md"))
        
    pr.yellow_title(f"Transforming SBS Tables ({len(files)} files)")
    
    for file_path in files:
        count = transform_sbs_file(file_path, args.dry_run, args.verify)
        if args.dry_run:
            pr.cyan_tmr(f"DRY RUN: {file_path} - {count} tables would be transformed")
        else:
            pr.yes(f"{file_path} - {count} tables transformed")

if __name__ == "__main__":
    main()
