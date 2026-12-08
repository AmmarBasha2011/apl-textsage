"""مولّد تلقائياً — مكتبة textsage لـ APL.

مكتبة textsage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textsage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTSAGE_FUNCS = {
    "تيكستساج_بانداس_وتيلس_ترانسفورم_داتافرام": "textsage.pandas_utils.transform_dataframe",
    "تيكستساج_سيتوب_ولاما_بول_موديل": "textsage.setup_ollama.pull_model",
    "تيكستساج_سيتوب_ولاما_هل_ولاما_ينستاليد": "textsage.setup_ollama.is_ollama_installed",
    "تيكستساج_سيتوب_ولاما_ينستال_ولاما": "textsage.setup_ollama.install_ollama",
    "تيكستساج_سيتوب_ولاما_ينسور_ولاما_سيتوب": "textsage.setup_ollama.ensure_ollama_setup",
    "تيكستساج_لم_وتيلس_اناليز_سينتيمينت": "textsage.llm_utils.analyze_sentiment",
    "تيكستساج_لم_وتيلس_سوماريز_نص": "textsage.llm_utils.summarize_text",
    "تيكستساج_لم_وتيلس_يكستراكت_مفتاح_فراسيس": "textsage.llm_utils.extract_key_phrases",
}

TEXTSAGE_CONSTS = {
    "تيكستساج_سيتوب_ولاما_ولاما_LINUX_ينستال_URL": "textsage.setup_ollama.OLLAMA_LINUX_INSTALL_URL",
    "تيكستساج_سيتوب_ولاما_ولاما_ينستال_URL": "textsage.setup_ollama.OLLAMA_INSTALL_URL",
}

IMPORT_MODULES = ['textsage', 'textsage.llm_utils', 'textsage.pandas_utils', 'textsage.setup_ollama']
IMPORT_CHECK = r"(?<![\w.])(?:textsage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTSAGE_HELP = [
    "# textsage - مكتبة textsage للغة APL",
]

_TEXTSAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textsage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTSAGE_CONSTS:
        return TEXTSAGE_CONSTS[word]
    if word in TEXTSAGE_FUNCS:
        return TEXTSAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTSAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTSAGE_TOKEN.sub(_textsage_replace, text)
