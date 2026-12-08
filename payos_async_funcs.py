"""مولّد تلقائياً — مكتبة payos_async لـ APL.

مكتبة payos للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية payos، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAYOS_ASYNC_FUNCS = {
    "بيوس_فهرس_بي_OS": "payos.index.PayOS",
    "بيوس_فهرس_بي_OS_إنشاء_بيمينت_لينك": "payos.index.PayOS.createPaymentLink",
    "بيوس_فهرس_بي_OS_جلب_بيمينت_لينك_ينفورماتيون": "payos.index.PayOS.getPaymentLinkInformation",
    "بيوس_فهرس_بي_OS_فيريفي_بيمينت_ويبهوك_بيانات": "payos.index.PayOS.verifyPaymentWebhookData",
    "بيوس_فهرس_بي_OS_كانسيل_بيمينت_لينك": "payos.index.PayOS.cancelPaymentLink",
    "بيوس_فهرس_بي_OS_كونفيرم_ويبهوك": "payos.index.PayOS.confirmWebhook",
    "بيوس_كوستوم_خطأ_بي_OS_خطأ": "payos.custom_error.PayOSError",
    "بيوس_نوع_إنشاء_بيمينت_نتيجة": "payos.type.CreatePaymentResult",
    "بيوس_نوع_إنشاء_بيمينت_نتيجة_إلى_جسون": "payos.type.CreatePaymentResult.to_json",
    "بيوس_نوع_بيمينت_بيانات": "payos.type.PaymentData",
    "بيوس_نوع_بيمينت_بيانات_إلى_جسون": "payos.type.PaymentData.to_json",
    "بيوس_نوع_بيمينت_لينك_ينفورماتيون": "payos.type.PaymentLinkInformation",
    "بيوس_نوع_بيمينت_لينك_ينفورماتيون_إلى_جسون": "payos.type.PaymentLinkInformation.to_json",
    "بيوس_نوع_ترانساكتيون": "payos.type.Transaction",
    "بيوس_نوع_ترانساكتيون_إلى_جسون": "payos.type.Transaction.to_json",
    "بيوس_نوع_عنصر_بيانات": "payos.type.ItemData",
    "بيوس_نوع_عنصر_بيانات_إلى_جسون": "payos.type.ItemData.to_json",
    "بيوس_نوع_ويبهوك_بيانات": "payos.type.WebhookData",
    "بيوس_نوع_ويبهوك_بيانات_إلى_جسون": "payos.type.WebhookData.to_json",
    "بيوس_وتيلس_إنشاء_سيجناتور_فروم_وبج": "payos.utils.createSignatureFromObj",
    "بيوس_وتيلس_إنشاء_سيجناتور_من_بيمينت_ريكويست": "payos.utils.createSignatureOfPaymentRequest",
    "بيوس_وتيلس_رتّب_وبج_بيانات_حسب_مفتاح": "payos.utils.sortObjDataByKey",
    "بيوس_وتيلس_كونفيرت_وبج_إلى_كويري_نص": "payos.utils.convertObjToQueryStr",
}

PAYOS_ASYNC_CONSTS = {
    "بيوس_فهرس_PAYOS_BASE_URL": "payos.index.PAYOS_BASE_URL",
    "بيوس_كونستانتس_PAYOS_BASE_URL": "payos.constants.PAYOS_BASE_URL",
}

IMPORT_MODULES = ['payos', 'payos.constants', 'payos.custom_error', 'payos.index', 'payos.type', 'payos.utils']
IMPORT_CHECK = r"(?<![\w.])(?:payos)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAYOS_ASYNC_HELP = [
    "# payos_async - مكتبة payos للغة APL",
]

_PAYOS_ASYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _payos_async_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAYOS_ASYNC_CONSTS:
        return PAYOS_ASYNC_CONSTS[word]
    if word in PAYOS_ASYNC_FUNCS:
        return PAYOS_ASYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAYOS_ASYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAYOS_ASYNC_TOKEN.sub(_payos_async_replace, text)
