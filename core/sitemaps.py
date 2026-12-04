"""Mapa strony dla Google: /sitemap.xml (adres podac w Google Search Console i Bing Webmaster Tools)."""
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .seo_content import CITIES


class StaticViewSitemap(Sitemap):
    def items(self):
        pages = [('core:home', (), 1.0, 'monthly'), ('core:pricing', (), 0.9, 'monthly'),
                 ('core:cases', (), 0.8, 'monthly'), ('core:shop', (), 0.7, 'monthly'), ('core:wordpress', (), 0.7, 'monthly'),
                 ('core:faq', (), 0.6, 'monthly'), ('core:area', (), 0.6, 'monthly'), ('core:blog', (), 0.6, 'weekly')]
        pages += [('core:city', (c['slug'],), 0.8, 'monthly') for c in CITIES]
        pages += [('core:contract', (), 0.3, 'yearly'), ('core:privacy', (), 0.2, 'yearly')]
        return pages

    def location(self, item):
        return reverse(item[0], args=item[1])

    def priority(self, item):
        return item[2]

    def changefreq(self, item):
        return item[3]


class BlogSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.6

    def items(self):
        from .models import BlogPost
        return BlogPost.objects.filter(is_published=True)

    def lastmod(self, post):
        return post.updated_at


sitemaps = {'strony': StaticViewSitemap, 'blog': BlogSitemap}
