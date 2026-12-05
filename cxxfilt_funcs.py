"""مولّد تلقائياً — مكتبة cxxfilt لـ APL.

مكتبة cxxfilt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cxxfilt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CXXFILT_FUNCS = {
    "كسكسفيلت_أساس_ديمانجلير": "cxxfilt.BaseDemangler",
    "كسكسفيلت_أساس_ديمانجلير_ديمانجل": "cxxfilt.BaseDemangler.demangle",
    "كسكسفيلت_أساس_ديمانجلير_ديمانجليب": "cxxfilt.BaseDemangler.demangleb",
    "كسكسفيلت_جد_أي_ليبراري": "cxxfilt.find_any_library",
    "كسكسفيلت_حرف_P": "cxxfilt.CharP",
    "كسكسفيلت_خطأ": "cxxfilt.Error",
    "كسكسفيلت_ديفيريد_خطأ_ديمانجلير": "cxxfilt.DeferedErrorDemangler",
    "كسكسفيلت_ديفيريد_خطأ_ديمانجلير_ديمانجليب": "cxxfilt.DeferedErrorDemangler.demangleb",
    "كسكسفيلت_ديمانجل": "cxxfilt.demangle",
    "كسكسفيلت_ديمانجليب": "cxxfilt.demangleb",
    "كسكسفيلت_ديمانجلير": "cxxfilt.Demangler",
    "كسكسفيلت_ديمانجلير_ديمانجليب": "cxxfilt.Demangler.demangleb",
    "كسكسفيلت_ليبراري_نوت_فاوند": "cxxfilt.LibraryNotFound",
    "كسكسفيلت_ينتيرنال_خطأ": "cxxfilt.InternalError",
    "كسكسفيلت_ينفاليد_اسم": "cxxfilt.InvalidName",
}

CXXFILT_CONSTS = {
}

IMPORT_MODULES = ['cxxfilt']
IMPORT_CHECK = r"(?<![\w.])(?:cxxfilt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CXXFILT_HELP = [
    "# cxxfilt - مكتبة cxxfilt للغة APL",
]

_CXXFILT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cxxfilt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CXXFILT_CONSTS:
        return CXXFILT_CONSTS[word]
    if word in CXXFILT_FUNCS:
        return CXXFILT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CXXFILT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CXXFILT_TOKEN.sub(_cxxfilt_replace, text)
