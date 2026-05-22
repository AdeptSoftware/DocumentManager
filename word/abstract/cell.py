# cell.py
from word.structures            import VerticalAlignment, TextDirection
from word.abstract.paragraph    import AbstractParagraph
from word.abstract.shading      import AbstractShading
from word.abstract.borders      import AbstractBorders
from typing                     import Tuple


class AbstractCell:
    @property
    def row_index(self) -> int:
        raise NotImplementedError()

    @property
    def col_index(self) -> int:
        raise NotImplementedError()

    @property
    def width(self) -> None | float:
        raise NotImplementedError()

    @property
    def height(self) -> None | float:
        raise NotImplementedError()

    @property
    def v_alignment(self) -> VerticalAlignment:
        raise NotImplementedError()

    @property
    def text_direction(self) -> TextDirection:
        raise NotImplementedError()

    @property
    def paragraphs(self) -> Tuple[AbstractParagraph]:
        raise NotImplementedError()

    @property
    def shading(self) -> AbstractShading:
        raise NotImplementedError()

    @property
    def borders(self) -> AbstractBorders:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "row_index":            self.row_index,
            "col_index":            self.col_index,
            "width":                self.width,
            "height":               self.height,
            "v_alignment":          self.v_alignment,
            "text_direction":       self.text_direction,
            "paragraphs":           [ p.json() for p in self.paragraphs ],
            "shading":              self.shading.json(),
            "borders":              self.borders.json()
        }

    # ======== ========= ========= ========= ========= ========= ========= =========

    @width.setter
    def width(self, value: float):
        raise NotImplementedError()

    @height.setter
    def height(self, value: float):
        raise NotImplementedError()

    @v_alignment.setter
    def v_alignment(self, value: VerticalAlignment):
        raise NotImplementedError()

    @text_direction.setter
    def text_direction(self, value: TextDirection):
        raise NotImplementedError()