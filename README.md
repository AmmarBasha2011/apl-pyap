Last updated: 2026-12-05

# مكتبة pyap للغة APL

مكتبة pyap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyap`.

## التثبيت

```
عمار مكتبة تحميل pyap
```

أو من داخل مشروعك:

```apl
استورد pyap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyap`، فلازم تكون متسطبة:

```
pip install pyap
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 39، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بياب_ابي_بارس` | `pyap.api.parse` | دالة |
| `بياب_ادريس_ادريس` | `pyap.address.Address` | دالة |
| `بياب_ادريس_ادريس_اس_قاموس` | `pyap.address.Address.as_dict` | دالة |
| `بياب_بارسير_ادريس_بارسير` | `pyap.parser.AddressParser` | دالة |
| `بياب_بارسير_ادريس_بارسير_بارس` | `pyap.parser.AddressParser.parse` | دالة |
| `بياب_باكاجيس_سيكس_أضف_موف` | `pyap.packages.six.add_move` | دالة |
| `بياب_باكاجيس_سيكس_أضف_ميتاكلاس` | `pyap.packages.six.add_metaclass` | دالة |
| `بياب_باكاجيس_سيكس_إنشاء_ونباوند_ميثود` | `pyap.packages.six.create_unbound_method` | دالة |
| `بياب_باكاجيس_سيكس_احذف_موف` | `pyap.packages.six.remove_move` | دالة |
| `بياب_باكاجيس_سيكس_اسيرت_ريجيكس` | `pyap.packages.six.assertRegex` | دالة |
| `بياب_باكاجيس_سيكس_اسيرت_ريسيس_ريجيكس` | `pyap.packages.six.assertRaisesRegex` | دالة |
| `بياب_باكاجيس_سيكس_اسيرت_عدد_يكوال` | `pyap.packages.six.assertCountEqual` | دالة |
| `بياب_باكاجيس_سيكس_ب` | `pyap.packages.six.b` | دالة |
| `بياب_باكاجيس_سيكس_بيثون_2_ونيكود_كومباتيبل` | `pyap.packages.six.python_2_unicode_compatible` | دالة |
| `بياب_باكاجيس_سيكس_جلب_ونباوند_فونكتيون` | `pyap.packages.six.get_unbound_function` | دالة |
| `بياب_باكاجيس_سيكس_ريريس` | `pyap.packages.six.reraise` | دالة |
| `بياب_باكاجيس_سيكس_ريس_فروم` | `pyap.packages.six.raise_from` | دالة |
| `بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب` | `pyap.packages.six.Module_six_moves_urllib` | دالة |
| `بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_بارس` | `pyap.packages.six.Module_six_moves_urllib_parse` | دالة |
| `بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_خطأ` | `pyap.packages.six.Module_six_moves_urllib_error` | دالة |
| `بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_روبوتبارسير` | `pyap.packages.six.Module_six_moves_urllib_robotparser` | دالة |
| `بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_ريسبونس` | `pyap.packages.six.Module_six_moves_urllib_response` | دالة |
| `بياب_باكاجيس_سيكس_مودول_سيكس_موفيس_ورليب_ريكويست` | `pyap.packages.six.Module_six_moves_urllib_request` | دالة |
| `بياب_باكاجيس_سيكس_موفيد_اتريبوت` | `pyap.packages.six.MovedAttribute` | دالة |
| `بياب_باكاجيس_سيكس_موفيد_مودول` | `pyap.packages.six.MovedModule` | دالة |
| `بياب_باكاجيس_سيكس_و` | `pyap.packages.six.u` | دالة |
| `بياب_باكاجيس_سيكس_ويث_ميتاكلاس` | `pyap.packages.six.with_metaclass` | دالة |
| `بياب_باكاجيس_سيكس_يتيرفالويس` | `pyap.packages.six.itervalues` | دالة |
| `بياب_باكاجيس_سيكس_يتيركيس` | `pyap.packages.six.iterkeys` | دالة |
| `بياب_باكاجيس_سيكس_يتيرليستس` | `pyap.packages.six.iterlists` | دالة |
| `بياب_باكاجيس_سيكس_يتيريتيمس` | `pyap.packages.six.iteritems` | دالة |
| `بياب_ساورك_US_بيانات_ستريت_نوع_قائمة_إلى_ريجيكس` | `pyap.source_US.data.street_type_list_to_regex` | دالة |
| `بياب_وتيلس_طابق` | `pyap.utils.match` | دالة |
| `بياب_وتيلس_فيندال` | `pyap.utils.findall` | دالة |
| `بياب_وتيلس_فينديتير` | `pyap.utils.finditer` | دالة |
| `بياب_وتيلس_ونيكود_نص` | `pyap.utils.unicode_str` | دالة |
| `بياب_يكسيبتيونس_ادريس_بارسير_استثناء` | `pyap.exceptions.AddressParserException` | دالة |
| `بياب_يكسيبتيونس_كاونتري_ديتيكتيون_ميسينج` | `pyap.exceptions.CountryDetectionMissing` | دالة |
| `بياب_يكسيبتيونس_نو_كاونتري_سيليكتيد` | `pyap.exceptions.NoCountrySelected` | دالة |
| `بياب_باكاجيس_سيكس_PY2` | `pyap.packages.six.PY2` | ثابت |
| `بياب_باكاجيس_سيكس_PY3` | `pyap.packages.six.PY3` | ثابت |
| `بياب_باكاجيس_سيكس_PY34` | `pyap.packages.six.PY34` | ثابت |
| `بياب_باكاجيس_سيكس_أقصى_حجم` | `pyap.packages.six.MAXSIZE` | ثابت |
| `بياب_وتيلس_افتراضي_FLAGS` | `pyap.utils.DEFAULT_FLAGS` | ثابت |
