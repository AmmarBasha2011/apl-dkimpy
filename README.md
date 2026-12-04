# مكتبة dkimpy للغة APL

مكتبة dkim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dkim`.

## التثبيت

```
عمار مكتبة تحميل dkimpy
```

أو من داخل مشروعك:

```apl
استورد dkim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dkim`، فلازم تكون متسطبة:

```
pip install dkimpy
```

## الكلمات اللي بتضيفها

**124 عنصراً عربياً** (الدوال: 108، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دكيم_ARC` | `dkim.ARC` | دالة |
| `دكيم_ARC_سيجن` | `dkim.ARC.sign` | دالة |
| `دكيم_ARC_فيريفي` | `dkim.ARC.verify` | دالة |
| `دكيم_ARC_فيريفي_ينستانك` | `dkim.ARC.verify_instance` | دالة |
| `دكيم_ARC_مرتب_ارك_هيديرس` | `dkim.ARC.sorted_arc_headers` | دالة |
| `دكيم_DKIM` | `dkim.DKIM` | دالة |
| `دكيم_DKIM_استثناء` | `dkim.DKIMException` | دالة |
| `دكيم_DKIM_بريسينت` | `dkim.DKIM.present` | دالة |
| `دكيم_DKIM_سيجن` | `dkim.DKIM.sign` | دالة |
| `دكيم_DKIM_فيريفي` | `dkim.DKIM.verify` | دالة |
| `دكيم_DKIM_فيريفي_هيديربريب` | `dkim.DKIM.verify_headerprep` | دالة |
| `دكيم_ارك_سيجن` | `dkim.arc_sign` | دالة |
| `دكيم_ارك_فيريفي` | `dkim.arc_verify` | دالة |
| `دكيم_اركسيجن_مين` | `dkim.arcsign.main` | دالة |
| `دكيم_اركفيريفي_مين` | `dkim.arcverify.main` | دالة |
| `دكيم_اسن_1_ASN_1_فورمات_خطأ` | `dkim.asn1.ASN1FormatError` | دالة |
| `دكيم_اسن_1_اسن_1_بارس` | `dkim.asn1.asn1_parse` | دالة |
| `دكيم_اسن_1_اسن_1_بويلد` | `dkim.asn1.asn1_build` | دالة |
| `دكيم_اسن_1_اسن_1_طول` | `dkim.asn1.asn1_length` | دالة |
| `دكيم_اسن_1_اسن_1_ينكود` | `dkim.asn1.asn1_encode` | دالة |
| `دكيم_اسينكسوبورت_DKIM` | `dkim.asyncsupport.DKIM` | دالة |
| `دكيم_اسينكسوبورت_DKIM_فيريفي` | `dkim.asyncsupport.DKIM.verify` | دالة |
| `دكيم_اسينكسوبورت_DKIM_فيريفي_سيج` | `dkim.asyncsupport.DKIM.verify_sig` | دالة |
| `دكيم_اسينكسوبورت_جلب_تكست_اسينك` | `dkim.asyncsupport.get_txt_async` | دالة |
| `دكيم_اسينكسوبورت_حمّل_بك_فروم_دنس_اسينك` | `dkim.asyncsupport.load_pk_from_dns_async` | دالة |
| `دكيم_اسينكسوبورت_فيريفي_اسينك` | `dkim.asyncsupport.verify_async` | دالة |
| `دكيم_اوثريس_نوت_فاوند_خطأ` | `dkim.AuthresNotFoundError` | دالة |
| `دكيم_باراميتير_خطأ` | `dkim.ParameterError` | دالة |
| `دكيم_بيتسيز` | `dkim.bitsize` | دالة |
| `دكيم_حمّل_بك_فروم_دنس` | `dkim.load_pk_from_dns` | دالة |
| `دكيم_دكنيوكي_جين_RSA_مفاتيح` | `dkim.dknewkey.GenRSAKeys` | دالة |
| `دكيم_دكنيوكي_جين_يد_25519_مفاتيح` | `dkim.dknewkey.GenEd25519Keys` | دالة |
| `دكيم_دكنيوكي_مين` | `dkim.dknewkey.main` | دالة |
| `دكيم_دكنيوكي_يبرينت` | `dkim.dknewkey.eprint` | دالة |
| `دكيم_دكنيوكي_يكستراكت_RSA_دنس_بوبليك_مفتاح` | `dkim.dknewkey.ExtractRSADnsPublicKey` | دالة |
| `دكيم_دكنيوكي_يكستراكت_يد_25519_بوبليك_مفتاح` | `dkim.dknewkey.ExtractEd25519PublicKey` | دالة |
| `دكيم_دكيمسيجن_مين` | `dkim.dkimsign.main` | دالة |
| `دكيم_دكيمفيريفي_مين` | `dkim.dkimverify.main` | دالة |
| `دكيم_دنس_مهلة_خطأ` | `dkim.DnsTimeoutError` | دالة |
| `دكيم_دنسبلوج_جلب_تكست` | `dkim.dnsplug.get_txt` | دالة |
| `دكيم_دنسبلوج_جلب_تكست_بيدنس` | `dkim.dnsplug.get_txt_pydns` | دالة |
| `دكيم_دنسبلوج_جلب_تكست_دنسبيثون` | `dkim.dnsplug.get_txt_dnspython` | دالة |
| `دكيم_دنسبلوج_جلب_تكست_ميلتير_دنس` | `dkim.dnsplug.get_txt_Milter_dns` | دالة |
| `دكيم_دومين_سيجنير` | `dkim.DomainSigner` | دالة |
| `دكيم_دومين_سيجنير_أضف_شاولد_نوت` | `dkim.DomainSigner.add_should_not` | دالة |
| `دكيم_دومين_سيجنير_أضف_فروزين` | `dkim.DomainSigner.add_frozen` | دالة |
| `دكيم_دومين_سيجنير_افتراضي_سيجن_هيديرس` | `dkim.DomainSigner.default_sign_headers` | دالة |
| `دكيم_دومين_سيجنير_جين_هيدير` | `dkim.DomainSigner.gen_header` | دالة |
| `دكيم_دومين_سيجنير_ضبط_ميساج` | `dkim.DomainSigner.set_message` | دالة |
| `دكيم_دومين_سيجنير_فيريفي_سيج` | `dkim.DomainSigner.verify_sig` | دالة |
| `دكيم_دومين_سيجنير_فيريفي_سيج_بروسيس` | `dkim.DomainSigner.verify_sig_process` | دالة |
| `دكيم_دومين_سيجنير_كل_سيجن_هيديرس` | `dkim.DomainSigner.all_sign_headers` | دالة |
| `دكيم_رفك_822_بارس` | `dkim.rfc822_parse` | دالة |
| `دكيم_سيجن` | `dkim.sign` | دالة |
| `دكيم_سيليكت_هيديرس` | `dkim.select_headers` | دالة |
| `دكيم_فاليدات_سيجناتور_فيلدس` | `dkim.validate_signature_fields` | دالة |
| `دكيم_فاليداتيون_خطأ` | `dkim.ValidationError` | دالة |
| `دكيم_فولد` | `dkim.fold` | دالة |
| `دكيم_فيريفي` | `dkim.verify` | دالة |
| `دكيم_كانونيكاليزاتيون_ريلاكسيد` | `dkim.canonicalization.Relaxed` | دالة |
| `دكيم_كانونيكاليزاتيون_ريلاكسيد_كانونيكاليز_بودي` | `dkim.canonicalization.Relaxed.canonicalize_body` | دالة |
| `دكيم_كانونيكاليزاتيون_ريلاكسيد_كانونيكاليز_هيديرس` | `dkim.canonicalization.Relaxed.canonicalize_headers` | دالة |
| `دكيم_كانونيكاليزاتيون_ستريب_تريلينج_أسطر` | `dkim.canonicalization.strip_trailing_lines` | دالة |
| `دكيم_كانونيكاليزاتيون_ستريب_تريلينج_وهيتيسباك` | `dkim.canonicalization.strip_trailing_whitespace` | دالة |
| `دكيم_كانونيكاليزاتيون_سيمبل` | `dkim.canonicalization.Simple` | دالة |
| `دكيم_كانونيكاليزاتيون_سيمبل_كانونيكاليز_بودي` | `dkim.canonicalization.Simple.canonicalize_body` | دالة |
| `دكيم_كانونيكاليزاتيون_سيمبل_كانونيكاليز_هيديرس` | `dkim.canonicalization.Simple.canonicalize_headers` | دالة |
| `دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي` | `dkim.canonicalization.CanonicalizationPolicy` | دالة |
| `دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_إلى_ك_قيمة` | `dkim.canonicalization.CanonicalizationPolicy.to_c_value` | دالة |
| `دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_فروم_ك_قيمة` | `dkim.canonicalization.CanonicalizationPolicy.from_c_value` | دالة |
| `دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_كانونيكاليز_بودي` | `dkim.canonicalization.CanonicalizationPolicy.canonicalize_body` | دالة |
| `دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_كانونيكاليز_هيديرس` | `dkim.canonicalization.CanonicalizationPolicy.canonicalize_headers` | دالة |
| `دكيم_كانونيكاليزاتيون_كوريكت_يمبتي_بودي` | `dkim.canonicalization.correct_empty_body` | دالة |
| `دكيم_كانونيكاليزاتيون_كومبريس_وهيتيسباك` | `dkim.canonicalization.compress_whitespace` | دالة |
| `دكيم_كانونيكاليزاتيون_ونفولد_هيدير_قيمة` | `dkim.canonicalization.unfold_header_value` | دالة |
| `دكيم_كانونيكاليزاتيون_ينفاليد_كانونيكاليزاتيون_بوليسي_خطأ` | `dkim.canonicalization.InvalidCanonicalizationPolicyError` | دالة |
| `دكيم_كريبتو_EMSA_PKCS1_ف_1_5_ينكود` | `dkim.crypto.EMSA_PKCS1_v1_5_encode` | دالة |
| `دكيم_كريبتو_بارس_بريفات_مفتاح` | `dkim.crypto.parse_private_key` | دالة |
| `دكيم_كريبتو_بارس_بوبليك_مفتاح` | `dkim.crypto.parse_public_key` | دالة |
| `دكيم_كريبتو_بارس_بيم_بريفات_مفتاح` | `dkim.crypto.parse_pem_private_key` | دالة |
| `دكيم_كريبتو_ديجيست_تو_لارج_خطأ` | `dkim.crypto.DigestTooLargeError` | دالة |
| `دكيم_كريبتو_رسا_ديكريبت` | `dkim.crypto.rsa_decrypt` | دالة |
| `دكيم_كريبتو_رسا_ينكريبت` | `dkim.crypto.rsa_encrypt` | دالة |
| `دكيم_كريبتو_رساسا_PKCS1_ف_1_5_سيجن` | `dkim.crypto.RSASSA_PKCS1_v1_5_sign` | دالة |
| `دكيم_كريبتو_رساسا_PKCS1_ف_1_5_فيريفي` | `dkim.crypto.RSASSA_PKCS1_v1_5_verify` | دالة |
| `دكيم_كريبتو_صحيح_2_نص` | `dkim.crypto.int2str` | دالة |
| `دكيم_كريبتو_نص_2_صحيح` | `dkim.crypto.str2int` | دالة |
| `دكيم_كريبتو_ونبارسابل_مفتاح_خطأ` | `dkim.crypto.UnparsableKeyError` | دالة |
| `دكيم_مفتاح_فورمات_خطأ` | `dkim.KeyFormatError` | دالة |
| `دكيم_ميساج_فورمات_خطأ` | `dkim.MessageFormatError` | دالة |
| `دكيم_نا_كل_نوت_فاوند_خطأ` | `dkim.NaClNotFoundError` | دالة |
| `دكيم_نص` | `dkim.text` | دالة |
| `دكيم_هاش_ثراوغ` | `dkim.HashThrough` | دالة |
| `دكيم_هاش_ثراوغ_حدّث` | `dkim.HashThrough.update` | دالة |
| `دكيم_هاش_ثراوغ_ديجيست` | `dkim.HashThrough.digest` | دالة |
| `دكيم_هاش_ثراوغ_هاشيد` | `dkim.HashThrough.hashed` | دالة |
| `دكيم_هاش_ثراوغ_هيكسديجيست` | `dkim.HashThrough.hexdigest` | دالة |
| `دكيم_هاش_هيديرس` | `dkim.hash_headers` | دالة |
| `دكيم_هاش_هيديرس_يد_25519` | `dkim.hash_headers_ed25519` | دالة |
| `دكيم_وتيل_بارس_تاج_قيمة` | `dkim.util.parse_tag_value` | دالة |
| `دكيم_وتيل_جلب_افتراضي_لوجير` | `dkim.util.get_default_logger` | دالة |
| `دكيم_وتيل_جلب_لينيسيب` | `dkim.util.get_linesep` | دالة |
| `دكيم_وتيل_دوبليكات_تاج` | `dkim.util.DuplicateTag` | دالة |
| `دكيم_وتيل_ينفاليد_تاج_سبيك` | `dkim.util.InvalidTagSpec` | دالة |
| `دكيم_وتيل_ينفاليد_تاج_قيمة_قائمة` | `dkim.util.InvalidTagValueList` | دالة |
| `دكيم_ونكنون_مفتاح_نوع_خطأ` | `dkim.UnknownKeyTypeError` | دالة |
| `دكيم_يفالوات_بك` | `dkim.evaluate_pk` | دالة |
| `دكيم_ينتيرنال_خطأ` | `dkim.InternalError` | دالة |
| `دكيم_FWS` | `dkim.FWS` | ثابت |
| `دكيم_USE_ASYNC` | `dkim.USE_ASYNC` | ثابت |
| `دكيم_اسن_1_BIT_نص` | `dkim.asn1.BIT_STRING` | ثابت |
| `دكيم_اسن_1_NULL` | `dkim.asn1.NULL` | ثابت |
| `دكيم_اسن_1_OCTET_نص` | `dkim.asn1.OCTET_STRING` | ثابت |
| `دكيم_اسن_1_تسلسل` | `dkim.asn1.SEQUENCE` | ثابت |
| `دكيم_اسن_1_وبجيكت_يدينتيفير` | `dkim.asn1.OBJECT_IDENTIFIER` | ثابت |
| `دكيم_اسن_1_ينتيجير` | `dkim.asn1.INTEGER` | ثابت |
| `دكيم_دكنيوكي_BITS_ريكويريد` | `dkim.dknewkey.BITS_REQUIRED` | ثابت |
| `دكيم_دكنيوكي_وبينسل_بيناري` | `dkim.dknewkey.OPENSSL_BINARY` | ثابت |
| `دكيم_كريبتو_BIT_نص` | `dkim.crypto.BIT_STRING` | ثابت |
| `دكيم_كريبتو_NULL` | `dkim.crypto.NULL` | ثابت |
| `دكيم_كريبتو_OCTET_نص` | `dkim.crypto.OCTET_STRING` | ثابت |
| `دكيم_كريبتو_تسلسل` | `dkim.crypto.SEQUENCE` | ثابت |
| `دكيم_كريبتو_وبجيكت_يدينتيفير` | `dkim.crypto.OBJECT_IDENTIFIER` | ثابت |
| `دكيم_كريبتو_ينتيجير` | `dkim.crypto.INTEGER` | ثابت |
