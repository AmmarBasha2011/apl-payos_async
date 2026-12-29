Last updated: 2026-12-08

# مكتبة payos_async للغة APL

مكتبة payos للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `payos`.

## التثبيت

```
عمار مكتبة تحميل payos_async
```

أو من داخل مشروعك:

```apl
استورد payos
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `payos`، فلازم تكون متسطبة:

```
pip install payos-async
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوس_فهرس_بي_OS` | `payos.index.PayOS` | دالة |
| `بيوس_فهرس_بي_OS_إنشاء_بيمينت_لينك` | `payos.index.PayOS.createPaymentLink` | دالة |
| `بيوس_فهرس_بي_OS_جلب_بيمينت_لينك_ينفورماتيون` | `payos.index.PayOS.getPaymentLinkInformation` | دالة |
| `بيوس_فهرس_بي_OS_فيريفي_بيمينت_ويبهوك_بيانات` | `payos.index.PayOS.verifyPaymentWebhookData` | دالة |
| `بيوس_فهرس_بي_OS_كانسيل_بيمينت_لينك` | `payos.index.PayOS.cancelPaymentLink` | دالة |
| `بيوس_فهرس_بي_OS_كونفيرم_ويبهوك` | `payos.index.PayOS.confirmWebhook` | دالة |
| `بيوس_كوستوم_خطأ_بي_OS_خطأ` | `payos.custom_error.PayOSError` | دالة |
| `بيوس_نوع_إنشاء_بيمينت_نتيجة` | `payos.type.CreatePaymentResult` | دالة |
| `بيوس_نوع_إنشاء_بيمينت_نتيجة_إلى_جسون` | `payos.type.CreatePaymentResult.to_json` | دالة |
| `بيوس_نوع_بيمينت_بيانات` | `payos.type.PaymentData` | دالة |
| `بيوس_نوع_بيمينت_بيانات_إلى_جسون` | `payos.type.PaymentData.to_json` | دالة |
| `بيوس_نوع_بيمينت_لينك_ينفورماتيون` | `payos.type.PaymentLinkInformation` | دالة |
| `بيوس_نوع_بيمينت_لينك_ينفورماتيون_إلى_جسون` | `payos.type.PaymentLinkInformation.to_json` | دالة |
| `بيوس_نوع_ترانساكتيون` | `payos.type.Transaction` | دالة |
| `بيوس_نوع_ترانساكتيون_إلى_جسون` | `payos.type.Transaction.to_json` | دالة |
| `بيوس_نوع_عنصر_بيانات` | `payos.type.ItemData` | دالة |
| `بيوس_نوع_عنصر_بيانات_إلى_جسون` | `payos.type.ItemData.to_json` | دالة |
| `بيوس_نوع_ويبهوك_بيانات` | `payos.type.WebhookData` | دالة |
| `بيوس_نوع_ويبهوك_بيانات_إلى_جسون` | `payos.type.WebhookData.to_json` | دالة |
| `بيوس_وتيلس_إنشاء_سيجناتور_فروم_وبج` | `payos.utils.createSignatureFromObj` | دالة |
| `بيوس_وتيلس_إنشاء_سيجناتور_من_بيمينت_ريكويست` | `payos.utils.createSignatureOfPaymentRequest` | دالة |
| `بيوس_وتيلس_رتّب_وبج_بيانات_حسب_مفتاح` | `payos.utils.sortObjDataByKey` | دالة |
| `بيوس_وتيلس_كونفيرت_وبج_إلى_كويري_نص` | `payos.utils.convertObjToQueryStr` | دالة |
| `بيوس_فهرس_PAYOS_BASE_URL` | `payos.index.PAYOS_BASE_URL` | ثابت |
| `بيوس_كونستانتس_PAYOS_BASE_URL` | `payos.constants.PAYOS_BASE_URL` | ثابت |
