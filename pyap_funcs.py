"""مولّد تلقائياً — مكتبة pyap لـ APL.

مكتبة pyap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYAP_FUNCS = {
    "بياب_ابي_بارس": "pyap.api.parse",
    "بياب_ادريس_ادريس": "pyap.address.Address",
    "بياب_ادريس_ادريس_اس_قاموس": "pyap.address.Address.as_dict",
    "بياب_بارسير_ادريس_بارسير": "pyap.parser.AddressParser",
    "بياب_بارسير_ادريس_بارسير_بارس": "pyap.parser.AddressParser.parse",
    "بياب_باكاجيس_سيكس_أضف_موف": "pyap.packages.six.add_move",
    "بياب_باكاجيس_سيكس_أضف_ميتاكلاس": "pyap.packages.six.add_metaclass",
    "بياب_باكاجيس_سيكس_إنشاء_ونباوند_ميثود": "pyap.packages.six.create_unbound_method",
    "بياب_باكاجيس_سيكس_احذف_موف": "pyap.packages.six.remove_move",
    "بياب_باكاجيس_سيكس_اسيرت_ريجيكس": "pyap.packages.six.assertRegex",
    "بياب_باكاجيس_سيكس_اسيرت_ريسيس_ريجيكس": "pyap.packages.six.assertRaisesRegex",
    "بياب_باكاجيس_سيكس_اسيرت_عدد_يكوال": "pyap.packages.six.assertCountEqual",
    "بياب_باكاجيس_سيكس_ب": "pyap.packages.six.b",
    "بياب_باكاجيس_سيكس_بيثون_2_ونيكود_كومباتيبل": "pyap.packages.six.python_2_unicode_compatible",
    "بياب_باكاجيس_سيكس_جلب_ونباوند_فونكتيون": "pyap.packages.six.get_unbound_function",
    "بياب_باكاجيس_سيكس_ريريس": "pyap.packages.six.reraise",
    "بياب_باكاجيس_سيكس_ريس_فروم": "pyap.packages.six.raise_from",
    "بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب": "pyap.packages.six.Module_six_moves_urllib",
    "بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_بارس": "pyap.packages.six.Module_six_moves_urllib_parse",
    "بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_خطأ": "pyap.packages.six.Module_six_moves_urllib_error",
    "بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_روبوتبارسير": "pyap.packages.six.Module_six_moves_urllib_robotparser",
    "بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_ريسبونس": "pyap.packages.six.Module_six_moves_urllib_response",
    "بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_ريكويست": "pyap.packages.six.Module_six_moves_urllib_request",
    "بياب_باكاجيس_سيكس_موفيد_اتريبوت": "pyap.packages.six.MovedAttribute",
    "بياب_باكاجيس_سيكس_موفيد_مودول": "pyap.packages.six.MovedModule",
    "بياب_باكاجيس_سيكس_و": "pyap.packages.six.u",
    "بياب_باكاجيس_سيكس_ويث_ميتاكلاس": "pyap.packages.six.with_metaclass",
    "بياب_باكاجيس_سيكس_يتيرفالويس": "pyap.packages.six.itervalues",
    "بياب_باكاجيس_سيكس_يتيركيس": "pyap.packages.six.iterkeys",
    "بياب_باكاجيس_سيكس_يتيرليستس": "pyap.packages.six.iterlists",
    "بياب_باكاجيس_سيكس_يتيريتيمس": "pyap.packages.six.iteritems",
    "بياب_ساورك_US_بيانات_ستريت_نوع_قائمة_إلى_ريجيكس": "pyap.source_US.data.street_type_list_to_regex",
    "بياب_وتيلس_طابق": "pyap.utils.match",
    "بياب_وتيلس_فيندال": "pyap.utils.findall",
    "بياب_وتيلس_فينديتير": "pyap.utils.finditer",
    "بياب_وتيلس_ونيكود_نص": "pyap.utils.unicode_str",
    "بياب_يكسيبتيونس_ادريس_بارسير_استثناء": "pyap.exceptions.AddressParserException",
    "بياب_يكسيبتيونس_كاونتري_ديتيكتيون_ميسينج": "pyap.exceptions.CountryDetectionMissing",
    "بياب_يكسيبتيونس_نو_كاونتري_سيليكتيد": "pyap.exceptions.NoCountrySelected",
}

PYAP_CONSTS = {
    "بياب_باكاجيس_سيكس_PY2": "pyap.packages.six.PY2",
    "بياب_باكاجيس_سيكس_PY3": "pyap.packages.six.PY3",
    "بياب_باكاجيس_سيكس_PY34": "pyap.packages.six.PY34",
    "بياب_باكاجيس_سيكس_أقصى_حجم": "pyap.packages.six.MAXSIZE",
    "بياب_وتيلس_افتراضي_FLAGS": "pyap.utils.DEFAULT_FLAGS",
}

IMPORT_MODULES = ['pyap', 'pyap.address', 'pyap.api', 'pyap.exceptions', 'pyap.packages.six', 'pyap.parser', 'pyap.source_US.data', 'pyap.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYAP_HELP = [
    "# pyap - مكتبة pyap للغة APL",
]

_PYAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYAP_CONSTS:
        return PYAP_CONSTS[word]
    if word in PYAP_FUNCS:
        return PYAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYAP_TOKEN.sub(_pyap_replace, text)
