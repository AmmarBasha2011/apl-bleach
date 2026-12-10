# مكتبة bleach للغة APL

مكتبة bleach للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bleach`.

## التثبيت

```
عمار مكتبة تحميل bleach
```

أو من داخل مشروعك:

```apl
استورد bleach
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bleach`، فلازم تكون متسطبة:

```
pip install bleach
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 48، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بليتش_سانيتيزير_اتريبوت_صفّي_فاكتوري` | `bleach.sanitizer.attribute_filter_factory` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي` | `bleach.sanitizer.BleachSanitizerFilter` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_الو_توكين` | `bleach.sanitizer.BleachSanitizerFilter.allow_token` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_ديسالويد_توكين` | `bleach.sanitizer.BleachSanitizerFilter.disallowed_token` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_تدفق` | `bleach.sanitizer.BleachSanitizerFilter.sanitize_stream` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_تشاراكتيرس` | `bleach.sanitizer.BleachSanitizerFilter.sanitize_characters` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_توكين` | `bleach.sanitizer.BleachSanitizerFilter.sanitize_token` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_سانيتيز_وري_قيمة` | `bleach.sanitizer.BleachSanitizerFilter.sanitize_uri_value` | دالة |
| `بليتش_سانيتيزير_بليتش_سانيتيزير_صفّي_ميرج_تشاراكتيرس` | `bleach.sanitizer.BleachSanitizerFilter.merge_characters` | دالة |
| `بليتش_سانيتيزير_كلينير` | `bleach.sanitizer.Cleaner` | دالة |
| `بليتش_سانيتيزير_كلينير_كلين` | `bleach.sanitizer.Cleaner.clean` | دالة |
| `بليتش_سانيتيزير_نو_كس_سانيتيزير_وارنينج` | `bleach.sanitizer.NoCssSanitizerWarning` | دالة |
| `بليتش_كالباكس_تارجيت_بلانك` | `bleach.callbacks.target_blank` | دالة |
| `بليتش_كالباكس_نوفولو` | `bleach.callbacks.nofollow` | دالة |
| `بليتش_كس_سانيتيزير_CSS_سانيتيزير` | `bleach.css_sanitizer.CSSSanitizer` | دالة |
| `بليتش_كس_سانيتيزير_CSS_سانيتيزير_سانيتيز_كس` | `bleach.css_sanitizer.CSSSanitizer.sanitize_css` | دالة |
| `بليتش_كلين` | `bleach.clean` | دالة |
| `بليتش_لينكيفي` | `bleach.linkify` | دالة |
| `بليتش_لينكيفير_بويلد_ورل_ري` | `bleach.linkifier.build_url_re` | دالة |
| `بليتش_لينكيفير_بويلد_يميل_ري` | `bleach.linkifier.build_email_re` | دالة |
| `بليتش_لينكيفير_لينكير` | `bleach.linkifier.Linker` | دالة |
| `بليتش_لينكيفير_لينكير_لينكيفي` | `bleach.linkifier.Linker.linkify` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي` | `bleach.linkifier.LinkifyFilter` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي_ابلي_كالباكس` | `bleach.linkifier.LinkifyFilter.apply_callbacks` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي_ستريب_نون_ورل_بيتس` | `bleach.linkifier.LinkifyFilter.strip_non_url_bits` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي_هاندل_ا_تاج` | `bleach.linkifier.LinkifyFilter.handle_a_tag` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي_هاندل_لينكس` | `bleach.linkifier.LinkifyFilter.handle_links` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي_هاندل_يميل_ادريسيس` | `bleach.linkifier.LinkifyFilter.handle_email_addresses` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي_يكستراكت_تشاراكتير_بيانات` | `bleach.linkifier.LinkifyFilter.extract_character_data` | دالة |
| `بليتش_لينكيفير_لينكيفي_صفّي_يكستراكت_ينتيتيس` | `bleach.linkifier.LinkifyFilter.extract_entities` | دالة |
| `بليتش_هتمل_5_ليب_شيم_التالي_بوسيبل_ينتيتي` | `bleach.html5lib_shim.next_possible_entity` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_بارسير` | `bleach.html5lib_shim.BleachHTMLParser` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير` | `bleach.html5lib_shim.BleachHTMLTokenizer` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير_استهلك_ينتيتي` | `bleach.html5lib_shim.BleachHTMLTokenizer.consumeEntity` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير_تاج_افتح_حالة` | `bleach.html5lib_shim.BleachHTMLTokenizer.tagOpenState` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_توكينيزير_يميت_كورينت_توكين` | `bleach.html5lib_shim.BleachHTMLTokenizer.emitCurrentToken` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_سيرياليزير` | `bleach.html5lib_shim.BleachHTMLSerializer` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_سيرياليزير_سيرياليز` | `bleach.html5lib_shim.BleachHTMLSerializer.serialize` | دالة |
| `بليتش_هتمل_5_ليب_شيم_بليتش_HTML_سيرياليزير_يسكاب_أساس_امب` | `bleach.html5lib_shim.BleachHTMLSerializer.escape_base_amp` | دالة |
| `بليتش_هتمل_5_ليب_شيم_طابق_ينتيتي` | `bleach.html5lib_shim.match_entity` | دالة |
| `بليتش_هتمل_5_ليب_شيم_كونفيرت_ينتيتي` | `bleach.html5lib_shim.convert_entity` | دالة |
| `بليتش_هتمل_5_ليب_شيم_كونفيرت_ينتيتيس` | `bleach.html5lib_shim.convert_entities` | دالة |
| `بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري` | `bleach.html5lib_shim.InputStreamWithMemory` | دالة |
| `بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_بدء_تاج` | `bleach.html5lib_shim.InputStreamWithMemory.start_tag` | دالة |
| `بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_تشارس_ونتيل` | `bleach.html5lib_shim.InputStreamWithMemory.charsUntil` | دالة |
| `بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_جلب_تاج` | `bleach.html5lib_shim.InputStreamWithMemory.get_tag` | دالة |
| `بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_حرف` | `bleach.html5lib_shim.InputStreamWithMemory.char` | دالة |
| `بليتش_هتمل_5_ليب_شيم_ينبوت_تدفق_ويث_ميموري_ونجيت` | `bleach.html5lib_shim.InputStreamWithMemory.unget` | دالة |
| `بليتش_سانيتيزير_ينفيسيبل_تشاراكتيرس` | `bleach.sanitizer.INVISIBLE_CHARACTERS` | ثابت |
| `بليتش_سانيتيزير_ينفيسيبل_ريبلاسيمينت_CHAR` | `bleach.sanitizer.INVISIBLE_REPLACEMENT_CHAR` | ثابت |
| `بليتش_سيكس_شيم_PY3` | `bleach.six_shim.PY3` | ثابت |
| `بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_END` | `bleach.html5lib_shim.TAG_TOKEN_TYPE_END` | ثابت |
| `بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_START` | `bleach.html5lib_shim.TAG_TOKEN_TYPE_START` | ثابت |
| `بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_بارسيرور` | `bleach.html5lib_shim.TAG_TOKEN_TYPE_PARSEERROR` | ثابت |
| `بليتش_هتمل_5_ليب_شيم_TAG_TOKEN_TYPE_تشاراكتيرس` | `bleach.html5lib_shim.TAG_TOKEN_TYPE_CHARACTERS` | ثابت |
