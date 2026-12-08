"""مولّد تلقائياً — مكتبة mnemo_memory لـ APL.

مكتبة mnemo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mnemo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MNEMO_MEMORY_FUNCS = {
    "منيمو_أنواع_إحصاءات": "mnemo.types.Stats",
    "منيمو_أنواع_ريكال_نتيجة": "mnemo.types.RecallResult",
    "منيمو_أنواع_ستور_نتيجة": "mnemo.types.StoreResult",
    "منيمو_أنواع_ميموري": "mnemo.types.Memory",
    "منيمو_أنواع_هيلث_ستاتوس": "mnemo.types.HealthStatus",
    "منيمو_كلينت_منيمو_خطأ": "mnemo.client.MnemoError",
    "منيمو_كلينت_منيمو_كلينت": "mnemo.client.MnemoClient",
    "منيمو_كلينت_منيمو_كلينت_أغلق": "mnemo.client.MnemoClient.close",
    "منيمو_كلينت_منيمو_كلينت_إحصاءات": "mnemo.client.MnemoClient.stats",
    "منيمو_كلينت_منيمو_كلينت_احذف": "mnemo.client.MnemoClient.delete",
    "منيمو_كلينت_منيمو_كلينت_ريكال": "mnemo.client.MnemoClient.recall",
    "منيمو_كلينت_منيمو_كلينت_ستور": "mnemo.client.MnemoClient.store",
    "منيمو_كلينت_منيمو_كلينت_هيلث": "mnemo.client.MnemoClient.health",
}

MNEMO_MEMORY_CONSTS = {
}

IMPORT_MODULES = ['mnemo', 'mnemo.client', 'mnemo.types']
IMPORT_CHECK = r"(?<![\w.])(?:mnemo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MNEMO_MEMORY_HELP = [
    "# mnemo_memory - مكتبة mnemo للغة APL",
]

_MNEMO_MEMORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mnemo_memory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MNEMO_MEMORY_CONSTS:
        return MNEMO_MEMORY_CONSTS[word]
    if word in MNEMO_MEMORY_FUNCS:
        return MNEMO_MEMORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MNEMO_MEMORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MNEMO_MEMORY_TOKEN.sub(_mnemo_memory_replace, text)
