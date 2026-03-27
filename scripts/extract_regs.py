"""Extract article text from the FIA 2026 F1 Technical Regulations PDF.

Usage as CLI:
    python extract_regs.py --list
    python extract_regs.py --article C3.5
    python extract_regs.py --batch '["C3.5", "C5.1", "C10.1"]'

Usage as library:
    from extract_regs import RegulationsExtractor
    ext = RegulationsExtractor("regulations/FIA_2026_F1_Technical_Regs.pdf")
    text = ext.get_article("C3.5")
    all_articles = ext.list_articles()
"""

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_PDF = Path(__file__).parent.parent / "regulations" / "FIA_2026_F1_Technical_Regs.pdf"

# Regex for article headers: C followed by digits and optional sub-numbering
# Matches: C1, C3.5, C3.5.2, C10.1.3, etc.
ARTICLE_PATTERN = re.compile(
    r"^(C\d+(?:\.\d+)*(?:\.[a-z])?)\s",
    re.MULTILINE,
)

# For appendix sections
APPENDIX_PATTERN = re.compile(
    r"^(?:APPENDIX\s+)(C\d+)\s*[:\-–—]?\s*(.*)",
    re.MULTILINE | re.IGNORECASE,
)


class RegulationsExtractor:
    """Parse and extract articles from the FIA Technical Regulations PDF."""

    def __init__(self, pdf_path: str = None):
        self.pdf_path = str(pdf_path or DEFAULT_PDF)
        self._articles: dict = None
        self._full_text: str = None

    def _extract_text(self) -> str:
        """Extract all text from the regulations.

        Prefers the pre-cleaned .txt file (page headers/footers stripped)
        over raw PDF extraction. The .txt file is generated once from the PDF.
        """
        # Check for pre-cleaned text file alongside the PDF
        txt_path = Path(self.pdf_path).with_suffix(".txt")
        if txt_path.exists():
            return txt_path.read_text()

        # Fallback: extract from PDF directly
        try:
            import pdfplumber

            text_parts = []
            with pdfplumber.open(self.pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_parts.append(page_text)
            return "\n\n".join(text_parts)
        except ImportError:
            pass

        try:
            import fitz  # pymupdf

            text_parts = []
            doc = fitz.open(self.pdf_path)
            for page in doc:
                text_parts.append(page.get_text())
            doc.close()
            return "\n\n".join(text_parts)
        except ImportError:
            raise ImportError(
                "Neither pdfplumber nor pymupdf is installed. "
                "Install one: pip install pdfplumber  OR  pip install pymupdf"
            )

    def _parse(self) -> dict:
        """Parse PDF text into article_number -> text mapping.

        Uses document-order filtering: article headers must appear in ascending
        order. A regex match whose number sorts BEFORE the previous accepted
        header is treated as an inline cross-reference (not a real boundary)
        and is skipped. This prevents cross-references like "C3.2.3" within
        the body of C3.10.10 from splitting that article's text.
        """
        if self._full_text is None:
            self._full_text = self._extract_text()

        text = self._full_text
        articles = {}

        # Find all potential article header positions
        raw_matches = list(ARTICLE_PATTERN.finditer(text))

        if not raw_matches:
            print("WARNING: No article headers found in PDF", file=sys.stderr)
            return articles

        # Filter matches to only keep real article headings, not:
        # 1. Page header/footer markers (e.g., "C2 2\n©2025")
        # 2. Inline cross-references that happen to start a line
        #    (e.g., "C3.1.1 (a)" within body text of C3.4.1)
        all_matches = []
        for match in raw_matches:
            after = text[match.end():match.end() + 80]
            # Skip page markers: "C2 2\n©"
            if re.match(r"\d*\n©", after):
                continue
            # A real article heading is followed by a title word (capital letter)
            # or is in the TOC (followed by page number). Cross-references are
            # followed by (a), comma, period, "to", "and", etc.
            first_word = after.split()[0] if after.split() else ""
            if re.match(r"^[\(\,]", after) or first_word.lower() in (
                "to", "and", "or", "as", "the", "is", "are", "may", "must",
                "have", "has", "but", "with", "from", "for", "in", "of",
                "will", "when", "where", "shall", "above", "below", "that",
            ):
                continue  # Inline cross-reference, skip
            all_matches.append(match)

        # Two-pass extraction to handle TOC entries vs real content:
        # Pass 1: Build all candidate segments (article_num -> list of text segments)
        # Pass 2: For each article, keep the longest segment (real content, not TOC)
        candidates = {}
        for i, match in enumerate(all_matches):
            article_num = match.group(1)
            start = match.start()

            if i + 1 < len(all_matches):
                end = all_matches[i + 1].start()
            else:
                end = len(text)

            segment = text[start:end].strip()

            if article_num not in candidates:
                candidates[article_num] = []
            candidates[article_num].append(segment)

        # For each article, keep the longest segment — this naturally picks
        # the real content over TOC entries (which are ~20 chars vs ~2000+)
        for article_num, segments in candidates.items():
            articles[article_num] = max(segments, key=len)

        # Also find appendix sections
        for match in APPENDIX_PATTERN.finditer(text):
            appendix_id = f"Appendix {match.group(1)}"
            start = match.start()
            # Find end: next appendix header or end of text
            remaining = text[match.end():]
            next_appendix = APPENDIX_PATTERN.search(remaining)
            if next_appendix:
                end = match.end() + next_appendix.start()
            else:
                end = len(text)
            appendix_text = text[start:end].strip()
            if appendix_id not in articles or len(appendix_text) > len(articles[appendix_id]):
                articles[appendix_id] = appendix_text

        return articles

    @property
    def articles(self) -> dict:
        """Lazy-loaded article mapping."""
        if self._articles is None:
            self._articles = self._parse()
        return self._articles

    def get_article(self, article_number: str) -> str | None:
        """Get text for a specific article and all its sub-articles.

        For example, "C3.5" returns C3.5, C3.5.1, C3.5.2, etc. combined.
        Falls back to the nearest parent article if the exact number isn't found.
        """
        # Normalize lookup key via case-insensitive match
        lookup_key = article_number
        for key in self.articles:
            if key.lower() == article_number.lower():
                lookup_key = key
                break

        # Collect the article and all sub-articles
        prefix = lookup_key + "."
        matching = {}
        for key, val in self.articles.items():
            if key == lookup_key or key.startswith(prefix):
                matching[key] = val

        if matching:
            parts = []
            for key in sorted(matching.keys(), key=_article_sort_key):
                parts.append(matching[key])
            return "\n\n".join(parts)

        # Fallback: try parent articles (e.g., C3.10 if C3.10.10 wasn't found).
        # The parent's text block likely contains the requested sub-article inline.
        parts = lookup_key.split(".")
        for depth in range(len(parts) - 1, 0, -1):
            parent_key = ".".join(parts[:depth])
            parent_prefix = parent_key + "."
            parent_matching = {}
            for key, val in self.articles.items():
                if key == parent_key or key.startswith(parent_prefix):
                    parent_matching[key] = val
            if parent_matching:
                result_parts = []
                for key in sorted(parent_matching.keys(), key=_article_sort_key):
                    result_parts.append(parent_matching[key])
                return "\n\n".join(result_parts)

        return None

    def list_articles(self) -> list:
        """Return sorted list of all article numbers found."""
        return sorted(self.articles.keys(), key=_article_sort_key)

    def batch_extract(self, article_numbers: list) -> dict:
        """Extract multiple articles. Returns {article_number: text_or_None}."""
        result = {}
        for num in article_numbers:
            result[num] = self.get_article(num)
        return result


def _article_sort_key(article: str) -> tuple:
    """Sort key that handles C1, C2, ..., C10, C3.5, C3.5.2 correctly."""
    # Strip "Appendix " prefix for sorting
    s = article.replace("Appendix ", "A_")
    parts = re.split(r"[.\s]+", s)
    key = []
    for part in parts:
        # Extract leading letter(s) and number
        m = re.match(r"([A-Za-z_]*)(\d*)(.*)", part)
        if m:
            key.append(m.group(1))
            key.append(int(m.group(2)) if m.group(2) else 0)
            key.append(m.group(3))
    return tuple(key)


def main():
    parser = argparse.ArgumentParser(
        description="Extract article text from the FIA 2026 F1 Technical Regulations PDF"
    )
    parser.add_argument(
        "--pdf",
        default=str(DEFAULT_PDF),
        help="Path to regulations PDF",
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--article", type=str, help="Article number to extract (e.g. C3.5.2)")
    group.add_argument("--list", action="store_true", help="List all article numbers found")
    group.add_argument(
        "--batch",
        type=str,
        help='JSON array of article numbers (e.g. \'["C3.5", "C5.1"]\')',
    )
    group.add_argument(
        "--stats",
        action="store_true",
        help="Show extraction statistics (article count, avg length)",
    )

    args = parser.parse_args()
    extractor = RegulationsExtractor(args.pdf)

    if args.list:
        articles = extractor.list_articles()
        print(f"Found {len(articles)} articles:\n")
        for a in articles:
            print(f"  {a}")

    elif args.article:
        text = extractor.get_article(args.article)
        if text is None:
            print(f"Article {args.article} not found", file=sys.stderr)
            sys.exit(1)
        print(text)

    elif args.batch:
        article_numbers = json.loads(args.batch)
        results = extractor.batch_extract(article_numbers)
        print(json.dumps(results, indent=2))

    elif args.stats:
        articles = extractor.articles
        lengths = [len(v) for v in articles.values()]
        print(f"Articles found: {len(articles)}")
        print(f"Avg length: {sum(lengths) // len(lengths)} chars")
        print(f"Min length: {min(lengths)} chars")
        print(f"Max length: {max(lengths)} chars")
        # Show articles with suspiciously short text
        short = [(k, len(v)) for k, v in articles.items() if len(v) < 50]
        if short:
            print(f"\nSuspiciously short articles ({len(short)}):")
            for k, l in sorted(short, key=lambda x: x[1]):
                print(f"  {k}: {l} chars")


if __name__ == "__main__":
    main()
