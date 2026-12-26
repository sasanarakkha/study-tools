"""
Find external links in docs/ that do not match the allowed list.
"""

import os
import re

allowed_prefixes = [
    "https://digitalpalidictionary",
    "https://docs.google.com/forms/d/1Z8Jjt0-E0HNX7ygABIzAcrChG23M3IOyoZGQ-EDRzXY",
    "https://docs.google.com/forms/d/e/1FAIpQLSdG6zKDtlwibtrX-cbKVn4WmIs8miH4VnuJvb7f94plCDKJyA",
    "https://devamitta.github.io",
    "https://github.com/digitalpalidictionary",
]

def find_links(directory):
    # Regex to find URLs
    # Matches http or https followed by characters that are typically part of a URL
    url_regex = re.compile(r'https?://[^\s\)\>\]\"\'\`,]+')
    
    results = []
    
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.md'):
                path = os.path.join(root, file)
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        links = url_regex.findall(content)
                        for link in links:
                            # Strip common trailing punctuation in markdown/text
                            clean_link = link.rstrip('.)')
                            
                            is_allowed = False
                            for prefix in allowed_prefixes:
                                if clean_link.startswith(prefix):
                                    is_allowed = True
                                    break
                            
                            if not is_allowed:
                                results.append((path, clean_link))
                except Exception as e:
                    print(f"Error reading {path}: {e}")

    # Sort and remove duplicates for the same file
    unique_results = sorted(list(set(results)))
    
    for path, link in unique_results:
        print(f"{path}: {link}")

if __name__ == "__main__":
    find_links("docs")
