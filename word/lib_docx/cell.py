# cell.py
from word.enums                 import VerticalAlignment, TextDirection
from word.abstract.cell         import AbstractCell, AbstractParagraph, AbstractShading, AbstractBorders
from word.lib_docx.constants    import WD_CELL_VERTICAL_ALIGNMENT_MAP, WD_TEXT_ORIENTATION_MAP
from word.lib_docx.paragraph    import Paragraph
from word.lib_docx.element      import Element
from word.lib_docx.shading      import Shading
from word.lib_docx.borders      import Borders
from docx.shared                import Twips, Cm
from typing                     import Tuple


class Cell(AbstractCell, Element):
    def __init__(self, obj, style, row_index, col_index):
        super().__init__(obj, style)
        self._row_index = row_index
        self._col_index = col_index

    @property
    def row_index(self) -> int:
        return self._row_index

    @property
    def col_index(self) -> int:
        return self._col_index

    @property
    def width(self) -> None | float:
        value = self._object.width
        if value is not None:
            return value.cm
        return None

    @property
    def height(self) -> None | float:
        value = self._find(self._element.getparent(), ["w:trPr", "w:trHeight"], "w:val")
        if value is not None:
            return Twips(int(value)).cm
        return None

    @property
    def v_alignment(self) -> VerticalAlignment:
        alignment = self._object.vertical_alignment
        if alignment is None:
            return self._styles.cell_properties.v_alignment
        return WD_CELL_VERTICAL_ALIGNMENT_MAP.get(alignment)

    @property
    def text_direction(self) -> TextDirection:
        direction = self._find(self._element.tcPr, ["w:textDirection"], "w:val")
        if direction is None:
            return self._styles.cell_properties.text_direction
        return WD_TEXT_ORIENTATION_MAP.get(direction)

    @property
    def paragraphs(self) -> Tuple[AbstractParagraph]:
        return tuple(Paragraph(paragraph, self._styles, self) for paragraph in self._object.paragraphs)

    @property
    def shading(self) -> AbstractShading:
        return Shading(self._object, self._styles)

    @property
    def borders(self) -> AbstractBorders:
        return Borders(self._object, self._styles)

    # ======== ========= ========= ========= ========= ========= ========= =========

    @width.setter
    def width(self, value: float):
        self._object.width  = Cm(value)

    @height.setter
    def height(self, value: float):
        p       = self._element.getparent().trPr
        value   = str(Cm(value).twips)
        element = self._find(p, ["w:trHeight"])
        if element is None:
            p.append(self._make(p, "w:trHeight", {"w:val": value}))
        else:
            self._set(element, "w:val", value)

    @v_alignment.setter
    def v_alignment(self, value: VerticalAlignment):
        self._object.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT_MAP.key(value)

    @text_direction.setter
    def text_direction(self, value: TextDirection):
        p = self._element.tcPr
        element = self._find(p, ["w:textDirection"])
        if value != TextDirection.HORIZONTAL:
            text_direction = WD_TEXT_ORIENTATION_MAP.key(value)
            if element is None:
                p.append(self._make(p, "w:textDirection", {"w:val": text_direction}))
            else:
                self._set(element, "w:val", text_direction)
        elif element is not None:
            p.remove(element)

        # Сымитируем поведение Word: Если отступов нет, то добавляем, если положение текста вертикальное, иначе убираем
        for p in self._element.p_lst:
            p = p.get_or_add_pPr()
            if p is not None:
                attributes = {}
                element     = self._find(p, ["w:ind"])
                if element is not None:
                    left    = self._get(element, "w:left")
                    right   = self._get(element, "w:right")
                    p.remove(element)
                    if left is not None  and left  != "0":
                        attributes["w:left"]  = left
                    if right is not None and right != "0":
                        attributes["w:right"] = right

                if value != TextDirection.HORIZONTAL:
                    if "w:left" not in attributes:
                        attributes["w:left"]  = "113" # 0.2 см
                    if "w:right" not in attributes:
                        attributes["w:right"] = "113"
                else:
                    if "w:left" in attributes  and attributes["w:left"] == "113":
                        attributes.pop("w:left")
                    if "w:right" in attributes and attributes["w:right"] == "113":
                        attributes.pop("w:right")

                if attributes:
                    p.append(self._make(p, "w:ind", attributes))

        # Сымитируем поведение Word: Если новая ориентация вертикальная и высота ячейки ниже 2 см, то установить 2 см
        height = self.height or 0.0
        if height < 2.0:
            self.height = 2.0