"""One-time migration: restructure advanced Pāḷi class grammar tables to move sentences and translations outside the table."""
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

def transform_advanced_file(file_path, dry_run=False, verify=False):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.splitlines()
    new_lines = []
    i = 0
    
    transformed_count = 0
    
    while i < len(lines):
        block = extract_table_block(lines, i)
        if block:
            transformed_lines = transform_advanced_table(block)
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

def transform_advanced_table(block):
    all_rows = block['header_rows'] + block['body_rows']
    col_count = block['column_count']
    
    items = []
    current_item = {
        'label': "",
        'sentence': "",
        'analysis_blocks': []
    }
    
    current_analysis = []
    
    # State machine
    # 0: seeking label/sentence
    # 1: seeking sentence (after label)
    # 2: collecting analysis or sentence lines
    state = 0
    
    for row in all_rows:
        if is_empty_row(row, col_count):
            continue
            
        cells = [c.strip() for c in row.strip('|').split('|')]
        content = cells[0]
        
        # Check for Label independently of column count heuristic
        # Heuristic for Label: starts with number or section ref anywhere in the row
        is_label = any(re.match(r'^(\(?\d+[\.\s\|]|\([A-Z]+\s+\d|[A-Z]+\s+\d+\.\d+)', c) for c in cells)
        
        if is_label:
            # New item starting
            if current_item['label'] or current_item['sentence'] or current_analysis:
                if current_analysis:
                    current_item['analysis_blocks'].append({'analysis': current_analysis, 'translation': ""})
                items.append(current_item)
            
            # Use full row content for label to preserve info in other cells
            full_label = " ".join(c for c in cells if c)
            current_item = {'label': full_label, 'sentence': "", 'analysis_blocks': []}
            
            current_analysis = []
            state = 1
        elif is_translation_row(row, col_count):
            # Could be Sentence, or Translation
            if state == 1 or (state == 0 and not current_item['sentence']):
                # First sentence row
                current_item['sentence'] = content
                state = 2
            elif state == 2:
                if not current_analysis:
                    # Still no analysis rows, so this is likely more sentence
                    current_item['sentence'] += "\n" + content
                else:
                    # We have analysis rows, so this is a translation
                    current_item['analysis_blocks'].append({
                        'analysis': current_analysis,
                        'translation': content
                    })
                    current_analysis = []
        else:
            # Analysis row (multiple cells filled)
            current_analysis.append(row)
            state = 2
            
    # Add last item
    if current_item['label'] or current_item['sentence'] or current_analysis:
        if current_analysis:
            current_item['analysis_blocks'].append({'analysis': current_analysis, 'translation': ""})
        items.append(current_item)
        
    # 4. Reconstruct
    output = []
    for item in items:
        if item['label']:
            output.append(clean_content(item['label']))
            output.append("")
            
        if item['sentence']:
            output.append(clean_content(item['sentence']))
            output.append("")
            
        for ab in item['analysis_blocks']:
            if ab['analysis']:
                # Use current table's column count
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
    parser = argparse.ArgumentParser(description='Transform advanced Pāli tables.')
    parser.add_argument('--dry-run', action='store_true', help='Preview changes without writing')
    parser.add_argument('--verify', action='store_true', help='Verify content preservation')
    parser.add_argument('files', nargs='*', help='Specific files to transform')
    
    args = parser.parse_args()
    
    target_dir = "docs/6-pali-class/advanced/"
    if args.files:
        files = [Path(f) for f in args.files]
    else:
        files = list(Path(target_dir).glob("*.md"))
        
    pr.yellow_title(f"Transforming Advanced Tables ({len(files)} files)")
    
    for file_path in files:
        count = transform_advanced_file(file_path, args.dry_run, args.verify)
        if args.dry_run:
            if not args.verify:
                pr.cyan_tmr(f"DRY RUN: {file_path} - {count} tables would be transformed")
        else:
            pr.yes(f"{file_path} - {count} tables transformed")

if __name__ == "__main__":
    main()
