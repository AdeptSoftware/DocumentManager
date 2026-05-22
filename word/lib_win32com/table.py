# table.py
from word.abstract.table            import AbstractTable, AbstractTableMargins, AbstractCell, Margins
from word.lib_win32com.constants    import PT2CM, WD_PARAGRAPH_ALIGNMENT_MAP, WD_PREFERRED_WIDTH_TYPE, UNDEFINED
from word.lib_win32com.cell         import Cell
from word.enums                     import HorizontalAlignment
from typing                         import Tuple
import re


class TableMargins(AbstractTableMargins):
    def __init__(self, obj):
        self._object = obj

    @property
    def left(self) -> float:
        return PT2CM * self._object.LeftPadding

    @property
    def top(self) -> float:
        return PT2CM * self._object.TopPadding

    @property
    def right(self) -> float:
        return PT2CM * self._object.RightPadding

    @property
    def bottom(self) -> float:
        return PT2CM * self._object.BottomPadding

    # ======== ========= ========= ========= ========= ========= ========= =========

    @left.setter
    def left(self, value: float):
        self._object.LeftPadding    = value / PT2CM

    @top.setter
    def top(self, value: float):
        self._object.TopPadding     = value / PT2CM

    @right.setter
    def right(self, value: float):
        self._object.RightPadding   = value / PT2CM

    @bottom.setter
    def bottom(self, value: float):
        self._object.BottomPadding  = value / PT2CM


class Table(AbstractTable):
    def __init__(self, obj):
        self._object = obj

    @property
    def cells(self) -> Tuple[AbstractCell]:
        return tuple( Cell(cell) for cell in self._object.Range.Cells )

    @property
    def autofit(self) -> bool:
        return self._object.AllowAutoFit

    @property
    def spacing(self) -> float:
        return PT2CM * self._object.Spacing

    @property
    def use_spacing(self) -> bool:
        return self._object.Spacing > 0

    @property
    def margins(self) -> TableMargins:
        return TableMargins(self._object)

    @property
    def alignment(self) -> HorizontalAlignment:
        return WD_PARAGRAPH_ALIGNMENT_MAP.get(self._object.Rows.Alignment)

    @property
    def indent_left(self) -> float:
        indent = self._object.Rows.LeftIndent
        if indent == UNDEFINED:
            return 0.0
        return PT2CM * indent

    @property
    def preferred_width(self) -> float:
        match self._object.PreferredWidthType:
            case WD_PREFERRED_WIDTH_TYPE.AUTO:      return 0.0
            case WD_PREFERRED_WIDTH_TYPE.POINTS:    return PT2CM * self._object.PreferredWidth
            case _:
                raise ValueError(f"Unsupported WD_PREFERRED_WIDTH_TYPE: {self._object.PreferredWidthType}")

    # ======== ========= ========= ========= ========= ========= ========= =========

    def remove(self):
        self._object.Delete()

    # ======== ========= ========= ========= ========= ========= ========= =========

    @alignment.setter
    def alignment(self, value: HorizontalAlignment):
        self._object.Rows.Alignment = WD_PARAGRAPH_ALIGNMENT_MAP.key(value)

    @indent_left.setter
    def indent_left(self, value: float):
        self._object.Rows.LeftIndent = value / PT2CM

    @preferred_width.setter
    def preferred_width(self, value: float):
        match self._object.PreferredWidthType:
            case WD_PREFERRED_WIDTH_TYPE.AUTO:   pass
            case WD_PREFERRED_WIDTH_TYPE.POINTS: pass
            case _:
                raise ValueError(f"Unsupported WD_PREFERRED_WIDTH_TYPE: {self._object.PreferredWidthType}")
        self._object.PreferredWidth = value / PT2CM

    # ======== ========= ========= ========= ========= ========= ========= =========

    @margins.setter
    def margins(self, margins: Margins):
        obj         = TableMargins(self._object)
        obj.left    = margins.left
        obj.top     = margins.top
        obj.right   = margins.right
        obj.bottom  = margins.bottom

    @spacing.setter
    def spacing(self, value: float):
        self._object.Spacing = value / PT2CM

    @use_spacing.setter
    def use_spacing(self, enable: bool):
        if not enable:
            if self._object.Spacing > 0:
                # Проблема: Spacing = 0 не означает, что параметр "интервалы между ячейками" выключен
                # Другого легального способа, кроме редактирования XML, нет.
                self._object.Spacing = 0

                # Модифицируем xml
                rng = self._object.Range
                xml = re.sub(r"(<\w+:tblCellSpacing.+?/>)", "", rng.WordOpenXML)
                doc = rng.Document
                pos = rng.Start

                # Удаляем старую таблицу
                self._object.Delete()
                rng = doc.Range(pos, pos)
                rng.InsertXML(xml)

                # Найдем новый объект по его старой позиции
                for table in doc.Tables:
                    if table.Range.Start == pos:
                        self._object = table
                        return
                raise RuntimeError("New table not found!")
        else:
            if self._object.Spacing == 0:
                self._object.Spacing = 1

    @autofit.setter
    def autofit(self, enable: bool):
        self._object.AllowAutoFit = enable