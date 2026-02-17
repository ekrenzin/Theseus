"""
EPUB Extraction Utility
Extracts chapters from an EPUB file into individual markdown files.

Usage:
    python extract_epub.py <epub_path> <output_directory>

Dependencies:
    pip install ebooklib beautifulsoup4 markdownify
"""

import sys
import os
import re
import zipfile
from pathlib import Path

try:
    import ebooklib
    from ebooklib import epub
    from bs4 import BeautifulSoup
    from markdownify import markdownify as md
except ImportError:
    print("Missing dependencies. Install with:")
    print("  pip install ebooklib beautifulsoup4 markdownify")
    sys.exit(1)


def sanitize_filename(name: str) -> str:
    """Remove unsafe characters from a filename."""
    name = re.sub(r'[^\w\s\-]', '', name)
    name = re.sub(r'\s+', '-', name.strip())
    return name.lower()[:80]


def extract_metadata(book: epub.EpubBook) -> dict:
    """Pull standard metadata from the EPUB."""
    title = book.get_metadata('DC', 'title')
    author = book.get_metadata('DC', 'creator')
    language = book.get_metadata('DC', 'language')
    description = book.get_metadata('DC', 'description')
    publisher = book.get_metadata('DC', 'publisher')
    date = book.get_metadata('DC', 'date')

    return {
        'title': title[0][0] if title else 'Unknown Title',
        'author': author[0][0] if author else 'Unknown Author',
        'language': language[0][0] if language else 'Unknown',
        'description': description[0][0] if description else '',
        'publisher': publisher[0][0] if publisher else '',
        'date': date[0][0] if date else '',
    }


def html_to_markdown(html_content: str) -> str:
    """Convert HTML content to clean markdown."""
    soup = BeautifulSoup(html_content, 'html.parser')

    for tag in soup.find_all(['script', 'style', 'nav']):
        tag.decompose()

    text = md(str(soup), heading_style='ATX', strip=['img'])

    lines = text.split('\n')
    cleaned = []
    blank_count = 0
    for line in lines:
        if line.strip() == '':
            blank_count += 1
            if blank_count <= 2:
                cleaned.append('')
        else:
            blank_count = 0
            cleaned.append(line)

    return '\n'.join(cleaned).strip()


def detect_chapter_title(html_content: str, fallback_index: int) -> str:
    """Attempt to extract a chapter title from HTML content."""
    soup = BeautifulSoup(html_content, 'html.parser')

    for tag in ['h1', 'h2', 'h3']:
        heading = soup.find(tag)
        if heading and heading.get_text(strip=True):
            return heading.get_text(strip=True)

    return f"Chapter {fallback_index}"


def is_content_chapter(text: str) -> bool:
    """Heuristic: skip items that are too short to be real chapters."""
    stripped = text.strip()
    if len(stripped) < 200:
        return False
    word_count = len(stripped.split())
    if word_count < 50:
        return False
    return True


def extract_epub(epub_path: str, output_dir: str) -> None:
    """Main extraction routine."""
    epub_path = Path(epub_path).resolve()
    output_dir = Path(output_dir).resolve()

    if not epub_path.exists():
        print(f"Error: EPUB file not found: {epub_path}")
        sys.exit(1)

    if not zipfile.is_zipfile(epub_path):
        print(f"Error: File is not a valid EPUB/ZIP: {epub_path}")
        sys.exit(1)

    book = epub.read_epub(str(epub_path))
    meta = extract_metadata(book)

    chapters_dir = output_dir / 'raw-chapters'
    chapters_dir.mkdir(parents=True, exist_ok=True)

    meta_path = output_dir / 'metadata.md'
    with open(meta_path, 'w', encoding='utf-8') as f:
        f.write(f"# Book Metadata\n\n")
        f.write(f"- **Title**: {meta['title']}\n")
        f.write(f"- **Author**: {meta['author']}\n")
        f.write(f"- **Language**: {meta['language']}\n")
        f.write(f"- **Publisher**: {meta['publisher']}\n")
        f.write(f"- **Date**: {meta['date']}\n")
        if meta['description']:
            f.write(f"\n## Description\n\n{meta['description']}\n")

    print(f"Book: {meta['title']} by {meta['author']}")
    print(f"Output: {output_dir}")

    chapter_index = 0
    manifest = []

    spine_ids = [item_id for item_id, _ in book.spine]
    spine_items = []
    for item_id in spine_ids:
        item = book.get_item_with_id(item_id)
        if item and item.get_type() == ebooklib.ITEM_DOCUMENT:
            spine_items.append(item)

    if not spine_items:
        spine_items = list(book.get_items_of_type(ebooklib.ITEM_DOCUMENT))

    for item in spine_items:
        html_content = item.get_content().decode('utf-8', errors='replace')
        markdown_content = html_to_markdown(html_content)

        if not is_content_chapter(markdown_content):
            continue

        chapter_index += 1
        title = detect_chapter_title(html_content, chapter_index)
        safe_name = sanitize_filename(title)
        filename = f"ch{chapter_index:02d}-{safe_name}.md"

        chapter_path = chapters_dir / filename
        with open(chapter_path, 'w', encoding='utf-8') as f:
            f.write(f"# {title}\n\n")
            f.write(markdown_content)

        word_count = len(markdown_content.split())
        manifest.append({
            'index': chapter_index,
            'title': title,
            'filename': filename,
            'word_count': word_count,
        })
        print(f"  Extracted: {filename} ({word_count} words)")

    manifest_path = output_dir / 'chapter-manifest.md'
    with open(manifest_path, 'w', encoding='utf-8') as f:
        f.write(f"# Chapter Manifest: {meta['title']}\n\n")
        f.write(f"Total chapters extracted: {chapter_index}\n")
        total_words = sum(ch['word_count'] for ch in manifest)
        f.write(f"Total word count: {total_words:,}\n\n")
        f.write("| # | Title | File | Words |\n")
        f.write("|---|-------|------|-------|\n")
        for ch in manifest:
            f.write(f"| {ch['index']} | {ch['title']} | {ch['filename']} | {ch['word_count']:,} |\n")

    print(f"\nDone. {chapter_index} chapters extracted, {total_words:,} total words.")
    print(f"Manifest: {manifest_path}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python extract_epub.py <epub_path> <output_directory>")
        sys.exit(1)

    extract_epub(sys.argv[1], sys.argv[2])
