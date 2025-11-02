"""
البحث في جوجل - البحث بكلمة معينة وجلب نتائج الصفحة الأولى
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus, urlparse
import time
import re


class GoogleSearch:
    def __init__(self, country='us', language='en', num_results=10):
        """
        البحث في جوجل
        :param country: كود الدولة (eg, sa, ae, us, uk, etc.)
        :param language: كود اللغة (ar, en, etc.)
        :param num_results: عدد النتائج المطلوبة (default: 10)
        """
        self.country = country
        self.language = language
        self.num_results = num_results
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': f'{language},en-US;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }

    def search(self, query):
        """
        البحث عن كلمة/جملة في جوجل
        :param query: الكلمة أو الجملة المراد البحث عنها
        :return: قائمة بنتائج البحث
        """
        search_url = self._build_search_url(query)

        try:
            response = requests.get(search_url, headers=self.headers, timeout=10)
            response.raise_for_status()

            return self._parse_search_results(response.text)
        except requests.RequestException as e:
            return {
                'success': False,
                'error': f'خطأ في الاتصال: {str(e)}',
                'results': []
            }

    def _build_search_url(self, query):
        """بناء رابط البحث في جوجل"""
        encoded_query = quote_plus(query)

        # بناء الرابط مع المعاملات
        url = f'https://www.google.com/search?q={encoded_query}'
        url += f'&gl={self.country}'  # الدولة المستهدفة
        url += f'&hl={self.language}'  # اللغة
        url += f'&num={self.num_results}'  # عدد النتائج

        return url

    def _parse_search_results(self, html_content):
        """استخراج نتائج البحث من HTML"""
        soup = BeautifulSoup(html_content, 'lxml')
        results = []

        # البحث عن نتائج البحث العضوية
        # جوجل يستخدم divs مع class="g" للنتائج
        search_results = soup.find_all('div', class_='g')

        for idx, result in enumerate(search_results[:self.num_results], 1):
            try:
                # العنوان والرابط
                title_element = result.find('h3')
                link_element = result.find('a')

                if not title_element or not link_element:
                    continue

                title = title_element.get_text(strip=True)
                url = link_element.get('href', '')

                # تنظيف الرابط
                if url.startswith('/url?q='):
                    url = url.split('/url?q=')[1].split('&')[0]

                # الوصف
                description = ''
                desc_elements = result.find_all('div', class_=['VwiC3b', 'lyLwlc'])
                for desc_elem in desc_elements:
                    description += desc_elem.get_text(strip=True) + ' '
                description = description.strip()

                # معلومات إضافية
                domain = urlparse(url).netloc

                results.append({
                    'position': idx,
                    'title': title,
                    'url': url,
                    'domain': domain,
                    'description': description,
                    'snippet': description[:200] + '...' if len(description) > 200 else description
                })

            except Exception as e:
                # تجاوز النتائج التي بها مشاكل
                continue

        return {
            'success': True,
            'query': soup.find('input', {'name': 'q'}).get('value', '') if soup.find('input', {'name': 'q'}) else '',
            'total_results': len(results),
            'country': self.country,
            'language': self.language,
            'results': results
        }

    def get_serp_features(self, html_content):
        """كشف ميزات SERP (Featured Snippets, People Also Ask, etc.)"""
        soup = BeautifulSoup(html_content, 'lxml')
        features = {
            'featured_snippet': False,
            'people_also_ask': False,
            'knowledge_graph': False,
            'local_pack': False,
            'image_pack': False,
            'video_carousel': False,
            'related_searches': False
        }

        # Featured Snippet
        if soup.find('div', class_=re.compile(r'featured|xpdopen')):
            features['featured_snippet'] = True

        # People Also Ask
        if soup.find('div', class_=re.compile(r'related-question')):
            features['people_also_ask'] = True

        # Knowledge Graph
        if soup.find('div', class_=re.compile(r'knowledge|kp-wholepage')):
            features['knowledge_graph'] = True

        # Local Pack
        if soup.find('div', class_=re.compile(r'local-results')):
            features['local_pack'] = True

        # Related Searches
        if soup.find('div', id='brs') or soup.find('div', class_=re.compile(r'related-searches')):
            features['related_searches'] = True

        return features


class CountryHelper:
    """مساعد للتعامل مع الدول"""

    COUNTRIES = {
        'eg': {'name': 'مصر', 'name_en': 'Egypt', 'language': 'ar'},
        'sa': {'name': 'السعودية', 'name_en': 'Saudi Arabia', 'language': 'ar'},
        'ae': {'name': 'الإمارات', 'name_en': 'UAE', 'language': 'ar'},
        'kw': {'name': 'الكويت', 'name_en': 'Kuwait', 'language': 'ar'},
        'qa': {'name': 'قطر', 'name_en': 'Qatar', 'language': 'ar'},
        'bh': {'name': 'البحرين', 'name_en': 'Bahrain', 'language': 'ar'},
        'om': {'name': 'عمان', 'name_en': 'Oman', 'language': 'ar'},
        'jo': {'name': 'الأردن', 'name_en': 'Jordan', 'language': 'ar'},
        'lb': {'name': 'لبنان', 'name_en': 'Lebanon', 'language': 'ar'},
        'iq': {'name': 'العراق', 'name_en': 'Iraq', 'language': 'ar'},
        'sy': {'name': 'سوريا', 'name_en': 'Syria', 'language': 'ar'},
        'ps': {'name': 'فلسطين', 'name_en': 'Palestine', 'language': 'ar'},
        'ye': {'name': 'اليمن', 'name_en': 'Yemen', 'language': 'ar'},
        'ly': {'name': 'ليبيا', 'name_en': 'Libya', 'language': 'ar'},
        'tn': {'name': 'تونس', 'name_en': 'Tunisia', 'language': 'ar'},
        'dz': {'name': 'الجزائر', 'name_en': 'Algeria', 'language': 'ar'},
        'ma': {'name': 'المغرب', 'name_en': 'Morocco', 'language': 'ar'},
        'us': {'name': 'أمريكا', 'name_en': 'United States', 'language': 'en'},
        'gb': {'name': 'بريطانيا', 'name_en': 'United Kingdom', 'language': 'en'},
        'ca': {'name': 'كندا', 'name_en': 'Canada', 'language': 'en'},
        'au': {'name': 'أستراليا', 'name_en': 'Australia', 'language': 'en'},
        'de': {'name': 'ألمانيا', 'name_en': 'Germany', 'language': 'de'},
        'fr': {'name': 'فرنسا', 'name_en': 'France', 'language': 'fr'},
        'es': {'name': 'إسبانيا', 'name_en': 'Spain', 'language': 'es'},
        'it': {'name': 'إيطاليا', 'name_en': 'Italy', 'language': 'it'},
        'tr': {'name': 'تركيا', 'name_en': 'Turkey', 'language': 'tr'},
        'in': {'name': 'الهند', 'name_en': 'India', 'language': 'en'},
    }

    @staticmethod
    def get_country_name(code):
        """الحصول على اسم الدولة من الكود"""
        country = CountryHelper.COUNTRIES.get(code.lower(), {})
        return country.get('name', code.upper())

    @staticmethod
    def get_country_language(code):
        """الحصول على اللغة الافتراضية للدولة"""
        country = CountryHelper.COUNTRIES.get(code.lower(), {})
        return country.get('language', 'en')

    @staticmethod
    def list_countries():
        """قائمة بجميع الدول المدعومة"""
        return [(code, info['name'], info['name_en'])
                for code, info in CountryHelper.COUNTRIES.items()]


class SERPAnalyzer:
    """تحليل صفحة نتائج البحث (SERP)"""

    def __init__(self, search_results):
        self.results = search_results

    def analyze(self):
        """تحليل شامل لنتائج البحث"""
        if not self.results['success']:
            return {'error': 'فشل البحث'}

        results = self.results['results']

        return {
            'total_results': len(results),
            'domains': self._analyze_domains(results),
            'title_length': self._analyze_title_lengths(results),
            'description_length': self._analyze_description_lengths(results),
            'top_domains': self._get_top_domains(results),
            'competition_level': self._estimate_competition(results)
        }

    def _analyze_domains(self, results):
        """تحليل النطاقات في النتائج"""
        domains = {}
        for result in results:
            domain = result['domain']
            if domain not in domains:
                domains[domain] = {'count': 0, 'positions': []}
            domains[domain]['count'] += 1
            domains[domain]['positions'].append(result['position'])

        return domains

    def _analyze_title_lengths(self, results):
        """تحليل أطوال العناوين"""
        lengths = [len(r['title']) for r in results]
        return {
            'min': min(lengths) if lengths else 0,
            'max': max(lengths) if lengths else 0,
            'avg': sum(lengths) / len(lengths) if lengths else 0
        }

    def _analyze_description_lengths(self, results):
        """تحليل أطوال الأوصاف"""
        lengths = [len(r['description']) for r in results]
        return {
            'min': min(lengths) if lengths else 0,
            'max': max(lengths) if lengths else 0,
            'avg': sum(lengths) / len(lengths) if lengths else 0
        }

    def _get_top_domains(self, results):
        """الحصول على أكثر النطاقات ظهوراً"""
        domains = self._analyze_domains(results)
        sorted_domains = sorted(domains.items(),
                              key=lambda x: (x[1]['count'], -min(x[1]['positions'])),
                              reverse=True)
        return sorted_domains[:5]

    def _estimate_competition(self, results):
        """تقدير مستوى المنافسة"""
        unique_domains = len(set(r['domain'] for r in results))

        if unique_domains >= 9:
            return 'عالية جداً'
        elif unique_domains >= 7:
            return 'عالية'
        elif unique_domains >= 5:
            return 'متوسطة'
        else:
            return 'منخفضة'
