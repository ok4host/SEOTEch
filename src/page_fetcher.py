"""
جالب الصفحات - جلب محتوى الصفحات مع Headers
"""
import requests
from urllib.parse import urlparse


class PageFetcher:
    def __init__(self, timeout=10):
        self.timeout = timeout
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'ar,en-US;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }

    def fetch(self, url):
        """
        جلب محتوى الصفحة
        :param url: رابط الصفحة
        :return: dict يحتوي على HTML و Headers
        """
        # التحقق من الرابط
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url

        try:
            response = requests.get(url, headers=self.headers, timeout=self.timeout, allow_redirects=True)
            response.raise_for_status()

            return {
                'success': True,
                'url': response.url,  # الرابط النهائي بعد التوجيهات
                'original_url': url,
                'status_code': response.status_code,
                'headers': dict(response.headers),
                'content': response.text,
                'encoding': response.encoding,
                'content_type': response.headers.get('Content-Type', ''),
                'content_length': len(response.content),
                'response_time': response.elapsed.total_seconds()
            }

        except requests.exceptions.Timeout:
            return {
                'success': False,
                'error': f'انتهت مهلة الاتصال ({self.timeout} ثانية)',
                'url': url
            }
        except requests.exceptions.ConnectionError:
            return {
                'success': False,
                'error': 'فشل الاتصال بالموقع',
                'url': url
            }
        except requests.exceptions.HTTPError as e:
            return {
                'success': False,
                'error': f'خطأ HTTP: {e.response.status_code}',
                'status_code': e.response.status_code,
                'url': url
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'خطأ غير متوقع: {str(e)}',
                'url': url
            }

    def fetch_multiple(self, urls, delay=1):
        """
        جلب عدة صفحات
        :param urls: قائمة الروابط
        :param delay: التأخير بين الطلبات (بالثواني)
        :return: قائمة بالنتائج
        """
        import time

        results = []
        for idx, url in enumerate(urls, 1):
            print(f'جاري جلب الصفحة {idx}/{len(urls)}: {url}')
            result = self.fetch(url)
            results.append(result)

            # تأخير بين الطلبات (ما عدا آخر طلب)
            if idx < len(urls) and delay > 0:
                time.sleep(delay)

        return results

    def check_robots_txt(self, url):
        """
        فحص ملف robots.txt
        :param url: رابط الموقع
        :return: محتوى robots.txt
        """
        parsed_url = urlparse(url)
        robots_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"

        try:
            response = requests.get(robots_url, timeout=5)
            if response.status_code == 200:
                return {
                    'found': True,
                    'content': response.text,
                    'url': robots_url
                }
            else:
                return {
                    'found': False,
                    'url': robots_url
                }
        except:
            return {
                'found': False,
                'url': robots_url
            }

    def check_sitemap(self, url):
        """
        فحص ملف sitemap.xml
        :param url: رابط الموقع
        :return: معلومات عن sitemap
        """
        parsed_url = urlparse(url)
        base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"

        # مواقع شائعة لـ sitemap
        sitemap_locations = [
            f"{base_url}/sitemap.xml",
            f"{base_url}/sitemap_index.xml",
            f"{base_url}/sitemap1.xml",
            f"{base_url}/post-sitemap.xml",
        ]

        found_sitemaps = []

        for sitemap_url in sitemap_locations:
            try:
                response = requests.get(sitemap_url, timeout=5)
                if response.status_code == 200 and 'xml' in response.headers.get('Content-Type', ''):
                    found_sitemaps.append({
                        'url': sitemap_url,
                        'size': len(response.content)
                    })
            except:
                continue

        return {
            'found': len(found_sitemaps) > 0,
            'sitemaps': found_sitemaps
        }
