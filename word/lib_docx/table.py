# table.py
from word.lib_docx.element      import Element
from word.lib_docx.cell         import Cell
from word.abstract.table        import AbstractTable, AbstractTableMargins, AbstractCell
from word.lib_docx.constants    import WD_PARAGRAPH_ALIGNMENT_MAP
from word.enums                 import HorizontalAlignment
from docx.shared                import Twips, Cm
from typing                     import Tuple, List


def unique_cells(table) -> List[Cell]:
    objects  = []
    elements = set()
    for r, row in enumerate(table.rows):
        c    = 0
        for index, obj in enumerate(row.cells):
            element = obj._element                                                                                      # noqa
            if element not in elements:                                                                                 # нет объединения ячеек
                if c == 0 and c != index:
                    c = index # В начале были ячейки, выравненные по вертикали, которые уже учли
                objects.append((obj, r + 1, c + 1))
                elements.add(element)
                c += 1
    return objects


class TableMargins(AbstractTableMargins, Element):
    def __init__(self, obj, styles):
        super().__init__(obj, styles)
        self._marg      = None
        self._left      = None                                                                                          # type: None | float
        self._top       = None                                                                                          # type: None | float
        self._right     = None                                                                                          # type: None | float
        self._bottom    = None                                                                                          # type: None | float
        self._read()

    @property
    def left(self) -> float:
        return self._styles.left   if self._left   is None else self._left

    @property
    def top(self) -> float:
        return self._styles.top    if self._top    is None else self._top

    @property
    def right(self) -> float:
        return self._styles.right  if self._right  is None else self._right

    @property
    def bottom(self) -> float:
        return self._styles.bottom if self._bottom is None else self._bottom

    # ======== ========= ========= ========= ========= ========= ========= =========

    def _read(self):
        self._marg  = self._find(self._element, ["w:tblPr", "w:tblCellMar"])
        if self._marg is not None:
            margins = self._find(self._marg, [["w:left", "w:top", "w:right", "w:bottom"]], "w:w")
            if margins is not None:
                self._left   = None if margins[0] is None else Twips(int(margins[0])).cm
                self._top    = None if margins[1] is None else Twips(int(margins[1])).cm
                self._right  = None if margins[2] is None else Twips(int(margins[2])).cm
                self._bottom = None if margins[3] is None else Twips(int(margins[3])).cm

    # ======== ========= ========= ========= ========= ========= ========= =========

    @left.setter
    def left(self, value: float):
        if value is not None:
            self._left = value
            self._setx(self._element.tblPr, ["w:tblCellMar", "w:left"],   "w:w", str(Cm(value).twips))

    @top.setter
    def top(self, value: float):
        if value is not None:
            self._top = value
            self._setx(self._element.tblPr, ["w:tblCellMar", "w:top"],    "w:w", str(Cm(value).twips))

    @right.setter
    def right(self, value: float):
        if value is not None:
            self._right = value
            self._setx(self._element.tblPr, ["w:tblCellMar", "w:right"],  "w:w", str(Cm(value).twips))

    @bottom.setter
    def bottom(self, value: float):
        if value is not None:
            self._bottom = value
            self._setx(self._element.tblPr, ["w:tblCellMar", "w:bottom"], "w:w", str(Cm(value).twips))


class Table(AbstractTable, Element):
    @property
    def cells(self) -> Tuple[AbstractCell]:
        return tuple(Cell(obj, self._styles, r, c) for obj, r, c in unique_cells(self._object))

    @property
    def autofit(self) -> bool:
        autofit = self._object.autofit
        return self._styles.table_parameters.autofit if autofit is None else autofit

    @property
    def spacing(self) -> float:
        for row in self._element.tr_lst:
            spacing = self._find(row, ["w:trPr", "w:tblCellSpacing"], "w:w")
            if spacing is not None:
                return 2 * Twips(int(spacing)).cm
        return self._styles.table_parameters.spacing

    @property
    def use_spacing(self) -> bool:
        spacing = self.spacing
        if spacing is not None:
            return bool(spacing > 0.0)
        return self._styles.table_parameters.use_spacing

    @property
    def margins(self) -> AbstractTableMargins:
        return TableMargins(self._object, self._styles.table_parameters.margins)

    @property
    def alignment(self) -> HorizontalAlignment:
    #   alignment = self._find(self._element.tblPr, ["w:jc"], "w:val")
        alignment = self._object.alignment
        if alignment is None:
            return self._styles.table_properties.alignment
        return WD_PARAGRAPH_ALIGNMENT_MAP.get(alignment)

    @property
    def indent_left(self) -> float:
        indent = self._find(self._element.tblPr, ["w:tblInd"], "w:w")
        if indent is not None:
            return Twips(int(indent)).cm
        return self._styles.table_properties.indent_left

    @property
    def preferred_width(self) -> float:
        width = self._find(self._element.tblPr, ["w:tblW"], "w:w")
        if width is not None:
            return Twips(int(width)).cm
        return self._styles.table_properties.preferred_width

    # ======== ========= ========= ========= ========= ========= ========= =========

    def remove(self):
        self._element.getparent().remove(self._element)

    # ======== ========= ========= ========= ========= ========= ========= =========

    @alignment.setter
    def alignment(self, value: HorizontalAlignment):
        self._object.alignment = WD_PARAGRAPH_ALIGNMENT_MAP.key(value)

    @indent_left.setter
    def indent_left(self, value: float):
        self._setx(self._element.tblPr, ["w:tblInd"], "w:w", str(Cm(value).twips))

    @preferred_width.setter
    def preferred_width(self, value: float):
        self._setx(self._element.tblPr, ["w:tblW"], "w:w", str(Cm(value).twips))

    # ======== ========= ========= ========= ========= ========= ========= =========

    @margins.setter
    def margins(self, margins: Margins):
        obj         = TableMargins(self._object, self._styles.table_parameters.margins)
        obj.left    = margins.left
        obj.top     = margins.top
        obj.right   = margins.right
        obj.bottom  = margins.bottom

    @spacing.setter
    def spacing(self, value: float):
        value = str(Cm(value / 2.0).twips)
        self._setx(self._element.tblPr, ["w:tblCellSpacing"], "w:w", value)
        for row in self._element.tr_lst:
            self._setx(row, ["w:trPr", "w:tblCellSpacing"], "w:w", value)

    @use_spacing.setter
    def use_spacing(self, enable: bool):
        spacing = self.spacing
        if enable:
            if spacing == 0.0:
                self.spacing = 0.04
        else:
            if spacing > 0.0:
                p = self._element.tblPr
                element = self._find(p, ["w:tblCellSpacing"])
                if element is not None:
                    p.remove(element)

                for row in self._element.tr_lst:
                    parent = self._find(row, ["w:trPr"])
                    if parent is not None:
                        element = self._find(parent, ["w:tblCellSpacing"])
                        if element is not None:
                            parent.remove(element)

    @autofit.setter
    def autofit(self, enable: bool):
        self._object.autofit = enable