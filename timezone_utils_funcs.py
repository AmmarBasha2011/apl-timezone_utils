"""مولّد تلقائياً — مكتبة timezone_utils لـ APL.

مكتبة timezone_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية timezone_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMEZONE_UTILS_FUNCS = {
    "تيميزون_وتيلس_تشويسيس_جلب_تشويسيس": "timezone_utils.choices.get_choices",
    "تيميزون_وتيلس_فورمس_وقت_زون_فيلد": "timezone_utils.forms.TimeZoneField",
    "تيميزون_وتيلس_فورمس_وقت_زون_فيلد_إلى_بيثون": "timezone_utils.forms.TimeZoneField.to_python",
    "تيميزون_وتيلس_فورمس_وقت_زون_فيلد_شغّل_فاليداتورس": "timezone_utils.forms.TimeZoneField.run_validators",
    "تيميزون_وتيلس_فيلدس_لينكيد_TZ_تاريخ_وقت_فيلد": "timezone_utils.fields.LinkedTZDateTimeField",
    "تيميزون_وتيلس_فيلدس_لينكيد_TZ_تاريخ_وقت_فيلد_إلى_بيثون": "timezone_utils.fields.LinkedTZDateTimeField.to_python",
    "تيميزون_وتيلس_فيلدس_لينكيد_TZ_تاريخ_وقت_فيلد_بر_ساف": "timezone_utils.fields.LinkedTZDateTimeField.pre_save",
    "تيميزون_وتيلس_فيلدس_لينكيد_TZ_تاريخ_وقت_فيلد_ديكونستروكت": "timezone_utils.fields.LinkedTZDateTimeField.deconstruct",
    "تيميزون_وتيلس_فيلدس_لينكيد_TZ_تاريخ_وقت_فيلد_فروم_دب_قيمة": "timezone_utils.fields.LinkedTZDateTimeField.from_db_value",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد": "timezone_utils.fields.TimeZoneField",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_إلى_بيثون": "timezone_utils.fields.TimeZoneField.to_python",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_تشيك": "timezone_utils.fields.TimeZoneField.check",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_جلب_بريب_قيمة": "timezone_utils.fields.TimeZoneField.get_prep_value",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_شغّل_فاليداتورس": "timezone_utils.fields.TimeZoneField.run_validators",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_فاليدات": "timezone_utils.fields.TimeZoneField.validate",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_فروم_دب_قيمة": "timezone_utils.fields.TimeZoneField.from_db_value",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_فورمفيلد": "timezone_utils.fields.TimeZoneField.formfield",
}

TIMEZONE_UTILS_CONSTS = {
    "تيميزون_وتيلس_فيرسيون": "timezone_utils.VERSION",
    "تيميزون_وتيلس_فيلدس_وقت_زون_فيلد_MIN_طول": "timezone_utils.fields.TimeZoneField.MIN_LENGTH",
}

IMPORT_MODULES = ['timezone_utils', 'timezone_utils.choices', 'timezone_utils.fields', 'timezone_utils.forms']
IMPORT_CHECK = r"(?<![\w.])(?:timezone_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMEZONE_UTILS_HELP = [
    "# timezone_utils - مكتبة timezone_utils للغة APL",
]

_TIMEZONE_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _timezone_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMEZONE_UTILS_CONSTS:
        return TIMEZONE_UTILS_CONSTS[word]
    if word in TIMEZONE_UTILS_FUNCS:
        return TIMEZONE_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMEZONE_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMEZONE_UTILS_TOKEN.sub(_timezone_utils_replace, text)
