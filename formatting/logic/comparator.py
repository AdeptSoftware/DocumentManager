# comparator.py - Класс для сравнивания параграфов по содержимому и формату
from word.abstract.paragraph                import AbstractParagraph
from formatting.structures                  import SourceFormat
from formatting.logic.regular_expression    import RegExp
from word.enums                             import *


class ParagraphComparator:
    def __init__(self, source: SourceFormat, regex: RegExp):
        self._source = source
        self._regex  = regex

    def check(self, paragraph: AbstractParagraph) -> bool:
        if not self._source.check_tables and not self._source.check_paragraphs:
            return False

        if not ((self._source.check_tables     and     paragraph.parent) or
                (self._source.check_paragraphs and not paragraph.parent)):
            return False

        if self._regex is not None and not self._regex.search(paragraph.text):
            return False

        if self._source.check_tables and paragraph.parent:
            if self._source.v_alignment != VerticalAlignment.AUTO:
                if paragraph.parent.v_alignment != self._source.v_alignment:
                    return False
            if self._source.text_direction != TextDirection.AUTO:
                if paragraph.parent.text_direction != self._source.text_direction:
                    return False

        if not self.compare(paragraph.format.json(), self._source.paragraph.json()):
            return False

        data = self._source.font.json()
        for font in paragraph.fonts:
            if self.compare(font.json(), data):
                return True
        return False

    @staticmethod
    def compare(dict1, dict2) -> bool:
        for key, value in dict2.items():
            if key not in dict1:
                raise KeyError(f"Key \"{key}\" not found!")
            if value is not None:
                if issubclass(type(value), IntEnum) and value == -1:
                    continue
                if isinstance(value, float):
                    if abs(dict1[key] - value) > 0.0035 * abs(value):
                        return False
                else:
                    if dict1[key] != value:
                        return False
        return True