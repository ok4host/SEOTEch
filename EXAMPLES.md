# أمثلة على استخدام أداة SEO & GEO Analyzer

## التثبيت

```bash
# تثبيت المكتبات المطلوبة
pip install -r requirements.txt
```

## 1. تحليل صفحة واحدة

```bash
# تحليل أي موقع
python main.py analyze https://example.com

# أمثلة أخرى
python main.py analyze https://www.google.com
python main.py analyze https://github.com
python main.py analyze https://stackoverflow.com
```

### النتيجة المتوقعة:
- تحليل SEO كامل (Title, Meta Description, Headings, Images, Links)
- تحليل GEO (Language, Hreflang, Direction)
- كشف Schema Markup (JSON-LD, Microdata)
- كشف التقنيات المستخدمة (Server, CMS, Frameworks, Languages)

---

## 2. البحث في جوجل

### البحث في جوجل مصر
```bash
python main.py search "أفضل مواقع برمجة" --country eg
```

### البحث في جوجل السعودية
```bash
python main.py search "تطوير المواقع" --country sa
```

### البحث في جوجل الإمارات
```bash
python main.py search "تصميم مواقع" --country ae
```

### البحث في جوجل أمريكا
```bash
python main.py search "web development" --country us
```

### النتيجة المتوقعة:
- أول 10 نتائج من جوجل
- عرض العنوان، الرابط، والوصف لكل نتيجة
- تحليل SERP (مستوى المنافسة، النطاقات)

---

## 3. البحث وتحليل النتائج

### تحليل أول 3 نتائج
```bash
python main.py search-analyze "SEO tools" --country us --max-pages 3
```

### تحليل أول 5 نتائج في جوجل مصر
```bash
python main.py search-analyze "أدوات SEO" --country eg --max-pages 5
```

### تحليل نتيجة واحدة فقط
```bash
python main.py search-analyze "best cms" --country us --max-pages 1
```

### النتيجة المتوقعة:
- عرض نتائج البحث أولاً
- سؤال المستخدم عن الموافقة على التحليل
- تحليل كل صفحة من النتائج بالتفصيل
- التأخير بين الطلبات لتجنب الحظر

---

## 4. عرض الدول المدعومة

```bash
python main.py countries
```

### النتيجة:
قائمة بجميع الدول المدعومة مع أكوادها:
- `eg`: مصر
- `sa`: السعودية
- `ae`: الإمارات
- `us`: أمريكا
- `uk`: بريطانيا
- وأكثر من 25 دولة أخرى...

---

## 5. أمثلة متقدمة

### تحليل موقع WordPress
```bash
python main.py analyze https://wordpress.org
```

### البحث عن منافسين في مجال معين
```bash
python main.py search "best hosting providers" --country us
```

### تحليل المنافسة في السوق المصري
```bash
python main.py search-analyze "استضافة مواقع" --country eg --max-pages 5
```

### تحليل متجر إلكتروني
```bash
python main.py analyze https://www.amazon.com
```

---

## 6. نصائح للاستخدام

### للحصول على أفضل النتائج:

1. **استخدم https** في الروابط عند التحليل
   ```bash
   python main.py analyze https://example.com  # ✓
   python main.py analyze http://example.com   # قد يعيد توجيه
   ```

2. **حدد الدولة المناسبة** للبحث
   ```bash
   # للمحتوى العربي
   python main.py search "كلمة" --country eg

   # للمحتوى الإنجليزي
   python main.py search "keyword" --country us
   ```

3. **لا تبالغ في عدد الصفحات** عند التحليل
   ```bash
   # مناسب - تحليل سريع
   python main.py search-analyze "keyword" --max-pages 3

   # قد يستغرق وقتاً طويلاً
   python main.py search-analyze "keyword" --max-pages 10
   ```

4. **استخدم علامات الاقتباس** للكلمات المتعددة
   ```bash
   python main.py search "web development tools" --country us  # ✓
   python main.py search web development tools --country us    # قد يسبب خطأ
   ```

---

## 7. حل المشاكل الشائعة

### مشكلة: "ModuleNotFoundError"
```bash
# الحل: تثبيت المكتبات
pip install -r requirements.txt
```

### مشكلة: "Connection timeout"
```bash
# الحل: تحقق من الاتصال بالإنترنت أو جرب موقع آخر
python main.py analyze https://example.com
```

### مشكلة: "No results found"
```bash
# الحل: غيّر الدولة أو الكلمة المفتاحية
python main.py search "كلمة أخرى" --country sa
```

---

## 8. استخدام متقدم - تحليل مجموعة مواقع

يمكنك إنشاء سكريبت bash لتحليل عدة مواقع:

```bash
#!/bin/bash
# analyze_competitors.sh

websites=(
    "https://competitor1.com"
    "https://competitor2.com"
    "https://competitor3.com"
)

for site in "${websites[@]}"; do
    echo "Analyzing: $site"
    python main.py analyze "$site"
    echo "---"
    sleep 2
done
```

---

## المساعدة

للحصول على مساعدة حول أي أمر:

```bash
# المساعدة العامة
python main.py --help

# مساعدة أمر معين
python main.py analyze --help
python main.py search --help
python main.py search-analyze --help
```
