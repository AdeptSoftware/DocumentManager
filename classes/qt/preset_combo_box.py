# preset_combo_box.py
from PyQt5.QtWidgets    import QComboBox
from enum               import IntEnum


class QPresetComboBox(QComboBox):
    def a_presetVerticalAlignment(self, special="[Без изменений]"):
        self.addItems([special, "Сверху", "По центру", "Снизу"])

    def a_presetHorizontalAlignment(self, special="[Без изменений]", justify=True):
        self.addItems([special, "Слева", "По центру", "Справа"] + (["По ширине"] if justify else []))

    def a_presetTextCase(self, special="[Без изменений]"):
        self.addItems([special, "Стандартный вид", "ВСЕ ПРОПИСНЫЕ", "все строчные", "Camel Case", "snake_case",
                                "kebab-case", "иЗМЕНИТЬ РЕГИСТР"])

    def a_presetTextDirection(self, special="[Без изменений]"):
        self.addItems([special, "Горизонтальное", "Верт. (слева)", "Верт. (справа)"])

    def a_presetTextAction(self, special="[Без изменений]"):
        self.addItems([special, "Добавить", "Удалить"])

    def a_presetOutlineLevel(self, special="[Без изменений]"):
        self.addItems([special, "Основной текст"] + [f"Уровень {i}" for i in range(1, 10)])

    def a_presetSpecialIndentType(self, special="[Без изменений]"):
        self.addItems([special, "Нет", "Отступ", "Выступ"])

    def a_presetLineSpacingRule(self, special="[Без изменений]"):
        self.addItems([special, "Одинарный", "1.5 строки", "Двойной", "Минимум", "Точно", "Множитель"])

    def setCurrentIndex(self, index):
        super().setCurrentIndex(index + 1)

    def currentIndex(self):
        return super().currentIndex() - 1
