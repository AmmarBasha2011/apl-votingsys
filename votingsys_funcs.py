"""مولّد تلقائياً — مكتبة votingsys لـ APL.

مكتبة votingsys للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية votingsys، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VOTINGSYS_FUNCS = {
    "فوتينجسيس_بيانات_اجريجاتيون_كومبوت_عدد_اجريجاتيد_داتافرام": "votingsys.data.aggregation.compute_count_aggregated_dataframe",
    "فوتينجسيس_بيانات_رانكينج_هل_فاليد_لينير_رانكينج": "votingsys.data.ranking.is_valid_linear_ranking",
    "فوتينجسيس_وتيلس_تيمينج_تيميبلوك": "votingsys.utils.timing.timeblock",
    "فوتينجسيس_وتيلس_داتافرام_احذف_زيرو_ويغت_روس": "votingsys.utils.dataframe.remove_zero_weight_rows",
    "فوتينجسيس_وتيلس_داتافرام_تشيك_كولومن_ميسينج": "votingsys.utils.dataframe.check_column_missing",
    "فوتينجسيس_وتيلس_داتافرام_تشيك_كولومن_يكسيست": "votingsys.utils.dataframe.check_column_exist",
    "فوتينجسيس_وتيلس_داتافرام_قيمة_عدد": "votingsys.utils.dataframe.value_count",
    "فوتينجسيس_وتيلس_داتافرام_مجموع_ويغتس_حسب_جمّع": "votingsys.utils.dataframe.sum_weights_by_group",
    "فوتينجسيس_وتيلس_داتافرام_ويغتيد_قيمة_عدد": "votingsys.utils.dataframe.weighted_value_count",
    "فوتينجسيس_وتيلس_كاونتير_تشيك_نون_نيجاتيف_عدد": "votingsys.utils.counter.check_non_negative_count",
    "فوتينجسيس_وتيلس_كاونتير_تشيك_نون_يمبتي_عدد": "votingsys.utils.counter.check_non_empty_count",
    "فوتينجسيس_وتيلس_مابينج_جد_أقصى_ين_مابينج": "votingsys.utils.mapping.find_max_in_mapping",
}

VOTINGSYS_CONSTS = {
    "فوتينجسيس_وتيلس_تيمينج_TYPE_تشيكينج": "votingsys.utils.timing.TYPE_CHECKING",
    "فوتينجسيس_وتيلس_كاونتير_TYPE_تشيكينج": "votingsys.utils.counter.TYPE_CHECKING",
    "فوتينجسيس_وتيلس_مابينج_TYPE_تشيكينج": "votingsys.utils.mapping.TYPE_CHECKING",
}

IMPORT_MODULES = ['votingsys', 'votingsys.data.aggregation', 'votingsys.data.ranking', 'votingsys.utils.counter', 'votingsys.utils.dataframe', 'votingsys.utils.mapping', 'votingsys.utils.timing']
IMPORT_CHECK = r"(?<![\w.])(?:votingsys)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VOTINGSYS_HELP = [
    "# votingsys - مكتبة votingsys للغة APL",
]

_VOTINGSYS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _votingsys_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VOTINGSYS_CONSTS:
        return VOTINGSYS_CONSTS[word]
    if word in VOTINGSYS_FUNCS:
        return VOTINGSYS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VOTINGSYS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VOTINGSYS_TOKEN.sub(_votingsys_replace, text)
