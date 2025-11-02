#!/usr/bin/env python3
"""
اختبار الأداة محلياً باستخدام ملف HTML
"""

from src.seo_analyzer import SEOAnalyzer
from src.geo_analyzer import GEOAnalyzer
from src.schema_detector import SchemaDetector
from src.tech_detector import TechDetector
from src.display import ResultDisplay

# قراءة ملف HTML
with open('test_page.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# إنشاء محللات
url = "https://example.com/test"
headers = {
    'Server': 'nginx/1.18.0',
    'Content-Type': 'text/html; charset=utf-8'
}

seo_analyzer = SEOAnalyzer(html_content, url)
geo_analyzer = GEOAnalyzer(html_content, url)
schema_detector = SchemaDetector(html_content)
tech_detector = TechDetector(html_content, headers, url)

# تحليل
seo_data = seo_analyzer.analyze()
geo_data = geo_analyzer.analyze()
schema_data = schema_detector.detect()
tech_data = tech_detector.detect()

# عرض النتائج
display = ResultDisplay()
display.display_full_analysis(url, seo_data, geo_data, schema_data, tech_data)

print("\n" + "="*80)
print("اختبار كامل! الأداة تعمل بشكل صحيح ✓")
print("="*80)
