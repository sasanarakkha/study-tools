"""Compare transformed Pāḷi grammar tables against a Git baseline to verify zero data loss."""
import os
import sys
import subprocess
import re
from pathlib import Path

# Add project root to path
sys.path.append(os.getcwd())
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

def get_original_content(file_path):
    try:
        result = subprocess.run(['git', 'show', f'HEAD:{file_path}'], 
                                capture_output=True, text=True, check=True, encoding='utf-8')
        return result.stdout
    except subprocess.CalledProcessError:
        return None

def verify_file(file_path):
    if not os.path.exists(file_path):
        return False, "File does not exist"
    
    with open(file_path, 'r', encoding='utf-8') as f:
        current_content = f.read()
    
    original_content = get_original_content(file_path)
    if original_content is None:
        return True, "Skipped (not in git)"
    
    old_words = get_all_words(original_content)
    new_words = get_all_words(current_content)
    
    if old_words == new_words:
        return True, f"{len(old_words)} words preserved"
    else:
        old_set = set(old_words)
        new_set = set(new_words)
        missing = old_set - new_set
        added = new_set - old_set
        
        msg = f"FAILED: {len(old_words)} vs {len(new_words)} words"
        if missing:
            msg += f"\n  Missing: {list(missing)[:10]}"
        if added:
            msg += f"\n  Added: {list(added)[:10]}"
        return False, msg

def main():
    target_dirs = [
        "docs/6-pali-class/advanced/",
        "docs/6-pali-class/sbs-per-analysis/",
        "docs/6-pali-class/suttas/"
    ]
    
    all_files = []
    for d in target_dirs:
        all_files.extend(list(Path(d).glob("*.md")))
    
    # Exclude pubbakicca if needed, but it should just fail if modified
    
    pr.yellow_title(f"Full Verification Across {len(all_files)} Files")
    
    failed_count = 0
    skipped_count = 0
    
    for file_path in all_files:
        # Normalize path for git show
        rel_path = os.path.relpath(file_path)
        success, msg = verify_file(rel_path)
        if success:
            if "Skipped" in msg:
                pr.cyan_tmr(f"SKIPPED: {rel_path} ({msg})")
                skipped_count += 1
            else:
                # pr.yes(f"✓ {rel_path}: {msg}")
                pass
        else:
            pr.no(f"✗ {rel_path}: {msg}")
            failed_count += 1
            
    if failed_count == 0:
        pr.yes(f"ALL {len(all_files) - skipped_count} TRACKED FILES VERIFIED. Zero data loss.")
    else:
        pr.red(f"VERIFICATION FAILED for {failed_count} files.")
        sys.exit(1)

if __name__ == "__main__":
    # Mock printer if tools/printer.py is not available or doesn't have methods
    # (Actually it is available according to session_context)
    main()
