"""مولّد تلقائياً — مكتبة whisper لـ APL.

مكتبة whisper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية whisper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHISPER_FUNCS = {
    "وهيسبير_إنشاء": "whisper.create",
    "وهيسبير_اجريجات": "whisper.aggregate",
    "وهيسبير_بارس_ريتينتيون_ديف": "whisper.parseRetentionDef",
    "وهيسبير_تيميستامب_نوت_كوفيريد": "whisper.TimestampNotCovered",
    "وهيسبير_جلب_ونيت_نص": "whisper.getUnitString",
    "وهيسبير_حدّث": "whisper.update",
    "وهيسبير_حدّث_كثير": "whisper.update_many",
    "وهيسبير_ديسابل_ديبوج": "whisper.disableDebug",
    "وهيسبير_ديف": "whisper.diff",
    "وهيسبير_ضبط_X_فيليس_عامل": "whisper.setXFilesFactor",
    "وهيسبير_ضبط_اجريجاتيون_ميثود": "whisper.setAggregationMethod",
    "وهيسبير_فاليدات_ارتشيف_قائمة": "whisper.validateArchiveList",
    "وهيسبير_فيتش": "whisper.fetch",
    "وهيسبير_كوروبت_وهيسبير_ملف": "whisper.CorruptWhisperFile",
    "وهيسبير_معلومات": "whisper.info",
    "وهيسبير_ملف_حدّث": "whisper.file_update",
    "وهيسبير_ملف_حدّث_كثير": "whisper.file_update_many",
    "وهيسبير_ملف_ديف": "whisper.file_diff",
    "وهيسبير_ملف_فيتش": "whisper.file_fetch",
    "وهيسبير_ملف_ميرج": "whisper.file_merge",
    "وهيسبير_ميرج": "whisper.merge",
    "وهيسبير_وهيسبير_استثناء": "whisper.WhisperException",
    "وهيسبير_ينابل_ديبوج": "whisper.enableDebug",
    "وهيسبير_ينفاليد_X_فيليس_عامل": "whisper.InvalidXFilesFactor",
    "وهيسبير_ينفاليد_اجريجاتيون_ميثود": "whisper.InvalidAggregationMethod",
    "وهيسبير_ينفاليد_كونفيجوراتيون": "whisper.InvalidConfiguration",
    "وهيسبير_ينفاليد_وقت_ينتيرفال": "whisper.InvalidTimeInterval",
}

WHISPER_CONSTS = {
    "وهيسبير_CACHE_هيديرس": "whisper.CACHE_HEADERS",
    "وهيسبير_CAN_LOCK": "whisper.CAN_LOCK",
    "وهيسبير_CAN_فادفيس": "whisper.CAN_FADVISE",
    "وهيسبير_CAN_فالوكات": "whisper.CAN_FALLOCATE",
    "وهيسبير_LOCK": "whisper.LOCK",
    "وهيسبير_POSIX_FADV_عشوائي": "whisper.POSIX_FADV_RANDOM",
    "وهيسبير_اوتوفلوش": "whisper.AUTOFLUSH",
    "وهيسبير_بوفيرينج": "whisper.BUFFERING",
    "وهيسبير_فادفيس_عشوائي": "whisper.FADVISE_RANDOM",
}

IMPORT_MODULES = ['whisper']
IMPORT_CHECK = r"(?<![\w.])(?:whisper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHISPER_HELP = [
    "# whisper - مكتبة whisper للغة APL",
]

_WHISPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whisper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHISPER_CONSTS:
        return WHISPER_CONSTS[word]
    if word in WHISPER_FUNCS:
        return WHISPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHISPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHISPER_TOKEN.sub(_whisper_replace, text)
