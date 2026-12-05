"""مولّد تلقائياً — مكتبة pysequoia لـ APL.

مكتبة pysequoia للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysequoia، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSEQUOIA_FUNCS = {
    "بيسيكويا_بيسيكويا_ارمور": "pysequoia.pysequoia.armor",
    "بيسيكويا_بيسيكويا_ديكريبت": "pysequoia.pysequoia.decrypt",
    "بيسيكويا_بيسيكويا_ديكريبت_ملف": "pysequoia.pysequoia.decrypt_file",
    "بيسيكويا_بيسيكويا_سيجن": "pysequoia.pysequoia.sign",
    "بيسيكويا_بيسيكويا_سيجن_ملف": "pysequoia.pysequoia.sign_file",
    "بيسيكويا_بيسيكويا_فيريفي": "pysequoia.pysequoia.verify",
    "بيسيكويا_بيسيكويا_ينكريبت": "pysequoia.pysequoia.encrypt",
    "بيسيكويا_بيسيكويا_ينكريبت_ملف": "pysequoia.pysequoia.encrypt_file",
}

PYSEQUOIA_CONSTS = {
}

IMPORT_MODULES = ['pysequoia', 'pysequoia.pysequoia']
IMPORT_CHECK = r"(?<![\w.])(?:pysequoia)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSEQUOIA_HELP = [
    "# pysequoia - مكتبة pysequoia للغة APL",
]

_PYSEQUOIA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysequoia_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSEQUOIA_CONSTS:
        return PYSEQUOIA_CONSTS[word]
    if word in PYSEQUOIA_FUNCS:
        return PYSEQUOIA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSEQUOIA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSEQUOIA_TOKEN.sub(_pysequoia_replace, text)
