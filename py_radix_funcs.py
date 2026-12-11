"""مولّد تلقائياً — مكتبة py_radix لـ APL.

مكتبة radix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية radix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_RADIX_FUNCS = {
    "راديكس_راديكس": "radix.Radix",
    "راديكس_راديكس_راديكس": "radix.radix.Radix",
    "راديكس_راديكس_راديكس_أضف": "radix.radix.Radix.add",
    "راديكس_راديكس_راديكس_احذف": "radix.radix.Radix.delete",
    "راديكس_راديكس_راديكس_بريفيكس": "radix.radix.RadixPrefix",
    "راديكس_راديكس_راديكس_بريفيكسيس": "radix.radix.Radix.prefixes",
    "راديكس_راديكس_راديكس_تري": "radix.radix.RadixTree",
    "راديكس_راديكس_راديكس_تري_أضف": "radix.radix.RadixTree.add",
    "راديكس_راديكس_راديكس_تري_احذف": "radix.radix.RadixTree.remove",
    "راديكس_راديكس_راديكس_تري_سيرتش_بيست": "radix.radix.RadixTree.search_best",
    "راديكس_راديكس_راديكس_تري_سيرتش_كوفيريد": "radix.radix.RadixTree.search_covered",
    "راديكس_راديكس_راديكس_تري_سيرتش_ورست": "radix.radix.RadixTree.search_worst",
    "راديكس_راديكس_راديكس_تري_سيرتش_يكساكت": "radix.radix.RadixTree.search_exact",
    "راديكس_راديكس_راديكس_جلوي": "radix.radix.RadixGlue",
    "راديكس_راديكس_راديكس_سيرتش_بيست": "radix.radix.Radix.search_best",
    "راديكس_راديكس_راديكس_سيرتش_كوفيريد": "radix.radix.Radix.search_covered",
    "راديكس_راديكس_راديكس_سيرتش_كوفيرينج": "radix.radix.Radix.search_covering",
    "راديكس_راديكس_راديكس_سيرتش_ورست": "radix.radix.Radix.search_worst",
    "راديكس_راديكس_راديكس_سيرتش_يكساكت": "radix.radix.Radix.search_exact",
    "راديكس_راديكس_راديكس_نود": "radix.radix.RadixNode",
    "راديكس_راديكس_راديكس_نوديس": "radix.radix.Radix.nodes",
}

PY_RADIX_CONSTS = {
    "راديكس_راديكس_AF_INET": "radix.radix.AF_INET",
    "راديكس_راديكس_AF_INET6": "radix.radix.AF_INET6",
    "راديكس_راديكس_AI_نوميريتشوست": "radix.radix.AI_NUMERICHOST",
    "راديكس_راديكس_SOCK_RAW": "radix.radix.SOCK_RAW",
}

IMPORT_MODULES = ['radix', 'radix.radix']
IMPORT_CHECK = r"(?<![\w.])(?:radix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_RADIX_HELP = [
    "# py_radix - مكتبة radix للغة APL",
]

_PY_RADIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_radix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_RADIX_CONSTS:
        return PY_RADIX_CONSTS[word]
    if word in PY_RADIX_FUNCS:
        return PY_RADIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_RADIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_RADIX_TOKEN.sub(_py_radix_replace, text)
