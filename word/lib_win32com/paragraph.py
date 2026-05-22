# paragraph.py
from word.abstract.paragraph    import AbstractParagraph, AbstractFont, AbstractFormat
from word.lib_win32com.format   import Format
from word.lib_win32com.font     import Font
from word.lib_win32com.text     import prepare_text
from typing                     import Tuple

import re
_REGEX = re.compile(r"<w:t(?: .*?|)>(.*?)</w:t>")


class Paragraph(AbstractParagraph):
    def __init__(self, obj, parent):
        self._parent_object = parent
        self._object        = obj

    @property
    def parent(self):
        return self._parent_object

    @property
    def text(self) -> str:
        return prepare_text(self._object.Range)

    @property
    def fonts(self) -> Tuple[AbstractFont]:
        fonts       = []
        text        = self.text
        if text:
            rng     = self._object.Range
            xml     = rng.XML
            start   = rng.Start
            content = _REGEX.findall(xml)
            parts   = self._search_parts(content.copy(), text)
            if parts:
                for part in parts:
                    part    = part.split('\r', 1)[0]
                    r       = rng.Duplicate
                    r.Start = start
                    r.End   = start + len(part)
                    fonts.append(Font(r))
                    start   = r.End
                return tuple(fonts)
        fonts.append(Font(self._object.Range))
        return tuple(fonts)

    @staticmethod
    def _search_parts(content: list, text: str):
        parts = []
        ptr = text
        while content and ptr:
            part = content.pop(0)
            if ptr.startswith(part):
                parts.append(part)
                ptr = ptr.removeprefix(part)
            else:
                parts.clear()
                ptr = text
        if ptr:
            parts.clear()
        return parts

    @property
    def format(self) -> AbstractFormat:
        return Format(self._object.Format)

    # ======== ========= ========= ========= ========= ========= ========= =========

    def insert_paragraph_before(self, text: str):
        rng = self._object.Range.Duplicate
        if rng.InlineShapes.Count > 0:
            rng.InsertBefore(text)
            rng.End = rng.Start + len(text)
            rng.InsertParagraphAfter()
        else:
            if rng.Tables.Count > 0:
                rng.End -= 1
            rng.InsertParagraphBefore()
            rng.InsertBefore(text)

    def insert_paragraph_after(self, text: str):
        rng = self._object.Range.Duplicate

        if rng.InlineShapes.Count > 0:
            if rng.Tables.Count != 0:
                rng.InsertParagraphAfter()
                rng.InsertAfter(text)
            else:
                rng.InsertAfter(text)
                rng.InsertParagraphAfter()
        else:
            rng.End -= 1
            rng.InsertAfter(text)
            # Чтобы сохранить форматирование в конце абзаца
            rng.End -= len(text)
            rng.InsertParagraphAfter()

    def remove(self):
        rng = self._object.Range
        if self._parent_object and "\r\x07" in rng.Text: # последний параграф в ячейке
            rng.Text = ""
            p = self.prev()
            if p is not None:
                p.text = p.text + '\r\x07'
        else:
            rng.Delete()
        self._object = None

    def prev(self) -> AbstractParagraph | None:
        p = self._object.Previous()
        if p is not None:
            if self._parent_object: # Ищем параграфы из той же ячейки таблицы:
                if not p.Range.InRange(self._parent_object.element().Range):
                    return None
            else:
                while p is not None and p.Range.Tables.Count != 0:
                    p = p.Previous()
            return None if p is None else Paragraph(p, self._parent_object)
        return None

    def next(self) -> AbstractParagraph | None:
        p = self._object.Next()
        if p is not None:
            if self._parent_object:
                if not p.Range.InRange(self._parent_object.element().Range):
                    return None
            else:
                while p is not None and p.Range.Tables.Count != 0:
                    p = p.Next()
            return None if p is None else Paragraph(p, self._parent_object)
        return None

    def has_image(self) -> bool:
        return self._object.Range.InlineShapes.Count > 0

    # ======== ========= ========= ========= ========= ========= ========= =========

    @text.setter
    def text(self, value: str):
        # По какой-то причине происходит изменение формата, если использовать весь диапазон
        rng = self._object.Range
        rng.End -= 1
        rng.Text = value
