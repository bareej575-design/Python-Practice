from collections import Counter
from io import BytesIO
import json
import math
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zipfile import BadZipFile

from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from flask import Flask, render_template, request
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from werkzeug.exceptions import RequestEntityTooLarge


app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

ALLOWED_EXTENSIONS = {".docx", ".pdf", ".txt"}
MAX_SEARCH_PHRASES = 5
SEARCH_RESULTS_PER_PHRASE = 5
WIKIPEDIA_API_URL = "https://en.wikipedia.org/w/api.php"
WORD_PATTERN = re.compile(r"(?u)\b\w+\b")
IGNORED_MATCH_WORDS = {
    "a", "about", "after", "all", "also", "am", "an", "and", "any", "are",
    "as", "at", "be", "because", "been", "before", "between", "both", "but",
    "by", "can", "could", "did", "do", "does", "during", "each", "for",
    "from", "had", "has", "have", "he", "her", "here", "him", "his", "how",
    "i", "if", "in", "into", "is", "it", "its", "may", "me", "might", "more",
    "most", "my", "no", "not", "of", "on", "or", "our", "out", "over",
    "per", "she", "should", "so", "some", "such", "than", "that", "the",
    "their", "them", "then", "there", "these", "they", "this", "those",
    "through", "to", "under", "up", "us", "was", "we", "were", "what",
    "when", "where", "which", "who", "why", "will", "with", "would", "you",
    "your",
}


def extract_text(filename: str, content: bytes) -> str:
    """Extract plain text from a supported document without saving the upload."""
    extension = filename.replace("\\", "/").rsplit("/", 1)[-1].rsplit(".", 1)
    if len(extension) != 2:
        raise ValueError(f"{filename}: file must have a .docx, .pdf, or .txt extension.")

    file_extension = f".{extension[-1].lower()}"
    if file_extension not in ALLOWED_EXTENSIONS:
        raise ValueError(f"{filename}: only .docx, .pdf, and .txt files are supported.")

    if file_extension == ".txt":
        try:
            text = content.decode("utf-8-sig")
        except UnicodeDecodeError:
            try:
                text = content.decode("utf-16")
            except UnicodeDecodeError as exc:
                raise ValueError(f"{filename}: text file must use UTF-8 or UTF-16 encoding.") from exc
    elif file_extension == ".docx":
        try:
            document = Document(BytesIO(content))
        except (BadZipFile, PackageNotFoundError) as exc:
            raise ValueError(f"{filename}: this is not a readable Word document.") from exc
        text = "\n".join(paragraph.text for paragraph in document.paragraphs)
    else:
        try:
            reader = PdfReader(BytesIO(content))
            if reader.is_encrypted:
                raise ValueError(f"{filename}: password-protected PDFs are not supported.")
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
        except PdfReadError as exc:
            raise ValueError(f"{filename}: this is not a readable PDF.") from exc

    if not text.strip():
        raise ValueError(f"{filename}: no readable text was found. Scanned PDFs need OCR.")

    return text.strip()


def search_wikipedia(query: str) -> list[dict[str, str]]:
    """Search English Wikipedia and return matching article introductions."""
    parameters = {
        "action": "query",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": 0,
        "gsrlimit": SEARCH_RESULTS_PER_PHRASE,
        "prop": "extracts",
        "exintro": 1,
        "explaintext": 1,
        "exchars": 5000,
        "exlimit": "max",
        "format": "json",
        "formatversion": 2,
    }
    url = WIKIPEDIA_API_URL + "?" + urlencode(parameters)
    search_request = Request(
        url,
        headers={
            "User-Agent": (
                "PlagiarismChecker/1.0 "
                "(https://www.mediawiki.org/wiki/API:Etiquette)"
            )
        },
    )
    try:
        with urlopen(search_request, timeout=10) as response:
            payload = json.loads(response.read(2_000_000).decode("utf-8"))
    except (HTTPError, URLError, TimeoutError) as exc:
        raise ValueError(
            "Wikipedia search is temporarily unavailable. Please try again later."
        ) from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("Wikipedia returned an unreadable search response.") from exc

    if not isinstance(payload, dict):
        raise ValueError("Wikipedia returned an invalid search response.")
    if "error" in payload:
        raise ValueError("Wikipedia search could not be completed.")

    query_data = payload.get("query")
    if not isinstance(query_data, dict):
        raise ValueError("Wikipedia returned an invalid search response.")
    pages = query_data.get("pages", [])
    if not isinstance(pages, list):
        raise ValueError("Wikipedia returned an invalid search response.")

    results = []
    for page in pages:
        if not isinstance(page, dict) or not page.get("extract"):
            continue
        page_id = page.get("pageid")
        title = page.get("title")
        if page_id is None or not title:
            continue
        results.append(
            {
                "title": str(title),
                "url": f"https://en.wikipedia.org/?curid={page_id}",
                "excerpt": str(page["extract"]),
            }
        )
    return results


def _search_phrases(text: str) -> list[list[str]]:
    words = WORD_PATTERN.findall(text)
    if not words:
        raise ValueError("The uploaded document does not contain searchable text.")

    words_per_phrase = 12
    phrase_count = min(MAX_SEARCH_PHRASES, max(1, math.ceil(len(words) / words_per_phrase)))
    if phrase_count == 1:
        starts = [0]
    else:
        last_start = max(0, len(words) - words_per_phrase)
        starts = [
            round(index * last_start / (phrase_count - 1))
            for index in range(phrase_count)
        ]
    return [
        words[start : start + words_per_phrase]
        for start in starts
    ]


def compare_with_wikipedia(text: str) -> dict[str, object]:
    """Estimate sampled text overlap with English Wikipedia article introductions."""
    phrases = _search_phrases(text)
    total_words = 0
    overall_matched_words = 0
    sources: dict[str, dict[str, object]] = {}

    for phrase in phrases:
        searchable_words = [
            word.lower()
            for word in phrase
            if len(word) > 2 and word.lower() not in IGNORED_MATCH_WORDS
        ]
        if not searchable_words:
            continue
        total_words += len(searchable_words)
        phrase_counts = Counter(searchable_words)
        best_phrase_match = 0
        source_matches: dict[str, tuple[int, str, dict[str, str]]] = {}

        for result in search_wikipedia(" ".join(phrase)):
            snippet_words = [
                word.lower()
                for word in WORD_PATTERN.findall(result["excerpt"])
                if len(word) > 2 and word.lower() not in IGNORED_MATCH_WORDS
            ]
            overlap = sum((phrase_counts & Counter(snippet_words)).values())
            required_overlap = max(2, math.ceil(len(searchable_words) * 0.35))
            if overlap < required_overlap:
                continue

            best_phrase_match = max(best_phrase_match, overlap)
            previous = source_matches.get(result["url"])
            if previous is None or overlap > previous[0]:
                source_matches[result["url"]] = (overlap, result["excerpt"], result)

        overall_matched_words += best_phrase_match
        for url, (overlap, snippet, result) in source_matches.items():
            source = sources.setdefault(
                url,
                {
                    "title": result["title"],
                    "url": url,
                    "matched_words": 0,
                    "excerpt": snippet[:500],
                    "excerpt_overlap": 0,
                },
            )
            source["matched_words"] = int(source["matched_words"]) + overlap
            if overlap > int(source["excerpt_overlap"]):
                source["excerpt"] = snippet[:500]
                source["excerpt_overlap"] = overlap

    source_results = [
        {
            "title": source["title"],
            "url": source["url"],
            "similarity": round(int(source["matched_words"]) / total_words * 100, 1),
            "excerpt": source["excerpt"],
        }
        for source in sources.values()
        if total_words
    ]
    source_results.sort(key=lambda result: result["similarity"], reverse=True)
    return {
        "similarity": round(overall_matched_words / total_words * 100, 1) if total_words else 0.0,
        "sources": source_results[:10],
    }


@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    document_name = None
    result: dict[str, object] | None = None

    if request.method == "POST":
        uploaded_file = request.files.get("document")
        if uploaded_file is None or not uploaded_file.filename:
            error = "Please choose one document to check."
        else:
            try:
                document_name = uploaded_file.filename.replace("\\", "/").rsplit("/", 1)[-1]
                content = uploaded_file.read()
                if not content:
                    raise ValueError(f"{document_name}: the file is empty.")
                text = extract_text(document_name, content)
                result = compare_with_wikipedia(text)
            except ValueError as exc:
                error = str(exc)
                document_name = None

    return render_template(
        "index.html",
        error=error,
        document_name=document_name,
        result=result,
    )


@app.errorhandler(413)
def request_too_large(error: RequestEntityTooLarge):
    return (
        render_template(
            "index.html",
            error=f"Upload too large (HTTP {error.code}). Please keep it under 16 MB.",
            document_name=None,
            result=None,
        ),
        413,
    )


if __name__ == "__main__":
    app.run()
