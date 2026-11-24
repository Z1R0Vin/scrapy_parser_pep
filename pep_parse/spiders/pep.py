"""Паук для сбора сведений о документах PEP."""

import re

import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    """Обходит числовой индекс и страницы отдельных PEP."""

    name = "pep"
    allowed_domains = ('peps.python.org',)
    start_urls = ["https://peps.python.org/"]

    def parse(self, response):
        """Передаёт страницы PEP на разбор."""
        numerical_index = response.css(
            'a[href="numerical/"]::attr(href)'
        ).get()

        if numerical_index:
            yield response.follow(numerical_index, callback=self.parse)
            return

        pep_links = response.css(
            'table.pep-zero-table td:nth-child(2) a::attr(href)'
        ).getall()

        for pep_link in pep_links:
            yield response.follow(pep_link, callback=self.parse_pep)

    def parse_pep(self, response):
        """Возвращает номер, название и статус документа как Item."""
        pep_name = response.css('h1.page-title::text').get().strip()

        pep_data = {
            'number': re.search(r'\d+', pep_name).group(),
            'name': pep_name,
            'status': response.css(
                'dt:contains("Status") + dd abbr::text'
            ).get().strip(),
        }

        yield PepParseItem(pep_data)
