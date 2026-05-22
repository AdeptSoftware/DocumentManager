# paragraph.py
from word.abstract.format   import AbstractFormat
from word.abstract.font     import AbstractFont
from typing                 import Tuple, Iterator


class AbstractParagraph:
    @property
    def parent(self):
        raise NotImplementedError()

    @property
    def text(self) -> str:
        raise NotImplementedError()

    @property
    def fonts(self) -> Tuple[AbstractFont]:
        raise NotImplementedError()

    @property
    def format(self) -> AbstractFormat:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "text":         self.text,
            "parent":       self.parent is not None,
            "fonts":        [ f.json() for f in self.fonts ],
            "format":       self.format.json()
        }

    def replace(self, text: str, start: int, end: int) -> AbstractFont:
        f_pos = 0
        flag  = False
        for font in self.fonts:
            f_text = font.text
            f_len  = len(f_text)
            if not flag:
                # Поиск первого объекта, в котором есть начало текста
                if f_pos <= start < f_pos + f_len:
                    string = f_text[:start-f_pos] + text
                    if end < f_pos + f_len:
                        string += f_text[end-f_pos:]
                    font.text = string
                    flag = True

                    if end < f_pos + f_len:
                        return font
            else:
                # Поиск следующего объекта, в котором есть конец текста
                if f_pos <= end < f_pos + f_len:
                    font.text = f_text[end-f_pos:]
                    return font
                font.delete()
            f_pos += f_len
        return None

    def range(self, index_start: int, index_end: int, skip=0, pos=0) -> Iterator[Tuple[AbstractFont, str, int, int]]:
        for index, font in enumerate(self.fonts[skip:]):
            text  = font.text
            count = len(text)
            # Пересечение диапазонов значений
            if max(pos, index_start) < min(pos + count, index_end):
                yield font, text, pos, skip+index
            elif pos >= index_end:
                break
            pos += count

    def has_image(self) -> bool:
        raise NotImplementedError()

    def insert_paragraph_before(self, text: str):
        raise NotImplementedError()

    def insert_paragraph_after(self, text: str):
        raise NotImplementedError()

    def remove(self):
        raise NotImplementedError()

    def prev(self) -> AbstractParagraph | None:
        raise NotImplementedError()

    def next(self) -> AbstractParagraph | None:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    @text.setter
    def text(self, value: str):
        raise NotImplementedError()