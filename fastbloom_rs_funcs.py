"""مولّد تلقائياً — مكتبة fastbloom_rs لـ APL.

مكتبة fastbloom_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastbloom_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTBLOOM_RS_FUNCS = {
    "فاستبلوم_رس_صفّي_بلوم_صفّي": "fastbloom_rs.filter.BloomFilter",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف": "fastbloom_rs.filter.BloomFilter.add",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف_بايتات": "fastbloom_rs.filter.BloomFilter.add_bytes",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف_بايتات_باتش": "fastbloom_rs.filter.BloomFilter.add_bytes_batch",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف_صحيح": "fastbloom_rs.filter.BloomFilter.add_int",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف_صحيح_باتش": "fastbloom_rs.filter.BloomFilter.add_int_batch",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف_نص": "fastbloom_rs.filter.BloomFilter.add_str",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف_نص_باتش": "fastbloom_rs.filter.BloomFilter.add_str_batch",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_أضف_يف_نوت_يحتوي": "fastbloom_rs.filter.BloomFilter.add_if_not_contains",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_إعداد": "fastbloom_rs.filter.BloomFilter.config",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_اتحاد": "fastbloom_rs.filter.BloomFilter.union",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_امسح": "fastbloom_rs.filter.BloomFilter.clear",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_جلب_بايتات": "fastbloom_rs.filter.BloomFilter.get_bytes",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_جلب_صحيح_اري": "fastbloom_rs.filter.BloomFilter.get_int_array",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_جلب_هاش_ينديسيس": "fastbloom_rs.filter.BloomFilter.get_hash_indices",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_ساف_إلى_ملف": "fastbloom_rs.filter.BloomFilter.save_to_file",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_ساف_إلى_ملف_ويث_هاشيس": "fastbloom_rs.filter.BloomFilter.save_to_file_with_hashes",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_فروم_بايتات": "fastbloom_rs.filter.BloomFilter.from_bytes",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_فروم_صحيح_اري": "fastbloom_rs.filter.BloomFilter.from_int_array",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_فروم_ملف": "fastbloom_rs.filter.BloomFilter.from_file",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_فروم_ملف_ويث_هاشيس": "fastbloom_rs.filter.BloomFilter.from_file_with_hashes",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_هاشيس": "fastbloom_rs.filter.BloomFilter.hashes",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_هل_يمبتي": "fastbloom_rs.filter.BloomFilter.is_empty",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي": "fastbloom_rs.filter.BloomFilter.contains",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي_بايتات": "fastbloom_rs.filter.BloomFilter.contains_bytes",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي_بايتات_باتش": "fastbloom_rs.filter.BloomFilter.contains_bytes_batch",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي_صحيح": "fastbloom_rs.filter.BloomFilter.contains_int",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي_صحيح_باتش": "fastbloom_rs.filter.BloomFilter.contains_int_batch",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي_نص": "fastbloom_rs.filter.BloomFilter.contains_str",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي_نص_باتش": "fastbloom_rs.filter.BloomFilter.contains_str_batch",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يحتوي_هاش_ينديسيس": "fastbloom_rs.filter.BloomFilter.contains_hash_indices",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_يستيمات_ضبط_كارديناليتي": "fastbloom_rs.filter.BloomFilter.estimate_set_cardinality",
    "فاستبلوم_رس_صفّي_بلوم_صفّي_ينتيرسيكت": "fastbloom_rs.filter.BloomFilter.intersect",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير": "fastbloom_rs.filter.FilterBuilder",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير_بويلد_بلوم_صفّي": "fastbloom_rs.filter.FilterBuilder.build_bloom_filter",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير_بويلد_كاونتينج_بلوم_صفّي": "fastbloom_rs.filter.FilterBuilder.build_counting_bloom_filter",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير_حجم": "fastbloom_rs.filter.FilterBuilder.size",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير_خطأ_بوسيتيف_بروبابيليتي": "fastbloom_rs.filter.FilterBuilder.false_positive_probability",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير_هاشيس": "fastbloom_rs.filter.FilterBuilder.hashes",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير_يكسبيكتيد_يليمينتس": "fastbloom_rs.filter.FilterBuilder.expected_elements",
    "فاستبلوم_رس_صفّي_صفّي_بويلدير_ينابل_كرر_أدرج": "fastbloom_rs.filter.FilterBuilder.enable_repeat_insert",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي": "fastbloom_rs.filter.CountingBloomFilter",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_أضف": "fastbloom_rs.filter.CountingBloomFilter.add",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_أضف_بايتات": "fastbloom_rs.filter.CountingBloomFilter.add_bytes",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_أضف_بايتات_باتش": "fastbloom_rs.filter.CountingBloomFilter.add_bytes_batch",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_أضف_صحيح": "fastbloom_rs.filter.CountingBloomFilter.add_int",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_أضف_صحيح_باتش": "fastbloom_rs.filter.CountingBloomFilter.add_int_batch",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_أضف_نص": "fastbloom_rs.filter.CountingBloomFilter.add_str",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_أضف_نص_باتش": "fastbloom_rs.filter.CountingBloomFilter.add_str_batch",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_إعداد": "fastbloom_rs.filter.CountingBloomFilter.config",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_احذف": "fastbloom_rs.filter.CountingBloomFilter.remove",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_احذف_بايتات": "fastbloom_rs.filter.CountingBloomFilter.remove_bytes",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_احذف_صحيح": "fastbloom_rs.filter.CountingBloomFilter.remove_int",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_احذف_نص": "fastbloom_rs.filter.CountingBloomFilter.remove_str",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_امسح": "fastbloom_rs.filter.CountingBloomFilter.clear",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_جلب_بايتات": "fastbloom_rs.filter.CountingBloomFilter.get_bytes",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_جلب_صحيح_اري": "fastbloom_rs.filter.CountingBloomFilter.get_int_array",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_جلب_هاش_ينديسيس": "fastbloom_rs.filter.CountingBloomFilter.get_hash_indices",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_فروم_بايتات": "fastbloom_rs.filter.CountingBloomFilter.from_bytes",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_فروم_صحيح_اري": "fastbloom_rs.filter.CountingBloomFilter.from_int_array",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_كاونتير_عند": "fastbloom_rs.filter.CountingBloomFilter.counter_at",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_هاشيس": "fastbloom_rs.filter.CountingBloomFilter.hashes",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي": "fastbloom_rs.filter.CountingBloomFilter.contains",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي_بايتات": "fastbloom_rs.filter.CountingBloomFilter.contains_bytes",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي_بايتات_باتش": "fastbloom_rs.filter.CountingBloomFilter.contains_bytes_batch",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي_صحيح": "fastbloom_rs.filter.CountingBloomFilter.contains_int",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي_صحيح_باتش": "fastbloom_rs.filter.CountingBloomFilter.contains_int_batch",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي_نص": "fastbloom_rs.filter.CountingBloomFilter.contains_str",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي_نص_باتش": "fastbloom_rs.filter.CountingBloomFilter.contains_str_batch",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يحتوي_هاش_ينديسيس": "fastbloom_rs.filter.CountingBloomFilter.contains_hash_indices",
    "فاستبلوم_رس_صفّي_كاونتينج_بلوم_صفّي_يستيمات_عدد": "fastbloom_rs.filter.CountingBloomFilter.estimate_count",
}

FASTBLOOM_RS_CONSTS = {
}

IMPORT_MODULES = ['fastbloom_rs', 'fastbloom_rs.filter']
IMPORT_CHECK = r"(?<![\w.])(?:fastbloom_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTBLOOM_RS_HELP = [
    "# fastbloom_rs - مكتبة fastbloom_rs للغة APL",
]

_FASTBLOOM_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastbloom_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTBLOOM_RS_CONSTS:
        return FASTBLOOM_RS_CONSTS[word]
    if word in FASTBLOOM_RS_FUNCS:
        return FASTBLOOM_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTBLOOM_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTBLOOM_RS_TOKEN.sub(_fastbloom_rs_replace, text)
