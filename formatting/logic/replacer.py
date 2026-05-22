# replacer.py
from formatting.logic.regular_expression    import RegExp
from formatting.structures                  import TextCase
from word.abstract.paragraph                import AbstractParagraph
from enum                                   import IntEnum
import re

from word.structures import TextFont

# ======== ========= ========= ========= ========= ========= ========= =========
_REGEX_PARAGRAPH = r"(^\s*|\.\s*)(\w)"
_REGEX_WORD = r"(^\s*|\s+)(\w)"

def case_converter(case: TextCase, text: str):
    match case:
        case TextCase.DEFAULT:
            return re.sub(_REGEX_PARAGRAPH, lambda x: x.group(1) + x.group(2).upper(), text.lower())
        case TextCase.UPPER_CASE:
            return text.upper()
        case TextCase.LOWER_CASE:
            return text.lower()
        case TextCase.CAMEL_CASE:
            return re.sub(_REGEX_WORD, lambda x: x.group(1) + x.group(2).upper(), text.lower())
        case TextCase.SNAKE_CASE:
            return re.sub(_REGEX_WORD, lambda x: '_' * len(x.group(1)) + x.group(2), text.lower())
        case TextCase.KEBAB_CASE:
            return re.sub(_REGEX_WORD, lambda x: '-' * len(x.group(1)) + x.group(2), text.lower())
        case TextCase.SWAP_CASE:
            return text.swapcase()
        case _:
            raise ValueError(f"Unsupported TextCase: {data.dst.text_case}")

# ======== ========= ========= ========= ========= ========= ========= =========

def is_enabled_value(value):
    return value is not None and not (issubclass(type(value), IntEnum) and value == -1)

def update_attribute(obj, attribute, value):
    if is_enabled_value(value):
        setattr(obj, attribute, value)

def update_attributes(obj, struct: dict):
    for attribute, value in struct.items():
        update_attribute(obj, attribute, value)

# ======== ========= ========= ========= ========= ========= ========= =========


class Replacer:
    def __init__(self, paragraph: AbstractParagraph, regex: RegExp):
        self._paragraph = paragraph
        self._regex     = regex

    def regex(self):
        return self._regex

    def replace_case(self, case: TextCase):
        # Особенности: длина строк не меняется, параметры шрифта не меняются, изменяется стиль текста
        text = self._paragraph.text
        if text:
            if self._regex is not None and self._regex.has_nesting():
                for string, start, end in reversed(list(self._regex.groups())):
                    text = text[:start] + case_converter(case, string) + text[end:]
            else:
                text = case_converter(case, text)

            pos = len(text)
            for obj in reversed(self._paragraph.fonts):
                # Заменяем только стиль написания. Количество символов не меняется
                part  = obj.text
                count = len(part)
                value = text[pos-count:pos]
                pos  -= count

                if value != part:
                    obj.text = value

    def replace_text(self, text):
        # Особенности: изменение длины строк, часть шрифтов удаляется, часть разделяется (пограничные)
        if self._regex is not None and self._regex.has_nesting():
            for items, (start, end) in self._collect_fonts():
                if len(items) > 1:
                    font, string, pos, _ = items[-1]
                    if end-pos == len(string):
                        font.delete()
                    else:
                        value = string[end-pos:]
                        if string != value:
                            font.text = value

                font, string, pos, _ = items[0]
                value = string[:start-pos] + text + string[end-pos:]
                if string != value:
                    font.text = value

                for font, _, _, _ in items[1:-1]:
                    font.delete()

        elif not self._paragraph.has_image():
            self._paragraph.text = text

    def replace_font_attributes(self, data: TextFont):
        # Особенности: длина параграфа не меняется, часть шрифтов удаляется, часть разделяется (пограничные)
        struct = { k: v for k, v in data.json().items() if is_enabled_value(v) }
        if struct:
            if self._regex is not None and self._regex.has_nesting():
                for items, (start, end) in reversed(self._collect_fonts()):
                    font, string, pos, _ = items[0]
                    if pos != start:
                        font = font.split(start-pos)
                    update_attributes(font, struct)

                    if len(items) > 1:
                        font, string, pos, _ = items[-1]
                        if end != pos + len(string):
                            font.split(end-pos)
                            update_attributes(font, struct)

                    for font, _, _, _ in items[1:-1]:
                        update_attributes(font, struct)
            else:
                for font in self._paragraph.fonts:
                    update_attributes(font, struct)

    def _collect_fonts(self):
        result     = []
        index, pos = 0, 0
        for _, start, end in list(self._regex.groups()):
            items = list(self._paragraph.range(start, end, skip=index, pos=pos))
            result.append((items, (start, end)))
            _, _, pos, index = items[-1]
        return result
