"""مولّد تلقائياً — مكتبة bleach لـ APL.

مكتبة bleach للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bleach، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLEACH_FUNCS = {
    "بليتش_سانيتيزير_اتريبوت_صفّي_فاكتوري": "bleach.sanitizer.attribute_filter_factory",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي": "bleach.sanitizer.BleachSanitizerFilter",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_الو_توكين": "bleach.sanitizer.BleachSanitizerFilter.allow_token",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_ديسالويد_توكين": "bleach.sanitizer.BleachSanitizerFilter.disallowed_token",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_تدفق": "bleach.sanitizer.BleachSanitizerFilter.sanitize_stream",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_تشاراكتيرس": "bleach.sanitizer.BleachSanitizerFilter.sanitize_characters",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_توكين": "bleach.sanitizer.BleachSanitizerFilter.sanitize_token",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_وري_قيمة": "bleach.sanitizer.BleachSanitizerFilter.sanitize_uri_value",
    "بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_ميرج_تشاراكتيرس": "bleach.sanitizer.BleachSanitizerFilter.merge_characters",
    "بليتش_سانيتيزير_كلينير": "bleach.sanitizer.Cleaner",
    "بليتش_سانيتيزير_كلينير_كلين": "bleach.sanitizer.Cleaner.clean",
    "بليتش_سانيتيزير_نو_كس_سانيتيزير_وارنينج": "bleach.sanitizer.NoCssSanitizerWarning",
    "بليتش_كالباكس_تارجيت_بلانك": "bleach.callbacks.target_blank",
    "بليتش_كالباكس_نوفولو": "bleach.callbacks.nofollow",
    "بليتش_كس_سانيتيزير_CSS_سانيتيزير": "bleach.css_sanitizer.CSSSanitizer",
    "بليتش_كس_سانيتيزير_CSS_سانيتيزير_سانيتيز_كس": "bleach.css_sanitizer.CSSSanitizer.sanitize_css",
    "بليتش_كلين": "bleach.clean",
    "بليتش_لينكيفي": "bleach.linkify",
    "بليتش_لينكيفير_بويلد_ورل_ري": "bleach.linkifier.build_url_re",
    "بليتش_لينكيفير_بويلد_يميل_ري": "bleach.linkifier.build_email_re",
    "بليتش_لينكيفير_لينكير": "bleach.linkifier.Linker",
    "بليتش_لينكيفير_لينكير_لينكيفي": "bleach.linkifier.Linker.linkify",
    "بليتش_لينكيفير_لينكيفي_صفّي": "bleach.linkifier.LinkifyFilter",
    "بليتش_لينكيفير_لينكيفي_صفّي_ابلي_كالباكس": "bleach.linkifier.LinkifyFilter.apply_callbacks",
    "بليتش_لينكيفير_لينكيفي_صفّي_ستريب_نون_ورل_بيتس": "bleach.linkifier.LinkifyFilter.strip_non_url_bits",
    "بليتش_لينكيفير_لينكيفي_صفّي_هاندل_ا_تاج": "bleach.linkifier.LinkifyFilter.handle_a_tag",
    "بليتش_لينكيفير_لينكيفي_صفّي_هاندل_لينكس": "bleach.linkifier.LinkifyFilter.handle_links",
    "بليتش_لينكيفير_لينكيفي_صفّي_هاندل_يميل_ادريسيس": "bleach.linkifier.LinkifyFilter.handle_email_addresses",
    "بليتش_لينكيفير_لينكيفي_صفّي_يكستراكت_تشاراكتير_بيانات": "bleach.linkifier.LinkifyFilter.extract_character_data",
    "بليتش_لينكيفير_لينكيفي_صفّي_يكستراكت_ينتيتيس": "bleach.linkifier.LinkifyFilter.extract_entities",
    "بليتش_هتمل_5_ليب_شيم_التالي_بوسيبل_ينتيتي": "bleach.html5lib_shim.next_possible_entity",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_بارسير": "bleach.html5lib_shim.BleachHTMLParser",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير": "bleach.html5lib_shim.BleachHTMLTokenizer",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير_استهلك_ينتيتي": "bleach.html5lib_shim.BleachHTMLTokenizer.consumeEntity",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير_تاج_افتح_حالة": "bleach.html5lib_shim.BleachHTMLTokenizer.tagOpenState",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير_يميت_كورينت_توكين": "bleach.html5lib_shim.BleachHTMLTokenizer.emitCurrentToken",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_سيرياليزير": "bleach.html5lib_shim.BleachHTMLSerializer",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_سيرياليزير_سيرياليز": "bleach.html5lib_shim.BleachHTMLSerializer.serialize",
    "بليتش_هتمل_5_ليب_شيم_بليتش_HTML_سيرياليزير_يسكاب_أساس_امب": "bleach.html5lib_shim.BleachHTMLSerializer.escape_base_amp",
    "بليتش_هتمل_5_ليب_شيم_طابق_ينتيتي": "bleach.html5lib_shim.match_entity",
    "بليتش_هتمل_5_ليب_شيم_كونفيرت_ينتيتي": "bleach.html5lib_shim.convert_entity",
    "بليتش_هتمل_5_ليب_شيم_كونفيرت_ينتيتيس": "bleach.html5lib_shim.convert_entities",
    "بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري": "bleach.html5lib_shim.InputStreamWithMemory",
    "بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_بدء_تاج": "bleach.html5lib_shim.InputStreamWithMemory.start_tag",
    "بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_تشارس_ونتيل": "bleach.html5lib_shim.InputStreamWithMemory.charsUntil",
    "بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_جلب_تاج": "bleach.html5lib_shim.InputStreamWithMemory.get_tag",
    "بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_حرف": "bleach.html5lib_shim.InputStreamWithMemory.char",
    "بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_ونجيت": "bleach.html5lib_shim.InputStreamWithMemory.unget",
}

BLEACH_CONSTS = {
    "بليتش_سانيتيزير_ينفيسيبل_تشاراكتيرس": "bleach.sanitizer.INVISIBLE_CHARACTERS",
    "بليتش_سانيتيزير_ينفيسيبل_ريبلاسيمينت_CHAR": "bleach.sanitizer.INVISIBLE_REPLACEMENT_CHAR",
    "بليتش_سيكس_شيم_PY3": "bleach.six_shim.PY3",
    "بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_END": "bleach.html5lib_shim.TAG_TOKEN_TYPE_END",
    "بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_START": "bleach.html5lib_shim.TAG_TOKEN_TYPE_START",
    "بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_بارسيرور": "bleach.html5lib_shim.TAG_TOKEN_TYPE_PARSEERROR",
    "بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_تشاراكتيرس": "bleach.html5lib_shim.TAG_TOKEN_TYPE_CHARACTERS",
}

IMPORT_MODULES = ['bleach', 'bleach.callbacks', 'bleach.css_sanitizer', 'bleach.html5lib_shim', 'bleach.linkifier', 'bleach.sanitizer', 'bleach.six_shim']
IMPORT_CHECK = r"(?<![\w.])(?:bleach)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLEACH_HELP = [
    "# bleach - مكتبة bleach للغة APL",
]

_BLEACH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bleach_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLEACH_CONSTS:
        return BLEACH_CONSTS[word]
    if word in BLEACH_FUNCS:
        return BLEACH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLEACH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLEACH_TOKEN.sub(_bleach_replace, text)
