# SEO & GEO Analyzer Tool

أداة متقدمة لتحليل صفحات الويب من حيث معايير SEO و GEO.

## المميزات

✅ **تحليل SEO شامل**
- Meta Tags (title, description, keywords)
- Open Graph Tags
- Twitter Cards
- Headings Structure (H1-H6)
- Images Alt Text
- Internal/External Links

✅ **تحليل GEO**
- Hreflang Tags
- Language Detection
- Content Language

✅ **كشف التقنيات**
- Programming Languages
- Frameworks & CMS
- Server Information
- CDN Detection

✅ **كشف Schema**
- JSON-LD
- Microdata
- RDFa

✅ **البحث في جوجل**
- البحث بكلمة معينة
- تحديد الدولة المستهدفة
- جلب بيانات أول 10 نتائج

## التثبيت

```bash
pip install -r requirements.txt
```

## الاستخدام

### تحليل صفحة واحدة
```bash
python main.py analyze https://example.com
```

### البحث في جوجل
```bash
python main.py search "كلمة البحث" --country eg
```

### تحليل نتائج البحث
```bash
python main.py search-analyze "كلمة البحث" --country eg
```

## الدول المدعومة

- `eg` - مصر
- `sa` - السعودية
- `ae` - الإمارات
- `us` - أمريكا
- `uk` - بريطانيا
- وأكثر...

## مثال على النتائج

```
🔍 SEO Analysis for: https://example.com
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Basic SEO
  ✓ Title: Example Domain (13 chars)
  ✓ Meta Description: Example description (45 chars)
  ✓ Canonical URL: https://example.com

🌍 GEO Information
  ✓ Language: en
  ✓ Hreflang Tags: 3 found

💻 Technologies Detected
  ✓ Server: nginx
  ✓ CMS: WordPress
```

## License

MIT License
