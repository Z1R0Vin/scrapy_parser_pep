"""Spider Scrapy для сбора данных о документах PEP."""

import re

import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    """Собирает номера, названия и статусы всех PEP-документов."""

    name = "pep"
    allowed_domains = ["peps.python.org"]
    start_urls = ["https://peps.python.org/"]

    def parse(self, response):
        """Переходит к числовому индексу и собирает ссылки на PEP-страницы."""
        numerical_index = response.css(
            'a[href="numerical/"]::attr(href)'
        ).get()

        if numerical_index:
            yield response.follow(numerical_index, callback=self.parse)

        pep_links = response.css(
            'table.pep-zero-table td:nth-child(2) a::attr(href)'
        )

        for link in pep_links:
            yield response.follow(link, callback=self.parse_pep)

    def parse_pep(self, response):
        """Извлекает номер, название и статус с отдельной страницы PEP."""
        name = response.css('h1.page-title::text').get().strip()

        data = {
            'number': re.search(r'\d+', name).group(),
            'name': name,
            'status': response.css(
                'dt:contains("Status") + dd abbr::text'
            ).get().strip(),
        }

        yield PepParseItem(data)
