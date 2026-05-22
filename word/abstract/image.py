# image.py
from word.abstract.paragraph import AbstractParagraph


class AbstractImage:
    @property
    def paragraph(self) -> AbstractParagraph:
        raise NotImplementedError()

    @property
    def width(self) -> float:
        raise NotImplementedError()

    @property
    def height(self) -> float:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "width":        self.width,
            "height":       self.height,
            "paragraph":    self.paragraph.json()
        }

    # ======== ========= ========= ========= ========= ========= ========= =========

    @width.setter
    def width(self, value: float):
        raise NotImplementedError()

    @height.setter
    def height(self, value: float):
        raise NotImplementedError()

    def autofit(self):
        raise NotImplementedError()

    def remove(self):
        raise NotImplementedError()
