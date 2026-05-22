# font.py
from word.structures import UnderlineType, StrikethroughType, ColorIndex


class AbstractFont:
    @property
    def text(self) -> str:
        raise NotImplementedError()

    @property
    def name(self) -> str:
        raise NotImplementedError()

    @property
    def size(self) -> float:
        raise NotImplementedError()

    @property
    def bold(self) -> bool:
        raise NotImplementedError()

    @property
    def italic(self) -> bool:
        raise NotImplementedError()

    @property
    def underline(self) -> UnderlineType:
        raise NotImplementedError()

    @property
    def strikethrough(self) -> StrikethroughType:
        raise NotImplementedError()

    @property
    def subscript(self) -> bool:
        raise NotImplementedError()

    @property
    def superscript(self) -> bool:
        raise NotImplementedError()

    @property
    def text_color(self) -> int:
        raise NotImplementedError()

    @property
    def highlight_index(self) -> ColorIndex:
        raise NotImplementedError()

    @property
    def underline_color(self) -> int:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "text":             self.text,
            "name":             self.name,
            "size":             self.size,
            "bold":             self.bold,
            "italic":           self.italic,
            "underline":        self.underline,
            "strikethrough":    self.strikethrough,
            "subscript":        self.subscript,
            "superscript":      self.superscript,
            "text_color":       self.text_color,
            "underline_color":  self.underline_color,
            "highlight_index":  self.highlight_index
        }

    def delete(self):
        raise NotImplementedError()

    def split(self, index) -> AbstractFont:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    @text.setter
    def text(self, value: str):
        raise NotImplementedError()

    @name.setter
    def name(self, value: str):
        raise NotImplementedError()

    @size.setter
    def size(self, value: float):
        raise NotImplementedError()

    @bold.setter
    def bold(self, enable: bool):
        raise NotImplementedError()

    @italic.setter
    def italic(self, enable: bool):
        raise NotImplementedError()

    @underline.setter
    def underline(self, value: UnderlineType):
        raise NotImplementedError()

    @strikethrough.setter
    def strikethrough(self, value: StrikethroughType):
        raise NotImplementedError()

    @subscript.setter
    def subscript(self, enable: bool):
        raise NotImplementedError()

    @superscript.setter
    def superscript(self, enable: bool):
        raise NotImplementedError()

    @text_color.setter
    def text_color(self, argb: int):
        raise NotImplementedError()

    @highlight_index.setter
    def highlight_index(self, index: ColorIndex):
        raise NotImplementedError()

    @underline_color.setter
    def underline_color(self, argb: int):
        raise NotImplementedError()
