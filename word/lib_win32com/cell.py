# cell.py
from word.abstract.cell             import AbstractCell, AbstractParagraph, AbstractBorders, AbstractShading
from word.lib_win32com.constants    import WD_CELL_VERTICAL_ALIGNMENT_MAP, WD_TEXT_ORIENTATION_MAP, PT2CM, UNDEFINED
from word.enums                     import VerticalAlignment, TextDirection
from word.lib_win32com.paragraph    import Paragraph
from word.lib_win32com.shading      import Shading
from word.lib_win32com.borders      import Borders
from typing                         import Tuple


class Cell(AbstractCell):
    def __init__(self, obj):
        self._object = obj

    @property
    def row_index(self) -> int:
        return self._object.RowIndex

    @property
    def col_index(self) -> int:
        return self._object.ColumnIndex

    @property
    def width(self) -> None | float:
        match self._object.PreferredWidthType:
            case 1: # wdPreferredWidthAuto
                return None
            case 2: # wdPreferredWidthPercent
                percent = self._object.PreferredWidth / 50.0
                table_width = self._object.Parent.PreferredWidth
                width = (percent * table_width) / 100.0
                return PT2CM * width
            case 3: # wdPreferredWidthPoints
                width = self._object.PreferredWidth
            case _:
                raise ValueError(f"Unsupported WdPreferredWidthType: {self._object.PreferredWidthType}")
        return PT2CM * width

    @property
    def height(self) -> None | float:
        # Пока не понял, как получить фактическую высоту ячейки. Особенно тех, что в таблице с объединенными ячейками
        # Как понять, что ячейка объединена с чем-то?
        height = self._object.Height
        return PT2CM * height if height != UNDEFINED else None

    @property
    def v_alignment(self) -> VerticalAlignment:
        return WD_CELL_VERTICAL_ALIGNMENT_MAP.get(self._object.VerticalAlignment)

    @property
    def text_direction(self) -> TextDirection:
        return WD_TEXT_ORIENTATION_MAP.get(self._object.Range.Orientation)

    @property
    def paragraphs(self) -> Tuple[AbstractParagraph]:
        return tuple(Paragraph(paragraph, self) for paragraph in self._object.Range.Paragraphs)

    @property
    def shading(self) -> AbstractShading:
        return Shading(self._object)

    @property
    def borders(self) -> AbstractBorders:
        return Borders(self._object)

    # ======== ========= ========= ========= ========= ========= ========= =========

    def element(self):
        return self._object

    # ======== ========= ========= ========= ========= ========= ========= =========

    @width.setter
    def width(self, value: float):
        self._object.Width  = value / PT2CM

    @height.setter
    def height(self, value: float):
        self._object.Height = value / PT2CM

    @v_alignment.setter
    def v_alignment(self, value: VerticalAlignment):
        if self._object.Range.Orientation == WD_TEXT_ORIENTATION_MAP.key(TextDirection.VERTICAL_RIGHT):
            if value == VerticalAlignment.BOTTOM:
                value = VerticalAlignment.TOP
            elif value == VerticalAlignment.TOP:
                value = VerticalAlignment.BOTTOM
        self._object.VerticalAlignment = WD_CELL_VERTICAL_ALIGNMENT_MAP.key(value)

    @text_direction.setter
    def text_direction(self, value: TextDirection):
        self._object.Range.Orientation = WD_TEXT_ORIENTATION_MAP.key(value)