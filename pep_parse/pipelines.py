"""Pipeline для подсчёта PEP по статусам и записи сводного CSV-файла."""

import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / 'results'


class PepParsePipeline:
    """Подсчитывает количество PEP в каждом статусе."""

    def open_spider(self, spider):
        """Создаёт папку результатов и подготавливает счётчик статусов."""
        RESULTS_DIR.mkdir(exist_ok=True)
        self.statuses = Counter()

    def process_item(self, item, spider):
        """Увеличивает счётчик статуса обработанного PEP и возвращает Item."""
        self.statuses[item['status']] += 1
        return item

    def close_spider(self, spider):
        """Создаёт CSV-файл со сводкой PEP по статусам."""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = RESULTS_DIR / f'status_summary_{timestamp}.csv'

        with open(filename, 'w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Статус', 'Количество'])

            for status, count in sorted(self.statuses.items()):
                writer.writerow([status, count])

            writer.writerow(['Total', sum(self.statuses.values())])
