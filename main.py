#!/usr/bin/env python3
"""
SEO & GEO Analyzer Tool
الملف الرئيسي - واجهة CLI
"""

import sys
import argparse
from src.page_fetcher import PageFetcher
from src.seo_analyzer import SEOAnalyzer
from src.geo_analyzer import GEOAnalyzer
from src.schema_detector import SchemaDetector
from src.tech_detector import TechDetector
from src.google_search import GoogleSearch, CountryHelper, SERPAnalyzer
from src.display import ResultDisplay
import time


def analyze_page(url, display):
    """تحليل صفحة واحدة"""
    display.display_info(f"جاري تحليل: {url}")

    # جلب الصفحة
    fetcher = PageFetcher()
    page_data = fetcher.fetch(url)

    if not page_data['success']:
        display.display_error(page_data['error'])
        return False

    display.display_success(f"تم جلب الصفحة بنجاح ({page_data['response_time']:.2f} ثانية)")

    # التحليلات
    seo_analyzer = SEOAnalyzer(page_data['content'], page_data['url'])
    geo_analyzer = GEOAnalyzer(page_data['content'], page_data['url'])
    schema_detector = SchemaDetector(page_data['content'])
    tech_detector = TechDetector(page_data['content'], page_data['headers'], page_data['url'])

    seo_data = seo_analyzer.analyze()
    geo_data = geo_analyzer.analyze()
    schema_data = schema_detector.detect()
    tech_data = tech_detector.detect()

    # عرض النتائج
    display.display_full_analysis(page_data['url'], seo_data, geo_data, schema_data, tech_data)

    return True


def search_google(query, country, display):
    """البحث في جوجل"""
    display.display_info(f"جاري البحث عن: {query} في جوجل ({CountryHelper.get_country_name(country)})")

    # الحصول على اللغة المناسبة للدولة
    language = CountryHelper.get_country_language(country)

    # البحث
    searcher = GoogleSearch(country=country, language=language, num_results=10)
    search_results = searcher.search(query)

    if not search_results['success']:
        display.display_error(search_results['error'])
        return False

    # عرض النتائج
    display.display_search_results(search_results)

    # تحليل SERP
    serp_analyzer = SERPAnalyzer(search_results)
    serp_analysis = serp_analyzer.analyze()

    display.display_info(f"مستوى المنافسة: {serp_analysis['competition_level']}")
    display.display_info(f"نطاقات فريدة: {len(serp_analysis['domains'])}")

    return search_results


def search_and_analyze(query, country, display, max_pages=5):
    """البحث في جوجل وتحليل النتائج"""
    # البحث أولاً
    search_results = search_google(query, country, display)

    if not search_results:
        return False

    # سؤال المستخدم عن تحليل النتائج
    display.display_info(f"هل تريد تحليل أول {max_pages} نتائج؟ (y/n)")
    choice = input("الاختيار: ").strip().lower()

    if choice not in ['y', 'yes', 'نعم', 'ن']:
        display.display_info("تم إلغاء التحليل")
        return True

    # تحليل النتائج
    results = search_results['results'][:max_pages]
    total = len(results)

    for idx, result in enumerate(results, 1):
        print(f"\n{'='*80}")
        print(f"تحليل النتيجة {idx}/{total}: {result['title']}")
        print(f"{'='*80}\n")

        analyze_page(result['url'], display)

        # تأخير بين الطلبات
        if idx < total:
            time.sleep(2)

    return True


def main():
    """الدالة الرئيسية"""
    parser = argparse.ArgumentParser(
        description='SEO & GEO Analyzer - أداة تحليل شاملة لمعايير SEO و GEO',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
أمثلة الاستخدام:
  %(prog)s analyze https://example.com
  %(prog)s search "كلمة البحث" --country eg
  %(prog)s search-analyze "كلمة البحث" --country sa --max-pages 3
  %(prog)s countries
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='الأوامر المتاحة')

    # أمر التحليل
    parser_analyze = subparsers.add_parser('analyze', help='تحليل صفحة واحدة')
    parser_analyze.add_argument('url', help='رابط الصفحة المراد تحليلها')

    # أمر البحث
    parser_search = subparsers.add_parser('search', help='البحث في جوجل')
    parser_search.add_argument('query', help='كلمة أو جملة البحث')
    parser_search.add_argument('--country', '-c', default='us', help='كود الدولة (eg, sa, ae, us, etc.)')

    # أمر البحث والتحليل
    parser_search_analyze = subparsers.add_parser('search-analyze', help='البحث وتحليل النتائج')
    parser_search_analyze.add_argument('query', help='كلمة أو جملة البحث')
    parser_search_analyze.add_argument('--country', '-c', default='us', help='كود الدولة')
    parser_search_analyze.add_argument('--max-pages', '-m', type=int, default=5, help='عدد الصفحات المراد تحليلها')

    # أمر عرض الدول
    parser_countries = subparsers.add_parser('countries', help='عرض قائمة الدول المدعومة')

    args = parser.parse_args()

    # إنشاء كائن العرض
    display = ResultDisplay()

    # تنفيذ الأمر المناسب
    if args.command == 'analyze':
        analyze_page(args.url, display)

    elif args.command == 'search':
        search_google(args.query, args.country, display)

    elif args.command == 'search-analyze':
        search_and_analyze(args.query, args.country, display, args.max_pages)

    elif args.command == 'countries':
        display.console.print("\n[bold cyan]🌍 الدول المدعومة:[/bold cyan]\n")
        countries = CountryHelper.list_countries()
        for code, name_ar, name_en in sorted(countries, key=lambda x: x[1]):
            display.console.print(f"  [green]{code}[/green]: {name_ar} ({name_en})")
        display.console.print()

    else:
        parser.print_help()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nتم إيقاف البرنامج بواسطة المستخدم")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ خطأ غير متوقع: {str(e)}")
        sys.exit(1)
