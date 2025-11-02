"""
عرض النتائج - عرض نتائج التحليل بشكل منسق وجميل
"""
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown
from rich import box
from rich.text import Text
import json


class ResultDisplay:
    def __init__(self):
        self.console = Console()

    def display_full_analysis(self, url, seo_data, geo_data, schema_data, tech_data):
        """عرض التحليل الكامل"""
        self.console.print()
        self.console.print(Panel.fit(
            f"[bold cyan]🔍 تحليل SEO & GEO الشامل[/bold cyan]\n[yellow]{url}[/yellow]",
            border_style="cyan"
        ))
        self.console.print()

        # SEO Analysis
        self._display_seo_analysis(seo_data)

        # GEO Analysis
        self._display_geo_analysis(geo_data)

        # Schema
        self._display_schema_analysis(schema_data)

        # Technologies
        self._display_tech_analysis(tech_data)

    def _display_seo_analysis(self, seo_data):
        """عرض تحليل SEO"""
        self.console.print("[bold green]📊 تحليل SEO الأساسي[/bold green]", style="bold")
        self.console.print("─" * 60)

        basic = seo_data['basic']

        # Title
        title_status = "✓" if basic['title']['status'] == '✓ مثالي' else "⚠️"
        self.console.print(f"  {title_status} [cyan]العنوان (Title):[/cyan] {basic['title']['content'][:80]}")
        self.console.print(f"     الطول: {basic['title']['length']} حرف - {basic['title']['status']}")

        # Meta Description
        if basic['meta_description']['content']:
            desc_status = "✓" if basic['meta_description']['status'] == '✓ مثالي' else "⚠️"
            self.console.print(f"  {desc_status} [cyan]الوصف (Description):[/cyan] {basic['meta_description']['content'][:80]}")
            self.console.print(f"     الطول: {basic['meta_description']['length']} حرف - {basic['meta_description']['status']}")
        else:
            self.console.print("  ❌ [red]الوصف (Description): غير موجود[/red]")

        # Canonical
        if basic['canonical']:
            self.console.print(f"  ✓ [cyan]Canonical URL:[/cyan] {basic['canonical']}")
        else:
            self.console.print("  ⚠️  [yellow]Canonical URL: غير محدد[/yellow]")

        # Robots
        self.console.print(f"  [cyan]Robots:[/cyan] {basic['robots']}")

        # Headings
        self.console.print()
        self.console.print("[bold green]📝 بنية العناوين (Headings)[/bold green]")
        self.console.print("─" * 60)

        headings = seo_data['headings']
        for i in range(1, 7):
            h_key = f'h{i}'
            count = headings[h_key]['count']
            if count > 0:
                self.console.print(f"  H{i}: {count} عنوان")
                if i <= 2 and headings[h_key]['content']:
                    for content in headings[h_key]['content'][:2]:
                        self.console.print(f"      • {content}")

        if headings['warnings']:
            self.console.print()
            for warning in headings['warnings']:
                self.console.print(f"  {warning}")

        # Images
        self.console.print()
        self.console.print("[bold green]🖼️  الصور (Images)[/bold green]")
        self.console.print("─" * 60)
        images = seo_data['images']
        self.console.print(f"  إجمالي الصور: {images['total']}")
        self.console.print(f"  {images['status']} صور مع Alt Text: {images['with_alt']}/{images['total']}")
        if images['without_alt'] > 0:
            self.console.print(f"  ⚠️  صور بدون Alt Text: {images['without_alt']}")

        # Links
        self.console.print()
        self.console.print("[bold green]🔗 الروابط (Links)[/bold green]")
        self.console.print("─" * 60)
        links = seo_data['links']
        self.console.print(f"  إجمالي الروابط: {links['total']}")
        self.console.print(f"  روابط داخلية: {links['internal']['count']}")
        self.console.print(f"  روابط خارجية: {links['external']['count']}")

        # Social Media
        self.console.print()
        self.console.print("[bold green]📱 وسائل التواصل الاجتماعي[/bold green]")
        self.console.print("─" * 60)
        social = seo_data['social_media']

        if social['has_og']:
            self.console.print("  ✓ [green]Open Graph: موجود[/green]")
            if 'title' in social['open_graph']:
                self.console.print(f"     عنوان: {social['open_graph']['title'][:60]}")
        else:
            self.console.print("  ⚠️  [yellow]Open Graph: غير موجود[/yellow]")

        if social['has_twitter']:
            self.console.print("  ✓ [green]Twitter Cards: موجود[/green]")
        else:
            self.console.print("  ⚠️  [yellow]Twitter Cards: غير موجود[/yellow]")

        self.console.print()

    def _display_geo_analysis(self, geo_data):
        """عرض تحليل GEO"""
        self.console.print("[bold blue]🌍 تحليل GEO (الاستهداف الجغرافي)[/bold blue]", style="bold")
        self.console.print("─" * 60)

        lang = geo_data['language']
        self.console.print(f"  {lang['status']}")
        if lang['html_lang']:
            self.console.print(f"  [cyan]لغة HTML:[/cyan] {lang['html_lang']}")
        if lang['detected']:
            self.console.print(f"  [cyan]لغة مكتشفة:[/cyan] {lang['detected']}")

        # Hreflang
        hreflang = geo_data['hreflang']
        self.console.print()
        if hreflang['count'] > 0:
            self.console.print(f"  ✓ [green]Hreflang Tags: {hreflang['count']} وسم[/green]")
            for tag in hreflang['tags'][:5]:
                self.console.print(f"     {tag['hreflang']}: {tag['href'][:50]}")
            if hreflang['warnings']:
                for warning in hreflang['warnings']:
                    self.console.print(f"  {warning}")
        else:
            self.console.print(f"  {hreflang['status']}")

        # Direction
        content_lang = geo_data['content_language']
        direction = "من اليمين لليسار (RTL)" if content_lang['is_rtl'] else "من اليسار لليمين (LTR)"
        self.console.print(f"  [cyan]اتجاه النص:[/cyan] {direction}")

        self.console.print()

    def _display_schema_analysis(self, schema_data):
        """عرض تحليل Schema"""
        self.console.print("[bold magenta]📋 تحليل Schema Markup[/bold magenta]", style="bold")
        self.console.print("─" * 60)

        summary = schema_data['summary']
        self.console.print(f"  {summary['status']}")

        if summary['has_schema']:
            self.console.print(f"  إجمالي Schema: {summary['total_schemas']}")

            if summary['formats']['json_ld']:
                json_ld = schema_data['json_ld']
                self.console.print(f"  ✓ [green]JSON-LD: {json_ld['count']} schema[/green]")
                self.console.print(f"     الأنواع: {', '.join(json_ld['types'])}")

            if summary['formats']['microdata']:
                microdata = schema_data['microdata']
                self.console.print(f"  ✓ [green]Microdata: {microdata['count']} item[/green]")
                self.console.print(f"     الأنواع: {', '.join(microdata['types'])}")

            if summary['formats']['rdfa']:
                rdfa = schema_data['rdfa']
                self.console.print(f"  ✓ [green]RDFa: {rdfa['count']} item[/green]")

        self.console.print()

    def _display_tech_analysis(self, tech_data):
        """عرض تحليل التقنيات"""
        self.console.print("[bold yellow]💻 التقنيات المستخدمة[/bold yellow]", style="bold")
        self.console.print("─" * 60)

        # Server
        server = tech_data['server']
        if server['detected']:
            self.console.print(f"  [cyan]Server:[/cyan] {server['server']}")
            if server['powered_by']:
                self.console.print(f"  [cyan]Powered By:[/cyan] {server['powered_by']}")

        # CMS
        cms = tech_data['cms']
        if cms['primary']:
            self.console.print(f"  [cyan]CMS:[/cyan] {cms['primary']}")

        # Frameworks
        frameworks = tech_data['frameworks']
        if frameworks['detected']:
            self.console.print(f"  [cyan]Frameworks:[/cyan] {', '.join(frameworks['detected'])}")

        # Programming Languages
        langs = tech_data['programming_languages']
        if langs['detected']:
            self.console.print(f"  [cyan]لغات البرمجة:[/cyan] {', '.join(langs['detected'])}")

        # CDN
        cdn = tech_data['cdn']
        if cdn['detected']:
            self.console.print(f"  [cyan]CDN:[/cyan] {', '.join(cdn['detected'])}")

        # Analytics
        analytics = tech_data['analytics']
        if analytics['detected']:
            self.console.print(f"  [cyan]Analytics:[/cyan] {', '.join(analytics['detected'])}")

        # Security
        security = tech_data['security']
        self.console.print()
        self.console.print(f"  [cyan]HTTPS:[/cyan] {'✓ مفعّل' if security['has_https'] else '❌ غير مفعّل'}")
        if security['security_headers']:
            self.console.print(f"  [cyan]Security Headers:[/cyan] {len(security['security_headers'])} header")

        self.console.print()

    def display_search_results(self, search_data):
        """عرض نتائج البحث في جوجل"""
        self.console.print()
        self.console.print(Panel.fit(
            f"[bold green]🔍 نتائج البحث في جوجل[/bold green]\n"
            f"[cyan]الكلمة:[/cyan] {search_data['query']}\n"
            f"[cyan]الدولة:[/cyan] {search_data['country']}\n"
            f"[cyan]النتائج:[/cyan] {search_data['total_results']}",
            border_style="green"
        ))
        self.console.print()

        table = Table(show_header=True, header_style="bold magenta", box=box.ROUNDED)
        table.add_column("#", style="dim", width=3)
        table.add_column("العنوان", style="cyan", width=40)
        table.add_column("الرابط", style="yellow", width=35)
        table.add_column("النطاق", style="green", width=20)

        for result in search_data['results']:
            table.add_row(
                str(result['position']),
                result['title'][:40],
                result['url'][:35],
                result['domain']
            )

        self.console.print(table)
        self.console.print()

    def display_error(self, message):
        """عرض رسالة خطأ"""
        self.console.print(f"\n[bold red]❌ خطأ:[/bold red] {message}\n")

    def display_success(self, message):
        """عرض رسالة نجاح"""
        self.console.print(f"\n[bold green]✓ {message}[/bold green]\n")

    def display_info(self, message):
        """عرض رسالة معلومات"""
        self.console.print(f"\n[bold cyan]ℹ️  {message}[/bold cyan]\n")
