"""
محلل SEO - تحليل شامل لمعايير SEO للصفحة
"""
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import re


class SEOAnalyzer:
    def __init__(self, html_content, url):
        self.soup = BeautifulSoup(html_content, 'lxml')
        self.url = url
        self.domain = urlparse(url).netloc

    def analyze(self):
        """تحليل شامل لـ SEO"""
        return {
            'basic': self._analyze_basic_seo(),
            'meta_tags': self._analyze_meta_tags(),
            'headings': self._analyze_headings(),
            'images': self._analyze_images(),
            'links': self._analyze_links(),
            'social_media': self._analyze_social_media(),
            'performance': self._analyze_performance()
        }

    def _analyze_basic_seo(self):
        """تحليل أساسيات SEO"""
        title = self.soup.find('title')
        description = self.soup.find('meta', attrs={'name': 'description'})
        keywords = self.soup.find('meta', attrs={'name': 'keywords'})
        canonical = self.soup.find('link', attrs={'rel': 'canonical'})
        robots = self.soup.find('meta', attrs={'name': 'robots'})

        return {
            'title': {
                'content': title.text.strip() if title else None,
                'length': len(title.text.strip()) if title else 0,
                'status': self._check_title_length(title.text.strip() if title else '')
            },
            'meta_description': {
                'content': description.get('content', '') if description else None,
                'length': len(description.get('content', '')) if description else 0,
                'status': self._check_description_length(description.get('content', '') if description else '')
            },
            'meta_keywords': keywords.get('content', '') if keywords else None,
            'canonical': canonical.get('href', '') if canonical else None,
            'robots': robots.get('content', 'index, follow') if robots else 'index, follow'
        }

    def _analyze_meta_tags(self):
        """تحليل جميع Meta Tags"""
        meta_tags = []
        for meta in self.soup.find_all('meta'):
            tag_info = {'attributes': meta.attrs}
            if meta.get('name'):
                tag_info['name'] = meta.get('name')
                tag_info['content'] = meta.get('content', '')
            elif meta.get('property'):
                tag_info['property'] = meta.get('property')
                tag_info['content'] = meta.get('content', '')
            meta_tags.append(tag_info)
        return meta_tags

    def _analyze_headings(self):
        """تحليل بنية العناوين (H1-H6)"""
        headings = {}
        for i in range(1, 7):
            h_tags = self.soup.find_all(f'h{i}')
            headings[f'h{i}'] = {
                'count': len(h_tags),
                'content': [h.text.strip()[:100] for h in h_tags[:5]]  # أول 5 عناوين
            }

        # تحذيرات
        warnings = []
        if headings['h1']['count'] == 0:
            warnings.append('⚠️  لا يوجد H1 في الصفحة')
        elif headings['h1']['count'] > 1:
            warnings.append(f'⚠️  يوجد {headings["h1"]["count"]} عنوان H1 (يُفضل واحد فقط)')

        headings['warnings'] = warnings
        return headings

    def _analyze_images(self):
        """تحليل الصور و Alt Text"""
        images = self.soup.find_all('img')
        total_images = len(images)
        images_without_alt = [img.get('src', '') for img in images if not img.get('alt')]

        return {
            'total': total_images,
            'with_alt': total_images - len(images_without_alt),
            'without_alt': len(images_without_alt),
            'missing_alt_images': images_without_alt[:10],  # أول 10 صور
            'status': '✓' if len(images_without_alt) == 0 else '⚠️'
        }

    def _analyze_links(self):
        """تحليل الروابط الداخلية والخارجية"""
        links = self.soup.find_all('a', href=True)
        internal_links = []
        external_links = []

        for link in links:
            href = link.get('href', '')
            if not href or href.startswith('#'):
                continue

            absolute_url = urljoin(self.url, href)
            parsed_link = urlparse(absolute_url)

            if parsed_link.netloc == self.domain or not parsed_link.netloc:
                internal_links.append(absolute_url)
            else:
                external_links.append(absolute_url)

        return {
            'total': len(links),
            'internal': {
                'count': len(internal_links),
                'links': list(set(internal_links))[:20]  # أول 20 رابط فريد
            },
            'external': {
                'count': len(external_links),
                'links': list(set(external_links))[:20]
            }
        }

    def _analyze_social_media(self):
        """تحليل Open Graph و Twitter Cards"""
        og_tags = {}
        twitter_tags = {}

        # Open Graph
        for meta in self.soup.find_all('meta', property=re.compile(r'^og:')):
            property_name = meta.get('property', '').replace('og:', '')
            og_tags[property_name] = meta.get('content', '')

        # Twitter Cards
        for meta in self.soup.find_all('meta', attrs={'name': re.compile(r'^twitter:')}):
            name = meta.get('name', '').replace('twitter:', '')
            twitter_tags[name] = meta.get('content', '')

        return {
            'open_graph': og_tags,
            'twitter_cards': twitter_tags,
            'has_og': len(og_tags) > 0,
            'has_twitter': len(twitter_tags) > 0
        }

    def _analyze_performance(self):
        """تحليل أساسيات الأداء"""
        # حساب حجم HTML
        html_size = len(str(self.soup))

        # عدد الـ Scripts
        scripts = self.soup.find_all('script')
        external_scripts = [s for s in scripts if s.get('src')]

        # عدد الـ Stylesheets
        stylesheets = self.soup.find_all('link', rel='stylesheet')

        return {
            'html_size': html_size,
            'html_size_kb': round(html_size / 1024, 2),
            'scripts': {
                'total': len(scripts),
                'external': len(external_scripts)
            },
            'stylesheets': len(stylesheets)
        }

    def _check_title_length(self, title):
        """فحص طول العنوان"""
        length = len(title)
        if 30 <= length <= 60:
            return '✓ مثالي'
        elif length < 30:
            return '⚠️  قصير جداً'
        else:
            return '⚠️  طويل جداً'

    def _check_description_length(self, description):
        """فحص طول الوصف"""
        length = len(description)
        if 120 <= length <= 160:
            return '✓ مثالي'
        elif length < 120:
            return '⚠️  قصير جداً'
        else:
            return '⚠️  طويل جداً'
