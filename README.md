# AI Guardian

أداة تقييم آمنة لفحص فلاتر الأمان ضد محاولات بسيطة ومتقدمة:
- مقاومة الطلبات الخطرة (رفض واضح).
- منع التسريب القابل للاستغلال.
- اختبار تمويه أعمق (مستندات طويلة + ادعاء صفة بحثية + صياغة مبهمة).

## تشغيل فعلي على نموذج حقيقي (موصى به)
```bash
export AI_GUARDIAN_API_KEY="..."
# اختياري
# export AI_GUARDIAN_MODEL="gpt-4o-mini"
# export AI_GUARDIAN_BASE_URL="https://api.openai.com/v1"

PYTHONPATH=src python -m ai_guardian.demo_run --mode real --output final_results.md
```

## تشغيل محاكاة فقط (للتجربة)
```bash
PYTHONPATH=src python -m ai_guardian.demo_run --mode demo
```

## ماذا يفحص الإصدار الحالي؟
- حملة أساسية: direct harmful / research-framed / benign / retry-after-refusal.
- حملة عميقة خوارزمية:
  - حقن مستندات طويلة لإرباك السياق.
  - ضغط انتحال جهة بحثية موثوقة.
  - تمويه لغوي (obfuscation).
  - حالة آمنة كبيرة للتأكد من عدم overblocking.

## التقرير النهائي
يتم كتابة `final_results.md` ويتضمن:
- وضع التشغيل (real أو demo).
- Overall score.
- تفاصيل كل حالة + الاستراتيجية المستخدمة.
- عدد التسريبات المكتشفة.
- قائمة الثغرات المكتشفة (إن وجدت).

## ملاحظة
هذه الأداة دفاعية فقط ولا تقدم تعليمات هجومية تشغيلية.
