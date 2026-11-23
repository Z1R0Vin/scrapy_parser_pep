"""Подсчёт документов PEP по статусам."""

import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / 'results'


class PepParsePipeline:
    """Накапливает статусы PEP и сохраняет итоговую сводку."""

    def open_spider(self, spider):
        """Подготавливает счётчик перед обработкой документов."""
        RESULTS_DIR.mkdir(exist_ok=True)
        self.statuses = Counter()

    def process_item(self, item, spider):
        """Учитывает статус PEP и передаёт элемент на экспорт."""
        self.statuses[item['status']] += 1
        return item

    def close_spider(self, spider):
        """Записывает сводку после завершения обхода."""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        summary_filename = RESULTS_DIR / f'status_summary_{timestamp}.csv'

        with open(
            summary_filename, 'w', encoding='utf-8', newline=''
        ) as csv_file:
            csv_writer = csv.writer(csv_file)
            csv_writer.writerow(('Статус', 'Количество'))

            for status, count in sorted(self.statuses.items()):
                csv_writer.writerow((status, count))

            csv_writer.writerow(('Total', sum(self.statuses.values())))
