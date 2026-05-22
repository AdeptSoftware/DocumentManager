# borders.py
from formatting.structures import BorderPattern


class AbstractBorder:
    @property
    def pattern(self) -> BorderPattern:
        raise NotImplementedError()

    @property
    def color(self) -> int:
        raise NotImplementedError()

    @property
    def width(self) -> float:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "pattern":  self.pattern,
            "color":    self.color,
            "width":    self.width
        }

    # ======== ========= ========= ========= ========= ========= ========= =========

    @pattern.setter
    def pattern(self, value: BorderPattern):
        raise NotImplementedError()

    @color.setter
    def color(self, argb: int):
        raise NotImplementedError()

    @width.setter
    def width(self, value: float):
        raise NotImplementedError()


class AbstractBorders:
    @property
    def left(self) -> AbstractBorder:
        raise NotImplementedError()

    @property
    def top(self) -> AbstractBorder:
        raise NotImplementedError()

    @property
    def right(self) -> AbstractBorder:
        raise NotImplementedError()

    @property
    def bottom(self) -> AbstractBorder:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "left":     self.left.json(),
            "top":      self.top.json(),
            "right":    self.right.json(),
            "bottom":   self.bottom.json()
        }