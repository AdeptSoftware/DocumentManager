# borders.py
from word.abstract.borders          import AbstractBorders, AbstractBorder
from word.enums                     import BorderPattern
from word.structures                import TableBorder
from word.lib_win32com.constants    import WD_LINE_STYLE_MAP
from word.color                     import Color


class Border(AbstractBorder):
    def __init__(self, obj):
        self._object = obj

    @property
    def pattern(self) -> BorderPattern:
        return WD_LINE_STYLE_MAP.get(self._object.LineStyle)

    @property
    def color(self) -> int:
        return int(Color.fromBGR(self._object.Color))

    @property
    def width(self) -> float:
        return self._object.LineWidth / 8.0

    # ======== ========= ========= ========= ========= ========= ========= =========

    @pattern.setter
    def pattern(self, value: BorderPattern):
        self._object.LineStyle = WD_LINE_STYLE_MAP.key(value)

    @color.setter
    def color(self, argb: int):
        self._object.Color = Color.fromARGB(argb).toBGR()

    @width.setter
    def width(self, value: float):
        self._object.LineWidth = value * 8.0


class Borders(AbstractBorders):
    def __init__(self, obj):
        self._object = obj

    @property
    def left(self) -> Border:
        return Border(self._object.Borders(2))

    @property
    def top(self) -> Border:
        return Border(self._object.Borders(1))

    @property
    def right(self) -> Border:
        return Border(self._object.Borders(4))

    @property
    def bottom(self) -> Border:
        # xml = self._object.Range.WordOpenXML
        # Если границы здесь нет, то будут по умолчанию. Даже если в самом Word'е отображается та что надо
        # Как это фиксить?
        return Border(self._object.Borders(3))