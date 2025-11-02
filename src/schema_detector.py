"""
كاشف Schema - كشف وتحليل Schema Markup (JSON-LD, Microdata, RDFa)
"""
from bs4 import BeautifulSoup
import json
import re


class SchemaDetector:
    def __init__(self, html_content):
        self.soup = BeautifulSoup(html_content, 'lxml')

    def detect(self):
        """كشف جميع أنواع Schema"""
        return {
            'json_ld': self._detect_json_ld(),
            'microdata': self._detect_microdata(),
            'rdfa': self._detect_rdfa(),
            'summary': self._get_summary()
        }

    def _detect_json_ld(self):
        """كشف JSON-LD Schema"""
        json_ld_scripts = []
        schemas = []

        # البحث عن script tags بنوع application/ld+json
        for script in self.soup.find_all('script', type='application/ld+json'):
            try:
                content = script.string
                if content:
                    schema_data = json.loads(content)
                    schemas.append(schema_data)
                    json_ld_scripts.append({
                        'type': schema_data.get('@type', 'Unknown'),
                        'context': schema_data.get('@context', ''),
                        'data': schema_data
                    })
            except json.JSONDecodeError:
                continue

        return {
            'found': len(json_ld_scripts) > 0,
            'count': len(json_ld_scripts),
            'schemas': json_ld_scripts,
            'types': list(set([s['type'] for s in json_ld_scripts]))
        }

    def _detect_microdata(self):
        """كشف Microdata Schema"""
        microdata_items = []

        # البحث عن عناصر بها itemscope
        for item in self.soup.find_all(attrs={'itemscope': True}):
            item_type = item.get('itemtype', '')
            properties = {}

            # جمع جميع itemprop داخل هذا العنصر
            for prop in item.find_all(attrs={'itemprop': True}):
                prop_name = prop.get('itemprop')
                prop_value = self._get_microdata_value(prop)
                properties[prop_name] = prop_value

            if item_type:
                microdata_items.append({
                    'type': item_type.split('/')[-1] if '/' in item_type else item_type,
                    'full_type': item_type,
                    'properties': properties
                })

        return {
            'found': len(microdata_items) > 0,
            'count': len(microdata_items),
            'items': microdata_items,
            'types': list(set([item['type'] for item in microdata_items]))
        }

    def _detect_rdfa(self):
        """كشف RDFa Schema"""
        rdfa_items = []

        # البحث عن عناصر بها vocab و typeof
        for item in self.soup.find_all(attrs={'typeof': True}):
            typeof = item.get('typeof', '')
            vocab = item.get('vocab', '')
            properties = {}

            # جمع جميع property داخل هذا العنصر
            for prop in item.find_all(attrs={'property': True}):
                prop_name = prop.get('property')
                prop_value = self._get_rdfa_value(prop)
                properties[prop_name] = prop_value

            rdfa_items.append({
                'type': typeof,
                'vocab': vocab,
                'properties': properties
            })

        return {
            'found': len(rdfa_items) > 0,
            'count': len(rdfa_items),
            'items': rdfa_items,
            'types': list(set([item['type'] for item in rdfa_items]))
        }

    def _get_microdata_value(self, element):
        """استخراج قيمة Microdata من العنصر"""
        # تحقق من content attribute
        if element.get('content'):
            return element.get('content')

        # تحقق من href للروابط
        if element.name == 'a' and element.get('href'):
            return element.get('href')

        # تحقق من src للصور
        if element.name == 'img' and element.get('src'):
            return element.get('src')

        # القيمة النصية
        return element.get_text(strip=True)

    def _get_rdfa_value(self, element):
        """استخراج قيمة RDFa من العنصر"""
        # تحقق من content attribute
        if element.get('content'):
            return element.get('content')

        # تحقق من resource attribute
        if element.get('resource'):
            return element.get('resource')

        # القيمة النصية
        return element.get_text(strip=True)

    def _get_summary(self):
        """ملخص لجميع Schema المكتشفة"""
        json_ld = self._detect_json_ld()
        microdata = self._detect_microdata()
        rdfa = self._detect_rdfa()

        all_types = []
        if json_ld['found']:
            all_types.extend(json_ld['types'])
        if microdata['found']:
            all_types.extend(microdata['types'])
        if rdfa['found']:
            all_types.extend(rdfa['types'])

        has_schema = json_ld['found'] or microdata['found'] or rdfa['found']

        return {
            'has_schema': has_schema,
            'total_schemas': json_ld['count'] + microdata['count'] + rdfa['count'],
            'formats': {
                'json_ld': json_ld['found'],
                'microdata': microdata['found'],
                'rdfa': rdfa['found']
            },
            'all_types': list(set(all_types)),
            'status': '✓' if has_schema else '⚠️  لا يوجد Schema Markup'
        }


class SchemaValidator:
    """التحقق من صحة Schema"""

    COMMON_TYPES = [
        'Organization', 'Person', 'Article', 'BlogPosting', 'NewsArticle',
        'Product', 'Offer', 'Review', 'Rating', 'Event', 'Place',
        'LocalBusiness', 'WebSite', 'WebPage', 'BreadcrumbList',
        'VideoObject', 'ImageObject', 'Recipe', 'FAQPage', 'HowTo'
    ]

    @staticmethod
    def get_schema_recommendations(detected_types):
        """توصيات بناءً على الأنواع المكتشفة"""
        recommendations = []

        # توصيات عامة
        if 'WebSite' not in detected_types:
            recommendations.append('يُفضل إضافة WebSite Schema للموقع')

        if 'Organization' not in detected_types and 'Person' not in detected_types:
            recommendations.append('يُفضل إضافة Organization أو Person Schema')

        if 'BreadcrumbList' not in detected_types:
            recommendations.append('يُفضل إضافة BreadcrumbList Schema للتنقل')

        return recommendations
