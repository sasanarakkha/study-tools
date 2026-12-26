"""One-time migration: restructure sutta grammar tables to move sentences and translations outside the table."""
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

def transform_sutta_file(file_path, dry_run=False, verify=False):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.splitlines()
    new_lines = []
    i = 0
    
    transformed_count = 0
    
    while i < len(lines):
        block = extract_table_block(lines, i)
        if block:
            transformed_lines = transform_sutta_table(block)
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

def transform_sutta_table(block):
    all_rows = block['header_rows'] + block['body_rows']
    col_count = block['column_count']
    
    # Check if this table needs transformation
    has_sentence_or_translation = False
    for row in all_rows:
        if is_translation_row(row, col_count):
            has_sentence_or_translation = True
            break
    
    if not has_sentence_or_translation:
        output = []
        output.extend(block['header_rows'])
        output.append(rebuild_table_header(col_count))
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
    state = 0
    just_had_translation = False
    
    for row in all_rows:
        if is_empty_row(row, col_count):
            continue
            
        content = get_cell_content(row, 0)
        
        if is_translation_row(row, col_count):
            if state == 0 or (not current_analysis and just_had_translation):
                if current_item['sentence'] or current_analysis or just_had_translation:
                    if current_analysis:
                        current_item['analysis_blocks'].append({'analysis': current_analysis, 'translation': ""})
                    items.append(current_item)
                    current_item = {'label': "", 'sentence': content, 'analysis_blocks': []}
                else:
                    current_item['sentence'] = content
                state = 1
                just_had_translation = False
            elif state == 1 and not current_analysis:
                current_item['sentence'] += "\n" + content
            else:
                current_item['analysis_blocks'].append({
                    'analysis': current_analysis,
                    'translation': content
                })
                current_analysis = []
                just_had_translation = True
        else:
            current_analysis.append(row)
            state = 1
            just_had_translation = False
            
    if current_item['sentence'] or current_analysis:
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
                divider = rebuild_table_header(col_count)
                output.append(divider)
                for row in ab['analysis']:
                    cells = [c.strip() for c in row.strip('|').split('|')]
                    if len(cells) > col_count:
                        cells = cells[:col_count]
                    while len(cells) < col_count:
                        cells.append("")
                    output.append("| " + " | ".join(cells) + " |")
                output.append("")
                
            if ab['translation']:
                clean_trans = clean_content(ab['translation'])
                output.append(f"**{clean_trans}**")
                output.append("")
                
    return output

def main():
    parser = argparse.ArgumentParser(description='Transform Sutta Pāli tables.')
    parser.add_argument('--dry-run', action='store_true', help='Preview changes without writing')
    parser.add_argument('--verify', action='store_true', help='Verify content preservation')
    parser.add_argument('files', nargs='*', help='Specific files to transform')
    
    args = parser.parse_args()
    
    target_dir = "docs/6-pali-class/suttas/"
    if args.files:
        files = [Path(f) for f in args.files]
    else:
        files = list(Path(target_dir).glob("*.md"))
        
    pr.yellow_title(f"Transforming Sutta Tables ({len(files)} files)")
    
    for file_path in files:
        count = transform_sutta_file(file_path, args.dry_run, args.verify)
        if args.dry_run:
            if not args.verify:
                pr.cyan_tmr(f"DRY RUN: {file_path} - {count} tables would be transformed")
        else:
            pr.yes(f"{file_path} - {count} tables transformed")

if __name__ == "__main__":
    main()
