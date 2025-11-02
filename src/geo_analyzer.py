"""
محلل GEO - تحليل معايير الاستهداف الجغرافي واللغوي
"""
from bs4 import BeautifulSoup
import re


class GEOAnalyzer:
    def __init__(self, html_content, url):
        self.soup = BeautifulSoup(html_content, 'lxml')
        self.url = url
        self.html_content = html_content

    def analyze(self):
        """تحليل شامل لـ GEO"""
        return {
            'language': self._detect_language(),
            'hreflang': self._analyze_hreflang(),
            'content_language': self._analyze_content_language(),
            'geo_targeting': self._analyze_geo_targeting()
        }

    def _detect_language(self):
        """كشف اللغة المستخدمة في المحتوى"""
        # من HTML lang attribute
        html_tag = self.soup.find('html')
        html_lang = html_tag.get('lang', '') if html_tag else ''

        # من Meta tag
        meta_lang = self.soup.find('meta', attrs={'http-equiv': 'content-language'})
        meta_lang_content = meta_lang.get('content', '') if meta_lang else ''

        # كشف بسيط للغة من المحتوى (بناءً على الأحرف)
        detected_lang = self._simple_language_detection()

        return {
            'html_lang': html_lang,
            'meta_lang': meta_lang_content,
            'detected': detected_lang,
            'status': '✓' if html_lang else '⚠️  لا يوجد تحديد للغة في HTML'
        }

    def _simple_language_detection(self):
        """كشف بسيط للغة بناءً على الأحرف"""
        text = self.soup.get_text()[:1000]  # أول 1000 حرف

        # عد الأحرف من كل لغة
        arabic_chars = len(re.findall(r'[\u0600-\u06FF]', text))
        latin_chars = len(re.findall(r'[a-zA-Z]', text))
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
        cyrillic_chars = len(re.findall(r'[\u0400-\u04FF]', text))

        # تحديد اللغة الأكثر شيوعاً
        max_chars = max(arabic_chars, latin_chars, chinese_chars, cyrillic_chars)

        if max_chars == 0:
            return 'unknown'
        elif max_chars == arabic_chars:
            return 'ar'
        elif max_chars == chinese_chars:
            return 'zh'
        elif max_chars == cyrillic_chars:
            return 'ru'
        else:
            return 'en'  # افتراضي للأحرف اللاتينية

    def _analyze_hreflang(self):
        """تحليل Hreflang Tags"""
        hreflang_tags = []

        # البحث في link tags
        for link in self.soup.find_all('link', rel='alternate'):
            hreflang = link.get('hreflang')
            if hreflang:
                hreflang_tags.append({
                    'hreflang': hreflang,
                    'href': link.get('href', ''),
                    'type': 'link'
                })

        # البحث في HTTP headers (سيتم التعامل معه في fetcher)

        # التحقق من الأخطاء الشائعة
        warnings = []
        if len(hreflang_tags) > 0:
            # التحقق من x-default
            has_x_default = any(tag['hreflang'] == 'x-default' for tag in hreflang_tags)
            if not has_x_default:
                warnings.append('⚠️  يُفضل إضافة hreflang="x-default"')

            # التحقق من self-reference
            has_self_reference = any(self.url in tag['href'] for tag in hreflang_tags)
            if not has_self_reference:
                warnings.append('⚠️  يجب أن تشير الصفحة لنفسها في hreflang')

        return {
            'count': len(hreflang_tags),
            'tags': hreflang_tags,
            'warnings': warnings,
            'status': '✓' if len(hreflang_tags) > 0 else 'لا يوجد hreflang tags'
        }

    def _analyze_content_language(self):
        """تحليل إعدادات اللغة في المحتوى"""
        # البحث عن dir attribute
        html_tag = self.soup.find('html')
        text_direction = html_tag.get('dir', 'ltr') if html_tag else 'ltr'

        # البحث عن lang في العناصر المختلفة
        lang_elements = []
        for element in self.soup.find_all(attrs={'lang': True}):
            lang_elements.append({
                'tag': element.name,
                'lang': element.get('lang'),
                'text_preview': element.get_text(strip=True)[:50]
            })

        return {
            'direction': text_direction,
            'is_rtl': text_direction == 'rtl',
            'multilingual_elements': len(lang_elements),
            'elements': lang_elements[:10]  # أول 10 عناصر
        }

    def _analyze_geo_targeting(self):
        """تحليل الاستهداف الجغرافي"""
        geo_meta = {}

        # البحث عن geo meta tags
        geo_tags = [
            'geo.region',
            'geo.placename',
            'geo.position',
            'ICBM',
            'DC.title'
        ]

        for tag_name in geo_tags:
            tag = self.soup.find('meta', attrs={'name': tag_name})
            if tag:
                geo_meta[tag_name] = tag.get('content', '')

        return {
            'has_geo_tags': len(geo_meta) > 0,
            'tags': geo_meta,
            'status': '✓' if len(geo_meta) > 0 else 'لا يوجد استهداف جغرافي'
        }


class LanguageHelper:
    """مساعد للتعامل مع اللغات"""

    LANGUAGE_NAMES = {
        'ar': 'عربي',
        'en': 'English',
        'fr': 'Français',
        'es': 'Español',
        'de': 'Deutsch',
        'it': 'Italiano',
        'pt': 'Português',
        'ru': 'Русский',
        'zh-cn': '简体中文',
        'zh-tw': '繁體中文',
        'ja': '日本語',
        'ko': '한국어',
        'tr': 'Türkçe',
        'nl': 'Nederlands',
        'pl': 'Polski',
        'sv': 'Svenska',
        'da': 'Dansk',
        'fi': 'Suomi',
        'no': 'Norsk',
        'he': 'עברית',
        'hi': 'हिन्दी',
        'th': 'ไทย',
        'id': 'Bahasa Indonesia',
        'ms': 'Bahasa Melayu',
        'vi': 'Tiếng Việt',
        'uk': 'Українська',
        'cs': 'Čeština',
        'ro': 'Română',
        'el': 'Ελληνικά',
    }

    @staticmethod
    def get_language_name(code):
        """الحصول على اسم اللغة من الكود"""
        return LanguageHelper.LANGUAGE_NAMES.get(code.lower(), code.upper())
