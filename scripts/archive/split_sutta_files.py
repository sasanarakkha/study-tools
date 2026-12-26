# Splits large sutta compilation files into individual sutta pages.
import re
from pathlib import Path

from tools.printer import printer as pr


SUTTA_FILES = [
    Path("docs/6-pali-class/suttas/khandha-samyutta-sn-22.md"),
    Path("docs/6-pali-class/suttas/sacca-samyutta-sn-56.md"),
    Path("docs/6-pali-class/suttas/salayatana-samyutta-sn-35.md"),
]

FEEDBACK_URL = "https://docs.google.com/forms/d/1Z8Jjt0-E0HNX7ygABIzAcrChG23M3IOyoZGQ-EDRzXY/viewform?"


def extract_sutta_number(heading: str) -> str | None:
    match = re.match(r"^## SN (\d+)\.(\d+)\s+(.+)$", heading)
    if not match:
        return None
    return f"{match.group(1)}-{match.group(2)}"


def extract_sutta_title(heading: str) -> str | None:
    match = re.match(r"^## SN (\d+)\.(\d+)\s+(.+)$", heading)
    if not match:
        return None
    return f"SN {match.group(1)}.{match.group(2)} {match.group(3)}"


def parse_file(content: str) -> tuple[list[str], list[list[str]]]:
    lines = content.splitlines()
    sections: list[list[str]] = []
    current: list[str] = []
    preamble: list[str] = []
    in_sections = False
    for line in lines:
        if line.startswith("## "):
            in_sections = True
            if current:
                sections.append(current)
            current = [line]
        elif in_sections:
            current.append(line)
        else:
            preamble.append(line)
    if current:
        sections.append(current)
    return preamble, sections


def build_index_preamble(preamble: list[str], sections: list[list[str]], samyutta_num: str) -> str:
    output: list[str] = []
    
    pre_link_content = []
    post_link_content = []
    found_links = False
    finished_links = False
    
    for line in preamble:
        is_link = line.startswith("[") and "(#" in line
        
        if is_link:
            found_links = True
        elif not found_links:
            pre_link_content.append(line)
        elif found_links and not is_link and line.strip() != "":
            finished_links = True
            post_link_content.append(line)
        elif finished_links:
            post_link_content.append(line)

    output.extend(pre_link_content)
    
    for section in sections:
        heading = section[0]
        sutta_num = extract_sutta_number(heading)
        title = extract_sutta_title(heading)
        if not sutta_num or not title:
            continue
        output.append(f"[{title}](sn-{samyutta_num}/{sutta_num}.md)")
        output.append("")
    
    output.extend(post_link_content)
    return "\n".join(output).rstrip() + "\n"


def build_sutta_file(section: list[str], back_link: str, nav_links: str) -> str:
    heading = section[0]
    title = extract_sutta_title(heading)
    if title is None:
        title = heading[3:]
    return "\n".join([f"# {title}", "", back_link, "", *section, "", nav_links]).rstrip() + "\n"


def get_samyutta_title(path: Path) -> str:
    titles = {
        "khandha-samyutta-sn-22": "Khandha Saṃyutta (SN 22)",
        "sacca-samyutta-sn-56": "Sacca Saṃyutta (SN 56)",
        "salayatana-samyutta-sn-35": "Saḷāyatana Saṃyutta (SN 35)",
    }
    return titles.get(path.stem, path.stem.replace("-", " ").title())


def main() -> None:
    base_path = Path("docs/6-pali-class/suttas")
    for path in SUTTA_FILES:
        if not path.exists():
            pr.red(f"File not found: {path}")
            continue
            
        content = path.read_text(encoding="utf-8")
        preamble, sections = parse_file(content)
        samyutta_match = re.search(r"sn-(\d+)", path.stem)
        if samyutta_match is None:
            pr.red(f"Could not extract samyutta number from {path.name}")
            continue
        samyutta_num = samyutta_match.group(1)
        subfolder = base_path / f"sn-{samyutta_num}"
        subfolder.mkdir(parents=True, exist_ok=True)
        
        samyutta_title = get_samyutta_title(path)
        
        # Prepare metadata for all suttas in this file
        sutta_metadata = []
        for section in sections:
            sutta_num = extract_sutta_number(section[0])
            title = extract_sutta_title(section[0])
            if sutta_num and title:
                sutta_metadata.append({"num": sutta_num, "title": title, "section": section})

        for i, meta in enumerate(sutta_metadata):
            sutta_num = meta["num"]
            section = meta["section"]
            
            back_link = f"[← {samyutta_title}](../{path.name})"
            
            # Build navigation links: [← previous sutta](prev.md) | [index](../index.md) | [Feedback](URL) | [next sutta →](next.md)
            nav_parts = []
            
            if i > 0:
                prev_meta = sutta_metadata[i-1]
                nav_parts.append(f"[← {prev_meta['title']}]({prev_meta['num']}.md)")
            
            nav_parts.append(f"[index](../{path.name})")
            nav_parts.append(f"[Feedback]({FEEDBACK_URL})")
            
            if i < len(sutta_metadata) - 1:
                next_meta = sutta_metadata[i+1]
                nav_parts.append(f"[{next_meta['title']} →]({next_meta['num']}.md)")
            
            nav_links = " | ".join(nav_parts)
            
            (subfolder / f"{sutta_num}.md").write_text(build_sutta_file(section, back_link, nav_links), encoding="utf-8")
        
        path.write_text(build_index_preamble(preamble, sections, samyutta_num), encoding="utf-8")
        pr.green(f"Split {path.name} into {subfolder.name}")


if __name__ == "__main__":
    main()
