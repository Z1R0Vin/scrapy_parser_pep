"""Поля данных отдельного документа PEP."""

import scrapy


class PepParseItem(scrapy.Item):
    """Представляет номер, название и статус PEP."""

    number = scrapy.Field()
    name = scrapy.Field()
    status = scrapy.Field()
