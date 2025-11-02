"""
كاشف التقنيات - كشف لغات البرمجة والأطر والتقنيات المستخدمة
"""
from bs4 import BeautifulSoup
import re


class TechDetector:
    def __init__(self, html_content, headers, url):
        self.soup = BeautifulSoup(html_content, 'lxml')
        self.headers = headers
        self.url = url
        self.html_content = html_content

    def detect(self):
        """كشف جميع التقنيات"""
        return {
            'server': self._detect_server(),
            'cms': self._detect_cms(),
            'frameworks': self._detect_frameworks(),
            'programming_languages': self._detect_programming_languages(),
            'analytics': self._detect_analytics(),
            'cdn': self._detect_cdn(),
            'security': self._detect_security(),
        }

    def _detect_server(self):
        """كشف معلومات السيرفر"""
        server = self.headers.get('Server', 'Unknown')
        powered_by = self.headers.get('X-Powered-By', None)

        return {
            'server': server,
            'powered_by': powered_by,
            'detected': server != 'Unknown'
        }

    def _detect_cms(self):
        """كشف أنظمة إدارة المحتوى (CMS)"""
        cms_signatures = {
            'WordPress': [
                r'/wp-content/',
                r'/wp-includes/',
                r'wp-json',
                r'<meta name="generator" content="WordPress',
            ],
            'Joomla': [
                r'/components/com_',
                r'/media/jui/',
                r'Joomla!',
            ],
            'Drupal': [
                r'/sites/default/',
                r'Drupal.settings',
                r'/misc/drupal.js',
            ],
            'Magento': [
                r'/skin/frontend/',
                r'Mage.Cookies',
                r'/js/mage/',
            ],
            'Shopify': [
                r'cdn.shopify.com',
                r'Shopify.theme',
            ],
            'Wix': [
                r'static.wixstatic.com',
                r'parastorage.com',
            ],
            'Squarespace': [
                r'squarespace.com',
                r'static1.squarespace.com',
            ],
            'PrestaShop': [
                r'/themes/default-bootstrap/',
                r'prestashop',
            ],
            'OpenCart': [
                r'catalog/view/theme/',
                r'route=common/home',
            ],
            'Blogger': [
                r'blogger.com',
                r'blogspot.com',
            ],
            'Ghost': [
                r'ghost.io',
                r'/ghost/api/',
            ],
        }

        detected_cms = []
        for cms_name, signatures in cms_signatures.items():
            for signature in signatures:
                if re.search(signature, self.html_content, re.IGNORECASE):
                    detected_cms.append(cms_name)
                    break

        # من meta generator
        generator = self.soup.find('meta', attrs={'name': 'generator'})
        if generator:
            content = generator.get('content', '')
            for cms_name in cms_signatures.keys():
                if cms_name.lower() in content.lower():
                    if cms_name not in detected_cms:
                        detected_cms.append(cms_name)

        return {
            'detected': detected_cms,
            'count': len(detected_cms),
            'primary': detected_cms[0] if detected_cms else None
        }

    def _detect_frameworks(self):
        """كشف أطر العمل (Frameworks)"""
        frameworks = {
            'React': [r'react', r'_react', r'data-reactroot'],
            'Vue.js': [r'vue\.js', r'[v-]', r'__vue__'],
            'Angular': [r'ng-', r'angular', r'data-ng-'],
            'jQuery': [r'jquery', r'\$\('],
            'Bootstrap': [r'bootstrap', r'btn btn-'],
            'Tailwind CSS': [r'tailwind', r'tw-'],
            'Next.js': [r'next\.js', r'__NEXT_DATA__'],
            'Nuxt.js': [r'nuxt', r'__NUXT__'],
            'Laravel': [r'laravel_session', r'XSRF-TOKEN'],
            'Django': [r'csrfmiddlewaretoken', r'django'],
            'Flask': [r'session=\.', r'flask'],
            'Express': [r'express'],
            'ASP.NET': [r'__VIEWSTATE', r'asp\.net'],
            'Ruby on Rails': [r'rails', r'csrf-token'],
        }

        detected_frameworks = []
        for framework_name, signatures in frameworks.items():
            for signature in signatures:
                if re.search(signature, self.html_content, re.IGNORECASE):
                    detected_frameworks.append(framework_name)
                    break

        return {
            'detected': detected_frameworks,
            'count': len(detected_frameworks)
        }

    def _detect_programming_languages(self):
        """كشف لغات البرمجة المستخدمة"""
        languages = []

        # من headers
        if 'X-Powered-By' in self.headers:
            powered_by = self.headers['X-Powered-By'].lower()
            if 'php' in powered_by:
                languages.append('PHP')
            if 'asp.net' in powered_by:
                languages.append('ASP.NET')

        # من content
        if re.search(r'\.php', self.html_content):
            if 'PHP' not in languages:
                languages.append('PHP')

        if re.search(r'\.jsp', self.html_content):
            languages.append('Java/JSP')

        if re.search(r'\.aspx', self.html_content):
            if 'ASP.NET' not in languages:
                languages.append('ASP.NET')

        if re.search(r'\.py', self.html_content):
            languages.append('Python')

        # من CMS/Framework
        cms_result = self._detect_cms()
        if cms_result['primary'] in ['WordPress', 'Drupal', 'Joomla', 'Magento', 'PrestaShop']:
            if 'PHP' not in languages:
                languages.append('PHP')

        # JavaScript دائماً موجود في المواقع الحديثة
        if self.soup.find('script'):
            languages.append('JavaScript')

        return {
            'detected': languages,
            'count': len(languages)
        }

    def _detect_analytics(self):
        """كشف أدوات التحليلات"""
        analytics = {
            'Google Analytics': [r'google-analytics\.com', r'gtag\(', r'ga\('],
            'Google Tag Manager': [r'googletagmanager\.com/gtm\.js'],
            'Facebook Pixel': [r'facebook\.net/.*fbevents\.js', r'fbq\('],
            'Hotjar': [r'hotjar\.com', r'hjid'],
            'Mixpanel': [r'mixpanel\.com'],
            'Segment': [r'segment\.com', r'analytics\.js'],
            'Matomo (Piwik)': [r'matomo', r'piwik'],
            'Yandex Metrica': [r'metrika\.yandex', r'ym\('],
            'Adobe Analytics': [r'omniture', r'adobe.*analytics'],
        }

        detected_analytics = []
        for tool_name, signatures in analytics.items():
            for signature in signatures:
                if re.search(signature, self.html_content, re.IGNORECASE):
                    detected_analytics.append(tool_name)
                    break

        return {
            'detected': detected_analytics,
            'count': len(detected_analytics)
        }

    def _detect_cdn(self):
        """كشف شبكات توصيل المحتوى (CDN)"""
        cdn_patterns = {
            'Cloudflare': [r'cloudflare', r'__cfduid'],
            'Amazon CloudFront': [r'cloudfront\.net'],
            'Fastly': [r'fastly\.net'],
            'Akamai': [r'akamai'],
            'MaxCDN': [r'maxcdn\.com'],
            'KeyCDN': [r'keycdn\.com'],
            'StackPath': [r'stackpath\.bootstrapcdn\.com'],
            'jsDelivr': [r'jsdelivr\.net'],
            'cdnjs': [r'cdnjs\.cloudflare\.com'],
            'Google CDN': [r'ajax\.googleapis\.com'],
        }

        detected_cdn = []
        for cdn_name, patterns in cdn_patterns.items():
            for pattern in patterns:
                if re.search(pattern, self.html_content, re.IGNORECASE):
                    detected_cdn.append(cdn_name)
                    break

        # من headers
        if 'CF-RAY' in self.headers:
            if 'Cloudflare' not in detected_cdn:
                detected_cdn.append('Cloudflare')

        return {
            'detected': detected_cdn,
            'count': len(detected_cdn)
        }

    def _detect_security(self):
        """كشف تقنيات الأمان"""
        security = {
            'has_https': self.url.startswith('https://'),
            'security_headers': {},
            'ssl_info': {}
        }

        # فحص Security Headers
        security_headers = [
            'Strict-Transport-Security',
            'Content-Security-Policy',
            'X-Frame-Options',
            'X-Content-Type-Options',
            'X-XSS-Protection',
            'Referrer-Policy',
            'Permissions-Policy'
        ]

        for header in security_headers:
            if header in self.headers:
                security['security_headers'][header] = self.headers[header]

        security['security_score'] = len(security['security_headers'])

        return security


class TechFormatter:
    """تنسيق وعرض التقنيات المكتشفة"""

    @staticmethod
    def format_tech_stack(tech_data):
        """تنسيق مجموعة التقنيات"""
        stack = {
            'Frontend': [],
            'Backend': [],
            'Infrastructure': [],
            'Analytics': []
        }

        # Frontend
        if tech_data['frameworks']['detected']:
            stack['Frontend'].extend(tech_data['frameworks']['detected'])

        # Backend
        if tech_data['cms']['detected']:
            stack['Backend'].extend(tech_data['cms']['detected'])
        if tech_data['programming_languages']['detected']:
            stack['Backend'].extend(tech_data['programming_languages']['detected'])
        if tech_data['server']['server'] != 'Unknown':
            stack['Backend'].append(f"Server: {tech_data['server']['server']}")

        # Infrastructure
        if tech_data['cdn']['detected']:
            stack['Infrastructure'].extend(tech_data['cdn']['detected'])

        # Analytics
        if tech_data['analytics']['detected']:
            stack['Analytics'].extend(tech_data['analytics']['detected'])

        return stack
