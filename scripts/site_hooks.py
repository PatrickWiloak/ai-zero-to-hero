"""MkDocs hooks: per-page search metadata for the published site.

Loaded through `hooks:` in mkdocs.yml. Site-only: it sets keys on `page.meta`
at build time and never writes to the markdown. Ported from the sibling
Zero to Hero site, now cloud-zero-to-hero (2026-09-28) and adapted to papers and
explainers.

Why this exists. Until 2026-09-30 every page shipped the same
`<meta name="description">` - the site-wide `site_description` - and a
`<title>` of "<full paper title> - Everything AI, Summarized", which search
results cut off long before the part people search for. Google treats a
repeated description as boilerplate and writes its own snippet. So:

- `description`: an explainer's `**In one line:**` pitch; for a paper, a lead
  naming it as a plain-language summary plus the first prose paragraph of its
  "Why This Matters" section. A frontmatter `description:` always wins.
- `seo_title`: the `<title>` text, rendered by the `htmltitle` override in
  `.github/site-overrides/main.html`. Papers become "<Short name> Paper Summary
  (<year>)" when the full title is too long for a result line.
- `jsonld`: schema.org BreadcrumbList for every page; WebSite on the home
  page; for papers, an Article that names the original work in `isBasedOn`.
- `robots`: noindex on the two authoring templates.
- Real dates: the sitemap's <lastmod> and the Article's `dateModified` are the
  day of the last commit that touched the page's source, not the build day
  (MkDocs' default, which told Google every page changed on every deploy). A
  shallow clone has no such history, so there both are left out.
- Outbound links to gitGood.dev and noblerworks.com get utm tags naming the
  page they sit on (`utm_links`).
- Certification guides (certifications/) have no three-line header, so their
  description is a lead naming the cert and the page ("AWS Certified AI
  Practitioner study notes: Amazon Bedrock") plus the page's first prose
  paragraph, and their title names the exam code. Cert names, codes and the
  page kinds come from certifications/certs.json via build_certs.py.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_cross_links import ALIASES  # noqa: E402  curated short names per slug
import build_certs  # noqa: E402  cert names and codes (import now: sys.path is restored after loading)

SITE_SHORT = "AI Zero to Hero"
DESC_MAX = 160
DESC_MIN = 50
NOINDEX = ("papers/_TEMPLATE.md", "explainers/_TEMPLATE.md")

# Search pruning (2026-12-02). After the 2026-10-21 move Google crawled the four
# Zero to Hero sites (~3,000 pages), showed them for three weeks, then from
# 2026-11-14 filed most as "Crawled - currently not indexed": a quality call,
# not a block. The per-exam template pages read nearly the same from exam to
# exam, so they, and the repo's own housekeeping pages, are noindexed
# ("noindex, follow": their links still count) and left out of the sitemap
# (.github/site-overrides/sitemap.xml). A template page that earned >= 25
# impressions stays indexed: .github/site/search-earned.txt. Same rule as the
# three sibling repos' .github/scripts/site_hooks.py (this site adds flashcards).
THIN_CERT_PAGES = ("fact-sheet.md", "practice-plan.md", "scenarios.md", "strategy.md", "flashcards.md")
REPO_PAGES = ("CHANGELOG.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "LICENSE", "NOTICE", "docs/")
_SITE_DIR = Path(__file__).resolve().parents[1] / ".github" / "site"
_EARNED: set[str] | None = None
# Exam landing pages link to the same exam's practice page on gitGood.dev
# (our practice app): .github/site/gitgood-practice.json, cert path -> URL,
# made 2026-12-02 by matching gitGood's cert registry on provider + slug.
# gitGood's cert pages link back here.
_GITGOOD: dict[str, str] | None = None


def _earned() -> set[str]:
    global _EARNED
    if _EARNED is None:
        f = _SITE_DIR / "search-earned.txt"
        lines = f.read_text(encoding="utf-8").splitlines() if f.is_file() else []
        _EARNED = {ln.strip() for ln in lines if ln.strip() and not ln.startswith("#")}
    return _EARNED


def _gitgood_url(cert_path: str) -> str:
    global _GITGOOD
    links = _GITGOOD
    if links is None:
        f = _SITE_DIR / "gitgood-practice.json"
        links = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}
        _GITGOOD = links
    return links.get(cert_path, "")


def search_hidden(src_uri: str, url: str, in_cert: bool) -> bool:
    """True when a page is kept out of the search index and the sitemap."""
    if src_uri.startswith(REPO_PAGES):
        return True
    return in_cert and src_uri.rsplit("/", 1)[-1] in THIN_CERT_PAGES and url not in _earned()


def gitgood_box(code: str, url: str) -> str:
    """The admonition an exam landing page gets under its H1."""
    return (
        f'!!! tip "Practise {code} questions"\n'
        f"    Ready to test yourself? Try the [{code} practice questions on gitGood.dev]({url}),"
        " our practice app, alongside this guide.\n"
    )


# One closing line about Nobler Works (who makes this site) on the few guides whose
# reader may want software built: .github/site/nobler-works.json, page -> question.
# Site only, so the markdown stays clean. Keep the list short.
def nobler_line(src: str) -> str:
    lines = json.loads((_SITE_DIR / "nobler-works.json").read_text(encoding="utf-8"))
    if missing := [p for p in lines if not (_SITE_DIR.parents[1] / p).is_file()]:
        raise RuntimeError(f"nobler-works.json names pages that do not exist: {missing}")
    if src not in lines:
        return ""
    return (
        f"\n\n---\n\n**{lines[src]}** Nobler Works makes this site and builds custom software."
        " [Tell us what you need](https://noblerworks.com/).\n"
    )


# Practice-question banks. In the markdown the options are plain "A. ..." lines and
# the answer sits in a bare <details>: GitHub copes, Python-Markdown runs the four
# options together and prints the answer's markdown raw. quiz_markdown() rewrites
# both at build time; assets/javascripts/study.js then makes them clickable.
BANK_PREFIX = "certifications/practice-questions/"
_OPTIONS_RE = re.compile(
    r"^A\. (?P<a>.+)\nB\. (?P<b>.+)\nC\. (?P<c>.+)\nD\. (?P<d>.+)\n\s*"
    r"<details>\s*<summary>Answer</summary>\s*\*\*Correct: (?P<ok>[A-D])\*\*",
    re.MULTILINE,
)
_BANK_CERT_RE = re.compile(r"\*\*Cert page:\*\*\s*\[[^\]]*\]\(\.\./([^)]+)/README\.md\)")
CERT_ROOT = Path(__file__).resolve().parents[1] / "certifications"
_BANKS: dict[str, tuple[str, int]] | None = None


def quiz_markdown(markdown: str, src: str) -> str:
    """Options as a lettered list and answers as rendered markdown."""

    def block(m: re.Match) -> str:
        items = "\n".join(f'<li markdown="span">{m.group(k).strip()}</li>' for k in "abcd")
        return (
            f'<ol class="quiz-options" type="A" data-answer="{m.group("ok")}" markdown="1">\n{items}\n</ol>\n\n'
            f'<details class="quiz-answer" markdown="1">\n<summary>Answer</summary>\n\n**Correct: {m.group("ok")}**'
        )

    out, done = _OPTIONS_RE.subn(block, markdown)
    asked = len(re.findall(r"^### Question ", markdown, re.MULTILINE))
    if done != asked:
        raise RuntimeError(f"{src}: {asked} questions but {done} in the quiz format (A-D lines, <details>, **Correct: X**)")
    return out


def _bank_for(cert_path: str) -> tuple[str, int]:
    """(bank file name, number of questions) for a cert, ("", 0) without one."""
    global _BANKS
    if _BANKS is None:
        _BANKS = {}
        for f in sorted((CERT_ROOT / "practice-questions").glob("*.md")):
            text = f.read_text(encoding="utf-8")
            if m := _BANK_CERT_RE.search(text):
                _BANKS[m.group(1)] = (f.name, len(re.findall(r"^### Question ", text, re.MULTILINE)))
    return _BANKS.get(cert_path, ("", 0))


def practice_box(cert_path: str, name: str) -> str:
    """Links from an exam landing page to this site's own quiz and flashcards."""
    up = "../" * (cert_path.count("/") + 1)
    bank, count = _bank_for(cert_path)
    links = [f"[Take the {count}-question {name} quiz]({up}practice-questions/{bank})"] if bank else []
    if (CERT_ROOT / cert_path / "flashcards.csv").is_file():
        links.append("[study the flashcards](flashcards.md)" if links else "[Study the flashcards](flashcards.md)")
    return f"**Test yourself here:** {' or '.join(links)}. Free, no signup.\n" if links else ""


# Guide pillars (see PILLARS in build_manifest.py) carry the explainer header,
# so their meta description comes from the same "In one line" pitch.
PILLAR_PREFIXES = ("learn/", "work/", "build/", "tools/", "safety/", "careers/")
CERT_PREFIX = "certifications/"
# Page kinds inside a cert guide: (description phrase, title suffix).
CERT_PAGES = {
    "README.md": ("study guide", "Study Guide"),
    "fact-sheet.md": ("exam fact sheet", "Exam Fact Sheet"),
    "strategy.md": ("exam strategy", "Exam Strategy"),
    "practice-plan.md": ("study plan", "Study Plan"),
    "scenarios.md": ("exam scenarios", "Exam Scenarios"),
    "flashcards.md": ("flashcards", "Flashcards"),
}
_CERTS: dict | None = None

# Labels for <title> on exams with no short code (certs.json `code`). The full
# names ran the notes titles to 110-156 characters; results show about 60.
CERT_SHORT = {
    "anthropic/claude-prompt-engineering-specialist": "Claude Prompt Engineering",
    "azure/genai": "Azure Generative AI",
    "databricks/genai-engineer-associate": "Databricks GenAI Associate",
    "databricks/ml-associate": "Databricks ML Associate",
    "databricks/ml-professional": "Databricks ML Professional",
    "gcp/genai": "Google Cloud GenAI",
    "gcp/generative-ai-leader": "Google GenAI Leader",
    "gcp/machine-learning-engineer": "Google PMLE",
    "github/copilot": "GitHub Copilot",
}
TITLE_MAX = 65
# Exam names some note headings repeat after a dash; the title adds its own label.
_H1_CERT_TAIL_RE = re.compile(
    r"\s+-\s+(?:GCP Professional Machine Learning Engineer|Databricks (?:GenAI Engineer Associate|ML Professional)"
    r"|[A-Z]{2,4}-[A-Z0-9]{3,5})$"
)


def notes_title(h1: str, label: str) -> str:
    """Search title of a cert notes page: topic first, then the exam label."""
    topic = re.sub(r"^\d{2}\s+(?:-\s+)?", "", h1)       # "03 - Tool Use" -> "Tool Use"
    topic = re.sub(r"\s*\(\d+(?:-\d+)?%\)$", "", topic)  # exam weight
    topic = _H1_CERT_TAIL_RE.sub("", topic)
    seo = f"{topic} - {label} Study Notes"
    if len(seo) > TITLE_MAX:
        seo = f"{topic} - {label} Notes"
    if len(seo) > TITLE_MAX:
        seo = re.sub(r"^(?:Domain|Section) \d+(?::| -) ", "", seo)
    return seo


def exam_title(name: str, suffix: str) -> str:
    """"<exam name> <suffix>", tightened only when it would be cut off."""
    seo = f"{name} {suffix}"
    if len(seo) > TITLE_MAX:
        seo = re.sub(r"^NVIDIA[- ]Certified (?:Associate|Professional) - ", "NVIDIA ", seo)
        seo = seo.replace(" - Self-Directed Study Track", "").replace(" (Self-Directed Track)", "").replace(" - ", " ")
    if len(seo) > TITLE_MAX + 5:
        seo = seo.replace(" Certified ", " ", 1)
    return seo


# Page source path -> date of the last commit that touched it.
_ROOT = Path(__file__).resolve().parents[1]
_DATES: dict[str, str] | None = None


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", "-c", "core.quotepath=off", *args], cwd=_ROOT, capture_output=True, text=True, check=True
    ).stdout


def last_changed(src_uri: str) -> str:
    """YYYY-MM-DD of the last commit to a page's source, or "" when unknown."""
    global _DATES
    if _DATES is None:
        _DATES = {}
        try:
            if _git("rev-parse", "--is-shallow-repository").strip() == "false":
                day = ""
                for line in _git("log", "--format=@%cs", "--name-only", "--no-renames").splitlines():
                    if line.startswith("@"):
                        day = line[1:]
                    elif line:
                        _DATES.setdefault(line, day)
        except (OSError, subprocess.CalledProcessError):
            _DATES = {}
        if not _DATES:
            print("site_hooks: no full git history - page dates left out")
    if src_uri == "README.md":  # the site's home page is staged over the repo README
        src_uri = ".github/site/home.md"
    elif src_uri.endswith("/flashcards.md"):  # rendered from the deck, not committed
        src_uri = src_uri[:-3] + ".csv"
    return _DATES.get(src_uri, "")


def _cert_for(src: str) -> dict | None:
    """The cert (name, code) a certifications/ page belongs to, or None."""
    global _CERTS
    if _CERTS is None:
        try:
            _CERTS = {c["path"]: {"name": c["name"], "code": c["code"], "path": c["path"]} for c in build_certs.load()["certs"]}
        except Exception:  # noqa: BLE001 - metadata is best effort, never fail the build
            _CERTS = {}
    rel = src[len(CERT_PREFIX):]
    for path, cert in _CERTS.items():
        if rel.startswith(path + "/"):
            return cert
    return None

_EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍←-⇿⌀-⏿]")
_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_HTML_RE = re.compile(r"<[^>]+>")
_ATTR_LIST_RE = re.compile(r"\{:?[^}]*\}")
_FENCE_RE = re.compile(r"^\s{0,3}(```+|~~~+)")
_NON_PROSE_START = ("#", "|", "- ", "* ", "+ ", ">", "<", "!", "---", "***", "___", "{")
_LABEL_LINE_RE = re.compile(r"^\*\*[^*]{1,60}(:\*\*|\*\*:)")
_NUMBERED_RE = re.compile(r"^\d+[.)]\s")
_ONE_LINE_RE = re.compile(r"^\*\*In one line:\*\*\s*(.+?)\s*$", re.MULTILINE)
_SHORT_RE = re.compile(r"\(([^()]{2,60})\)\s*$")

# Search-title names where neither the heading's "(Short)" nor the curated
# aliases give a clean one. Keyed by slug.
SEO_SHORT = {
    "37-mixture-of-experts": "Mixtral and Mixture of Experts",
    "72-flow-matching-sd3": "Flow Matching and Stable Diffusion 3",
    "75-grouped-query-attention": "Grouped-Query Attention",
    "81-emergent-abilities": "Emergent Abilities of LLMs",
    "82-sparse-autoencoders": "Sparse Autoencoders",
    "108-computing-machinery-and-intelligence": "Turing's Computing Machinery and Intelligence",
    "109-unreasonable-effectiveness-of-rnns": "The Unreasonable Effectiveness of RNNs",
    "146-deep-rl-from-human-preferences": "Deep RL from Human Preferences",
    "147-learning-to-summarize-from-human-feedback": "Learning to Summarize (RLHF)",
    "149-why-language-models-hallucinate": "Why Language Models Hallucinate",
    "151-circuit-tracing": "Circuit Tracing",
    "152-reasoning-models-dont-say-what-they-think": "Chain-of-Thought Faithfulness",
    "154-s1-simple-test-time-scaling": "s1 Test-Time Scaling",
}


def _plain(text: str) -> str:
    text = _IMAGE_RE.sub("", text)
    text = _LINK_RE.sub(r"\1", text)
    text = _HTML_RE.sub("", text)
    text = _ATTR_LIST_RE.sub("", text)
    text = _EMOJI_RE.sub("", text)
    text = re.sub(r"(\*\*|__|\*|`|~~)", "", text)
    # Attribute-safe: the template renders these inside content="...".
    text = text.replace('"', "'").replace("<", "").replace(">", "")
    return re.sub(r"\s+", " ", text).strip()


def _clip(text: str, limit: int = DESC_MAX) -> str:
    if len(text) <= limit:
        return text
    cut = text[: limit - 3].rsplit(" ", 1)[0].rstrip(",;:-(")
    return cut + "..."


def _blocks(markdown: str) -> list[list[str]]:
    """Blank-line separated blocks, code fences skipped, headings on their own."""
    blocks, cur, fence = [], [], None
    for line in markdown.splitlines():
        m = _FENCE_RE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            continue
        if m:
            fence = m.group(1)
            if cur:
                blocks.append(cur)
                cur = []
            continue
        if line.lstrip().startswith("#"):
            if cur:
                blocks.append(cur)
                cur = []
            blocks.append([line.rstrip()])
        elif line.strip():
            cur.append(line.rstrip())
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    return blocks


def _is_prose(block: list[str]) -> bool:
    first = block[0].lstrip()
    if first.startswith(_NON_PROSE_START) or _NUMBERED_RE.match(first):
        return False
    if all(_LABEL_LINE_RE.match(l.strip()) for l in block):
        return False
    return bool(re.search(r"[A-Za-z]{3,}", _plain(" ".join(block))))


def description_from_body(markdown: str) -> str:
    """The first real prose paragraph, preferring the one under "Why This ... Matters"."""
    blocks = _blocks(markdown)
    start = 0
    for i, b in enumerate(blocks):
        if re.match(r"^##\s+Why\b", b[0].strip()):
            start = i + 1
            break
    for block in blocks[start:start + 40]:
        if _is_prose(block):
            lines = []
            for line in block:
                l = line.lstrip()
                if lines and (l.startswith(_NON_PROSE_START) or _NUMBERED_RE.match(l)):
                    break
                lines.append(line)
            text = _plain(" ".join(lines))
            if len(text) >= DESC_MIN:
                return text
    return ""


def _title_text(title: str | None) -> str:
    return re.sub(r"^[^\w(]+\s*", "", _plain(title or ""))


def _kind(src: str) -> str:
    if src.startswith(CERT_PREFIX):
        return "cert"
    if src.startswith("papers/essays/"):
        return "essay"
    if src.startswith("papers/") and src.endswith("/summary.md"):
        return "paper"
    if src.startswith(("explainers/",) + PILLAR_PREFIXES) and not src.endswith(("_TEMPLATE.md", "README.md")):
        return "explainer"
    return ""


def _short_name(h1: str) -> str:
    m = _SHORT_RE.search(h1)
    return m.group(1).strip() if m else ""


def on_page_markdown(markdown, page, config, files, **kwargs):
    meta = page.meta
    src = page.file.src_uri
    kind = _kind(src)
    # sitemap.xml <lastmod>. The home page falls back to MkDocs' build date: the
    # sitemap step needs at least one dated page and fails when every one is blank.
    page.update_date = last_changed(src) or (page.update_date if page.is_homepage else "")
    h1m = re.search(r"^#\s+(.+?)\s*#*\s*$", markdown, re.MULTILINE)
    h1 = _title_text(h1m.group(1) if h1m else page.title)
    if not re.search(r"[A-Za-z]{3}", h1):
        h1 = _title_text(page.title)  # e.g. a template whose H1 is a placeholder
    if not re.search(r"[A-Za-z]{3}", h1):
        h1 = "Template"
    # "Adam: A Method... (Adam)" -> drop a trailing "(X)" that repeats the title.
    m = _SHORT_RE.search(h1)
    if m and m.group(1).lower() in h1[: m.start()].lower():
        h1 = h1[: m.start()].strip()
    short = _short_name(h1)
    slug = src.split("/")[-2] if src.count("/") >= 2 else ""
    if slug in SEO_SHORT:
        short = SEO_SHORT[slug]
    if not short and kind in ("paper", "essay"):
        head = h1.split(":")[0].strip()
        if ":" in h1 and len(head) <= 32:
            short = head
        elif ALIASES.get(slug):
            short = ALIASES[slug][0].rstrip(":. ")
    year = meta.get("year")
    cert = _cert_for(src) if kind == "cert" else None
    if cert and src == f"{CERT_PREFIX}{cert['path']}/README.md":
        # The exam-alerts box (partials/z2h-alerts.html) follows this exam.
        meta["z2h_cert"] = {"path": f"{CERT_PREFIX}{cert['path']}", "name": cert["name"]}
    fname = src.rsplit("/", 1)[-1]
    in_notes = "/notes/" in src

    if not meta.get("description") and not page.is_homepage:
        desc = ""
        if cert:
            phrase = f"study notes on {h1}" if in_notes else CERT_PAGES.get(fname, ("guide",))[0]
            body = description_from_body(markdown)
            lead = f"{cert['name']} {phrase}"
            desc = f"{lead}: {body}" if body else f"Free {lead}."
        if kind == "explainer":
            m = _ONE_LINE_RE.search(markdown)
            desc = _plain(m.group(1)) if m else ""
        if not desc:
            body = description_from_body(markdown)
            if kind in ("paper", "essay"):
                name = short or re.split(r"[:(]", h1)[0].strip()
                lead = f"{name} ({year}) explained in plain language" if year else f"{name} explained in plain language"
                desc = f"{lead}: {body}" if body else f"{lead}."
            else:
                desc = body
        if not desc and h1:
            desc = f"{h1} - from {config.site_name}."
        if desc:
            meta["description"] = _clip(desc)

    if src.startswith(NOINDEX) or search_hidden(src, page.file.url, cert is not None):
        meta["robots"] = "noindex, follow"

    if cert and src == f"{CERT_PREFIX}{cert['path']}/README.md" and h1m and (gg := _gitgood_url(cert["path"])):
        end = h1m.end()
        markdown = markdown[:end] + "\n\n" + gitgood_box(cert["code"] or cert["name"], gg) + markdown[end:]
    if cert and src == f"{CERT_PREFIX}{cert['path']}/README.md" and h1m:
        if box := practice_box(cert["path"], cert["code"] or cert["name"]):
            end = h1m.end()
            markdown = markdown[:end] + "\n\n" + box + markdown[end:]

    markdown += nobler_line(src)

    if src.startswith(BANK_PREFIX):
        markdown = quiz_markdown(markdown, src)
        m = _BANK_CERT_RE.search(markdown)
        if m and (gg := _gitgood_url(m.group(1))):
            markdown = markdown.rstrip() + (
                f"\n\n## More practice\n\nFinished this set? [Practise this exam on gitGood.dev]({gg}), our practice app.\n"
            )

    if page.is_homepage:
        meta["seo_title"] = f"{config.site_name}: Learn, Use and Build with AI - Free"
    elif cert and h1:
        short = cert["code"] if cert["code"] and len(cert["code"]) <= 14 else CERT_SHORT.get(cert["path"], cert["name"])
        if in_notes:
            seo = notes_title(h1, short)
        elif fname == "README.md":
            seo = exam_title(cert["name"], "Study Guide")
        else:
            seo = f"{short} {CERT_PAGES.get(fname, ('', h1))[1]}"
        meta["seo_title"] = f"{seo} | {SITE_SHORT}" if len(seo) <= 46 else seo
    elif h1:
        if kind in ("paper", "essay") and short and (len(h1) > 50 or slug in SEO_SHORT):
            label = "Essay Summary" if kind == "essay" else "Paper Summary"
            seo = f"{short} {label}" + (f" ({year})" if year else "")
        elif kind in ("paper", "essay"):
            seo = f"{h1} - Summary"
        elif src.startswith(f"{CERT_PREFIX}practice-questions/") and len(h1) > TITLE_MAX:
            seo = exam_title(re.sub(r"(?: -)? Practice Questions$", "", h1), "Practice Questions")
        else:
            seo = h1
        meta["seo_title"] = f"{seo} | {SITE_SHORT}" if len(seo) <= 46 else seo
    return markdown


def _section_url(section) -> str | None:
    for child in getattr(section, "children", None) or []:
        if getattr(child, "is_page", False) and getattr(child, "is_index", False):
            return child.canonical_url
    return None


def on_page_context(context, page, config, nav, **kwargs):
    site = config.site_url
    crumbs = [{"name": "Home", "item": site}]
    for section in reversed(page.ancestors):
        url = _section_url(section)
        if url and url != site:
            crumbs.append({"name": _title_text(section.title), "item": url})
    if not page.is_homepage and page.canonical_url not in {c["item"] for c in crumbs}:
        crumbs.append({"name": _title_text(page.title), "item": page.canonical_url})

    author = {"@type": "Person", "name": config.site_author, "url": "https://patricklukewilson.com"}
    publisher = {"@type": "Organization", "name": "Nobler Works", "url": "https://noblerworks.com/"}
    graph = []
    if len(crumbs) > 1:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, **c} for i, c in enumerate(crumbs)
            ],
        })
    if page.is_homepage:
        graph.append({
            "@type": "WebSite",
            "name": config.site_name,
            "alternateName": SITE_SHORT,
            "url": site,
            "description": config.site_description.strip(),
            "inLanguage": "en",
            "author": author,
            "publisher": publisher,
        })
    kind = _kind(page.file.src_uri)
    if kind:
        meta = page.meta
        article = {
            "@type": "Article",
            "headline": _title_text(page.title)[:110],
            "description": meta.get("description", ""),
            "url": page.canonical_url,
            "inLanguage": "en",
            "author": author,
            "publisher": publisher,
            "isAccessibleForFree": True,
            "license": "https://creativecommons.org/licenses/by/4.0/",
        }
        if page.update_date:
            article["dateModified"] = page.update_date
        if meta.get("tags"):
            article["keywords"] = ", ".join(meta["tags"])
        if kind in ("paper", "essay") and meta.get("url"):
            original = {
                "@type": "CreativeWork" if kind == "essay" else "ScholarlyArticle",
                "name": re.sub(r"\s*\([^()]*\)\s*$", "", _title_text(page.title)),
                "url": meta["url"],
            }
            if meta.get("authors"):
                original["author"] = meta["authors"][:300]
            if meta.get("year"):
                original["datePublished"] = str(meta["year"])
            article["isBasedOn"] = original
            article["about"] = original["name"]
        graph.append(article)
    if graph:
        doc = {"@context": "https://schema.org", "@graph": graph}
        # "</" inside a <script> would end it early.
        page.meta["jsonld"] = json.dumps(doc, ensure_ascii=False).replace("</", "<\\/")
    return context


# Outbound links to our own products (2026-12-26). Browsers send only the host as
# the referrer, so without these gitGood and Nobler Works cannot see which page
# sent a visitor. Applied to the rendered page, so the shared footer, family bar
# and alerts box are covered without editing files kept identical in four repos.
# Only links a reader clicks: JSON-LD URLs stay clean, and so do the sibling
# subdomains and the policy pages.
_OWN_LINK_RE = re.compile(
    r"""(<a\b[^>]*?\bhref=)(["']?)(https://(?:gitgood\.dev|noblerworks\.com)(?:/[^"'\s>?#]*)?)(?=["'\s>])"""
)


def utm_links(html: str, page_url: str) -> str:
    content = page_url.strip("/") or "home"

    def tag(m: re.Match) -> str:
        url = m.group(3)
        if url.rstrip("/").endswith("-policy"):
            return m.group(0)
        if url.count("/") == 2:
            url += "/"
        query = f"utm_source=ai-zero-to-hero&amp;utm_medium=site&amp;utm_campaign=zero-to-hero&amp;utm_content={content}"
        return f'{m.group(1)}"{url}?{query}"' if not m.group(2) else f"{m.group(1)}{m.group(2)}{url}?{query}"

    return _OWN_LINK_RE.sub(tag, html)


def on_post_page(output, page, config, **kwargs):
    return utm_links(output, page.url)


# Moved pages (2026-12-22). GitHub Pages has no server redirects, so each old URL gets a
# stub: a meta refresh plus a canonical link, noindexed (the pattern cloud-zero-to-hero's
# site_hooks.py MOVED uses for whole prefixes). These three notes were deleted when the
# NVIDIA guides were rewritten to the official blueprints (2026-11-07), and Google still
# showed them. Old page path -> new page path (+ optional #anchor), both without a slash.
MOVED_PAGES = {
    "certifications/nvidia/openusd-development-professional/notes/01-usd-fundamentals":
        "certifications/nvidia/openusd-development-professional/notes/05-data-modeling",
    "certifications/nvidia/openusd-development-professional/notes/02-scene-composition":
        "certifications/nvidia/openusd-development-professional/notes/01-composition",
    "certifications/nvidia/ai-networking-professional/notes/05-ufm":
        "certifications/nvidia/ai-networking-professional/notes/03-infiniband-networking"
        "#using-ufm-to-monitor-links-and-bandwidth",
}

_STUB = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
    '<link rel="canonical" href="{canonical}"><meta name="robots" content="noindex">'
    '<meta http-equiv="refresh" content="0; url={url}"></head>'
    '<body><p>This page moved to <a href="{url}">{url}</a>.</p></body></html>'
)


def redirect_stubs(site_dir: Path, site_url: str) -> list[Path]:
    """Write a stub index.html at each old path in MOVED_PAGES. Returns the stubs."""
    base = site_url.rstrip("/") + "/"
    written = []
    for old, new in MOVED_PAGES.items():
        page, _, anchor = new.partition("#")
        if not (site_dir / page / "index.html").is_file():
            raise RuntimeError(f"redirect target {page} was not built - update MOVED_PAGES in site_hooks.py")
        stub = site_dir / old / "index.html"
        if stub.exists():
            raise RuntimeError(f"{old} is a real page again - drop it from MOVED_PAGES")
        canonical = base + page + "/"
        url = canonical + (f"#{anchor}" if anchor else "")
        stub.parent.mkdir(parents=True, exist_ok=True)
        stub.write_text(_STUB.format(canonical=canonical, url=url), encoding="utf-8")
        written.append(stub)
    return written


def on_post_build(config, **kwargs):
    redirect_stubs(Path(config["site_dir"]), config["site_url"] or "/")
