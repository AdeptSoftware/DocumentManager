# borders.py
from word.abstract.borders      import AbstractBorders, AbstractBorder
from word.lib_docx.constants    import WD_LINE_STYLE_MAP
from word.lib_docx.element      import Element, XMLElement
from word.color                 import Color
from word.enums                 import BorderPattern
from typing                     import Tuple


class Border(AbstractBorder, Element):
    def __init__(self, obj, styles):
        super().__init__(obj, styles)
        self._pattern   = None                                                                                          # type: BorderPattern
        self._color     = None                                                                                          # type: int
        self._width     = None                                                                                          # type: float

        if obj is not None:
            self._read()

    def _read(self):
        res             = self._get(self._object, "w:val", "w:color", "w:sz")
        self._pattern   = self._string2pattern(res[0])
        self._color     = int(Color.fromHex(res[1])) if res[1] is not None and res[1] != "auto" else self._styles.color
        self._width     = self._styles.width if res[2] is None else int(res[2]) / 8.0

    @staticmethod
    def _string2pattern(string) -> BorderPattern:
        if string is None:
            return self._styles.pattern
        return WD_LINE_STYLE_MAP.get(string)

    @staticmethod
    def fromStyle(parent, data):


        obj             = Border(None, data)
        obj._pattern    = data.pattern
        obj._color      = data.color
        obj._width      = data.width
        return obj

    # ======== ========= ========= ========= ========= ========= ========= =========

    @property
    def pattern(self) -> BorderPattern:
        return self._pattern

    @property
    def color(self) -> Color:
        return self._color

    @property
    def width(self) -> float:
        return self._width

    # ======== ========= ========= ========= ========= ========= ========= =========

    @pattern.setter
    def pattern(self, value: BorderPattern):
        self._set(self._object, "w:val", WD_LINE_STYLE_MAP.key(value))
        self._pattern = value

    @color.setter
    def color(self, argb: int):
        self._set(self._object, "w:color", str(Color.fromARGB(argb)))
        self._color = argb

    @width.setter
    def width(self, value: float):
        self._set(self._object, "w:sz", str(value * 8.0))
        self._width = value


class Borders(AbstractBorders, Element):
    def __init__(self, obj, styles):
        super().__init__(obj, styles)
        self._left      = None                                                                                          # type: Border
        self._top       = None                                                                                          # type: Border
        self._right     = None                                                                                          # type: Border
        self._bottom    = None                                                                                          # type: Border
        self._read()

    @property
    def left(self) -> AbstractBorder:
        style = self._styles.table_borders.left
        return Border.fromStyle(self._object, style) if self._left   is None else self._left

    @property
    def top(self) -> AbstractBorder:
        style = self._styles.table_borders.top
        return Border.fromStyle(self._object, style) if self._top    is None else self._top

    @property
    def right(self) -> AbstractBorder:
        style = self._styles.table_borders.right
        return Border.fromStyle(self._object, style) if self._right  is None else self._right

    @property
    def bottom(self) -> AbstractBorder:
        style = self._styles.table_borders.bottom
        return Border.fromStyle(self._object, style) if self._bottom is None else self._bottom

    def _read(self):
        lt = self._find(self._element.tcPr, ["w:tcBorders", ["w:left",   "w:top"]])
        rb = self._find(self._rb().tcPr,    ["w:tcBorders", ["w:bottom", "w:right"]])
        if lt is not None:
            self._left   = None if lt[0] is None else Border(lt[0], self._styles.table_borders.left)
            self._top    = None if lt[1] is None else Border(lt[1], self._styles.table_borders.top)
        if rb is not None:
            self._bottom = None if rb[0] is None else Border(rb[0], self._styles.table_borders.bottom)
            self._right  = None if rb[1] is None else Border(rb[1], self._styles.table_borders.right)

    def _rb(self):
        if self._element.vMerge is not None:
            # Использую self._element.left вместо self._element.right-1, т.к. по горизонтали всегда одна ячейка
            # cell = self._parent.rows[self._element.bottom-1].cells[self._element.left]
            # Результат: cell._element is self._object._element, а это не то, что мне нужно
            row     = self._parent.rows[self._element.bottom - 1]
            # Найдем индекс ячейки без учёта горизонтального объединения
            element = XMLElement(row)._element
            index   = None
            for index, tc in enumerate(element.tc_lst):
                if tc.left == self._element.left:
                    break
            # Теперь получим объект
            element = element.tc_lst[index]
        else:
            element = self._element
        return element