# shading.py
from word.structures    import ShadingPattern


class AbstractShading:
    @property
    def color(self) -> int:
        raise NotImplementedError()

    @property
    def pattern(self) -> ShadingPattern:
        raise NotImplementedError()

    def json(self):
        return {
            "pattern":  self.pattern,
            "color":    self.color
        }
