"""Описание Item для хранения данных одного PEP-документа."""

import scrapy


class PepParseItem(scrapy.Item):
    """Хранит номер, название и текущий статус PEP."""

    number = scrapy.Field()
    name = scrapy.Field()
    status = scrapy.Field()
