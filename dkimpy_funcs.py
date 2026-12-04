"""مولّد تلقائياً — مكتبة dkimpy لـ APL.

مكتبة dkim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dkim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DKIMPY_FUNCS = {
    "دكيم_ARC": "dkim.ARC",
    "دكيم_ARC_سيجن": "dkim.ARC.sign",
    "دكيم_ARC_فيريفي": "dkim.ARC.verify",
    "دكيم_ARC_فيريفي_ينستانك": "dkim.ARC.verify_instance",
    "دكيم_ARC_مرتب_ارك_هيديرس": "dkim.ARC.sorted_arc_headers",
    "دكيم_DKIM": "dkim.DKIM",
    "دكيم_DKIM_استثناء": "dkim.DKIMException",
    "دكيم_DKIM_بريسينت": "dkim.DKIM.present",
    "دكيم_DKIM_سيجن": "dkim.DKIM.sign",
    "دكيم_DKIM_فيريفي": "dkim.DKIM.verify",
    "دكيم_DKIM_فيريفي_هيديربريب": "dkim.DKIM.verify_headerprep",
    "دكيم_ارك_سيجن": "dkim.arc_sign",
    "دكيم_ارك_فيريفي": "dkim.arc_verify",
    "دكيم_اركسيجن_مين": "dkim.arcsign.main",
    "دكيم_اركفيريفي_مين": "dkim.arcverify.main",
    "دكيم_اسن_1_ASN_1_فورمات_خطأ": "dkim.asn1.ASN1FormatError",
    "دكيم_اسن_1_اسن_1_بارس": "dkim.asn1.asn1_parse",
    "دكيم_اسن_1_اسن_1_بويلد": "dkim.asn1.asn1_build",
    "دكيم_اسن_1_اسن_1_طول": "dkim.asn1.asn1_length",
    "دكيم_اسن_1_اسن_1_ينكود": "dkim.asn1.asn1_encode",
    "دكيم_اسينكسوبورت_DKIM": "dkim.asyncsupport.DKIM",
    "دكيم_اسينكسوبورت_DKIM_فيريفي": "dkim.asyncsupport.DKIM.verify",
    "دكيم_اسينكسوبورت_DKIM_فيريفي_سيج": "dkim.asyncsupport.DKIM.verify_sig",
    "دكيم_اسينكسوبورت_جلب_تكست_اسينك": "dkim.asyncsupport.get_txt_async",
    "دكيم_اسينكسوبورت_حمّل_بك_فروم_دنس_اسينك": "dkim.asyncsupport.load_pk_from_dns_async",
    "دكيم_اسينكسوبورت_فيريفي_اسينك": "dkim.asyncsupport.verify_async",
    "دكيم_اوثريس_نوت_فاوند_خطأ": "dkim.AuthresNotFoundError",
    "دكيم_باراميتير_خطأ": "dkim.ParameterError",
    "دكيم_بيتسيز": "dkim.bitsize",
    "دكيم_حمّل_بك_فروم_دنس": "dkim.load_pk_from_dns",
    "دكيم_دكنيوكي_جين_RSA_مفاتيح": "dkim.dknewkey.GenRSAKeys",
    "دكيم_دكنيوكي_جين_يد_25519_مفاتيح": "dkim.dknewkey.GenEd25519Keys",
    "دكيم_دكنيوكي_مين": "dkim.dknewkey.main",
    "دكيم_دكنيوكي_يبرينت": "dkim.dknewkey.eprint",
    "دكيم_دكنيوكي_يكستراكت_RSA_دنس_بوبليك_مفتاح": "dkim.dknewkey.ExtractRSADnsPublicKey",
    "دكيم_دكنيوكي_يكستراكت_يد_25519_بوبليك_مفتاح": "dkim.dknewkey.ExtractEd25519PublicKey",
    "دكيم_دكيمسيجن_مين": "dkim.dkimsign.main",
    "دكيم_دكيمفيريفي_مين": "dkim.dkimverify.main",
    "دكيم_دنس_مهلة_خطأ": "dkim.DnsTimeoutError",
    "دكيم_دنسبلوج_جلب_تكست": "dkim.dnsplug.get_txt",
    "دكيم_دنسبلوج_جلب_تكست_بيدنس": "dkim.dnsplug.get_txt_pydns",
    "دكيم_دنسبلوج_جلب_تكست_دنسبيثون": "dkim.dnsplug.get_txt_dnspython",
    "دكيم_دنسبلوج_جلب_تكست_ميلتير_دنس": "dkim.dnsplug.get_txt_Milter_dns",
    "دكيم_دومين_سيجنير": "dkim.DomainSigner",
    "دكيم_دومين_سيجنير_أضف_شاولد_نوت": "dkim.DomainSigner.add_should_not",
    "دكيم_دومين_سيجنير_أضف_فروزين": "dkim.DomainSigner.add_frozen",
    "دكيم_دومين_سيجنير_افتراضي_سيجن_هيديرس": "dkim.DomainSigner.default_sign_headers",
    "دكيم_دومين_سيجنير_جين_هيدير": "dkim.DomainSigner.gen_header",
    "دكيم_دومين_سيجنير_ضبط_ميساج": "dkim.DomainSigner.set_message",
    "دكيم_دومين_سيجنير_فيريفي_سيج": "dkim.DomainSigner.verify_sig",
    "دكيم_دومين_سيجنير_فيريفي_سيج_بروسيس": "dkim.DomainSigner.verify_sig_process",
    "دكيم_دومين_سيجنير_كل_سيجن_هيديرس": "dkim.DomainSigner.all_sign_headers",
    "دكيم_رفك_822_بارس": "dkim.rfc822_parse",
    "دكيم_سيجن": "dkim.sign",
    "دكيم_سيليكت_هيديرس": "dkim.select_headers",
    "دكيم_فاليدات_سيجناتور_فيلدس": "dkim.validate_signature_fields",
    "دكيم_فاليداتيون_خطأ": "dkim.ValidationError",
    "دكيم_فولد": "dkim.fold",
    "دكيم_فيريفي": "dkim.verify",
    "دكيم_كانونيكاليزاتيون_ريلاكسيد": "dkim.canonicalization.Relaxed",
    "دكيم_كانونيكاليزاتيون_ريلاكسيد_كانونيكاليز_بودي": "dkim.canonicalization.Relaxed.canonicalize_body",
    "دكيم_كانونيكاليزاتيون_ريلاكسيد_كانونيكاليز_هيديرس": "dkim.canonicalization.Relaxed.canonicalize_headers",
    "دكيم_كانونيكاليزاتيون_ستريب_تريلينج_أسطر": "dkim.canonicalization.strip_trailing_lines",
    "دكيم_كانونيكاليزاتيون_ستريب_تريلينج_وهيتيسباك": "dkim.canonicalization.strip_trailing_whitespace",
    "دكيم_كانونيكاليزاتيون_سيمبل": "dkim.canonicalization.Simple",
    "دكيم_كانونيكاليزاتيون_سيمبل_كانونيكاليز_بودي": "dkim.canonicalization.Simple.canonicalize_body",
    "دكيم_كانونيكاليزاتيون_سيمبل_كانونيكاليز_هيديرس": "dkim.canonicalization.Simple.canonicalize_headers",
    "دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي": "dkim.canonicalization.CanonicalizationPolicy",
    "دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_إلى_ك_قيمة": "dkim.canonicalization.CanonicalizationPolicy.to_c_value",
    "دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_فروم_ك_قيمة": "dkim.canonicalization.CanonicalizationPolicy.from_c_value",
    "دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_كانونيكاليز_بودي": "dkim.canonicalization.CanonicalizationPolicy.canonicalize_body",
    "دكيم_كانونيكاليزاتيون_كانونيكاليزاتيون_بوليسي_كانونيكاليز_هيديرس": "dkim.canonicalization.CanonicalizationPolicy.canonicalize_headers",
    "دكيم_كانونيكاليزاتيون_كوريكت_يمبتي_بودي": "dkim.canonicalization.correct_empty_body",
    "دكيم_كانونيكاليزاتيون_كومبريس_وهيتيسباك": "dkim.canonicalization.compress_whitespace",
    "دكيم_كانونيكاليزاتيون_ونفولد_هيدير_قيمة": "dkim.canonicalization.unfold_header_value",
    "دكيم_كانونيكاليزاتيون_ينفاليد_كانونيكاليزاتيون_بوليسي_خطأ": "dkim.canonicalization.InvalidCanonicalizationPolicyError",
    "دكيم_كريبتو_EMSA_PKCS1_ف_1_5_ينكود": "dkim.crypto.EMSA_PKCS1_v1_5_encode",
    "دكيم_كريبتو_بارس_بريفات_مفتاح": "dkim.crypto.parse_private_key",
    "دكيم_كريبتو_بارس_بوبليك_مفتاح": "dkim.crypto.parse_public_key",
    "دكيم_كريبتو_بارس_بيم_بريفات_مفتاح": "dkim.crypto.parse_pem_private_key",
    "دكيم_كريبتو_ديجيست_تو_لارج_خطأ": "dkim.crypto.DigestTooLargeError",
    "دكيم_كريبتو_رسا_ديكريبت": "dkim.crypto.rsa_decrypt",
    "دكيم_كريبتو_رسا_ينكريبت": "dkim.crypto.rsa_encrypt",
    "دكيم_كريبتو_رساسا_PKCS1_ف_1_5_سيجن": "dkim.crypto.RSASSA_PKCS1_v1_5_sign",
    "دكيم_كريبتو_رساسا_PKCS1_ف_1_5_فيريفي": "dkim.crypto.RSASSA_PKCS1_v1_5_verify",
    "دكيم_كريبتو_صحيح_2_نص": "dkim.crypto.int2str",
    "دكيم_كريبتو_نص_2_صحيح": "dkim.crypto.str2int",
    "دكيم_كريبتو_ونبارسابل_مفتاح_خطأ": "dkim.crypto.UnparsableKeyError",
    "دكيم_مفتاح_فورمات_خطأ": "dkim.KeyFormatError",
    "دكيم_ميساج_فورمات_خطأ": "dkim.MessageFormatError",
    "دكيم_نا_كل_نوت_فاوند_خطأ": "dkim.NaClNotFoundError",
    "دكيم_نص": "dkim.text",
    "دكيم_هاش_ثراوغ": "dkim.HashThrough",
    "دكيم_هاش_ثراوغ_حدّث": "dkim.HashThrough.update",
    "دكيم_هاش_ثراوغ_ديجيست": "dkim.HashThrough.digest",
    "دكيم_هاش_ثراوغ_هاشيد": "dkim.HashThrough.hashed",
    "دكيم_هاش_ثراوغ_هيكسديجيست": "dkim.HashThrough.hexdigest",
    "دكيم_هاش_هيديرس": "dkim.hash_headers",
    "دكيم_هاش_هيديرس_يد_25519": "dkim.hash_headers_ed25519",
    "دكيم_وتيل_بارس_تاج_قيمة": "dkim.util.parse_tag_value",
    "دكيم_وتيل_جلب_افتراضي_لوجير": "dkim.util.get_default_logger",
    "دكيم_وتيل_جلب_لينيسيب": "dkim.util.get_linesep",
    "دكيم_وتيل_دوبليكات_تاج": "dkim.util.DuplicateTag",
    "دكيم_وتيل_ينفاليد_تاج_سبيك": "dkim.util.InvalidTagSpec",
    "دكيم_وتيل_ينفاليد_تاج_قيمة_قائمة": "dkim.util.InvalidTagValueList",
    "دكيم_ونكنون_مفتاح_نوع_خطأ": "dkim.UnknownKeyTypeError",
    "دكيم_يفالوات_بك": "dkim.evaluate_pk",
    "دكيم_ينتيرنال_خطأ": "dkim.InternalError",
}

DKIMPY_CONSTS = {
    "دكيم_FWS": "dkim.FWS",
    "دكيم_USE_ASYNC": "dkim.USE_ASYNC",
    "دكيم_اسن_1_BIT_نص": "dkim.asn1.BIT_STRING",
    "دكيم_اسن_1_NULL": "dkim.asn1.NULL",
    "دكيم_اسن_1_OCTET_نص": "dkim.asn1.OCTET_STRING",
    "دكيم_اسن_1_تسلسل": "dkim.asn1.SEQUENCE",
    "دكيم_اسن_1_وبجيكت_يدينتيفير": "dkim.asn1.OBJECT_IDENTIFIER",
    "دكيم_اسن_1_ينتيجير": "dkim.asn1.INTEGER",
    "دكيم_دكنيوكي_BITS_ريكويريد": "dkim.dknewkey.BITS_REQUIRED",
    "دكيم_دكنيوكي_وبينسل_بيناري": "dkim.dknewkey.OPENSSL_BINARY",
    "دكيم_كريبتو_BIT_نص": "dkim.crypto.BIT_STRING",
    "دكيم_كريبتو_NULL": "dkim.crypto.NULL",
    "دكيم_كريبتو_OCTET_نص": "dkim.crypto.OCTET_STRING",
    "دكيم_كريبتو_تسلسل": "dkim.crypto.SEQUENCE",
    "دكيم_كريبتو_وبجيكت_يدينتيفير": "dkim.crypto.OBJECT_IDENTIFIER",
    "دكيم_كريبتو_ينتيجير": "dkim.crypto.INTEGER",
}

IMPORT_MODULES = ['dkim', 'dkim.arcsign', 'dkim.arcverify', 'dkim.asn1', 'dkim.asyncsupport', 'dkim.canonicalization', 'dkim.crypto', 'dkim.dkimsign', 'dkim.dkimverify', 'dkim.dknewkey', 'dkim.dnsplug', 'dkim.util']
IMPORT_CHECK = r"(?<![\w.])(?:dkim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DKIMPY_HELP = [
    "# dkimpy - مكتبة dkim للغة APL",
]

_DKIMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dkimpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DKIMPY_CONSTS:
        return DKIMPY_CONSTS[word]
    if word in DKIMPY_FUNCS:
        return DKIMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DKIMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DKIMPY_TOKEN.sub(_dkimpy_replace, text)
