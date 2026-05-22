# table.py
from word.structures    import HorizontalAlignment, Margins
from word.abstract.cell import AbstractCell
from typing             import Tuple


class AbstractTableMargins:
    @property
    def left(self) -> float:
        raise NotImplementedError()

    @property
    def top(self) -> float:
        raise NotImplementedError()

    @property
    def right(self) -> float:
        raise NotImplementedError()

    @property
    def bottom(self) -> float:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "left":     self.left,
            "top":      self.top,
            "right":    self.right,
            "bottom":   self.bottom
        }

    # ======== ========= ========= ========= ========= ========= ========= =========

    @left.setter
    def left(self, value: float):
        raise NotImplementedError()

    @top.setter
    def top(self, value: float):
        raise NotImplementedError()

    @right.setter
    def right(self, value: float):
        raise NotImplementedError()

    @bottom.setter
    def bottom(self, value: float):
        raise NotImplementedError()


class AbstractTable:
    @property
    def cells(self) -> Tuple[AbstractCell]:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    @property
    def autofit(self) -> bool:
        raise NotImplementedError()

    @property
    def spacing(self) -> float:
        raise NotImplementedError()

    @property
    def use_spacing(self) -> bool:
        raise NotImplementedError()

    @property
    def margins(self) -> AbstractTableMargins:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    @property
    def alignment(self) -> HorizontalAlignment:
        raise NotImplementedError()

    @property
    def indent_left(self) -> float:
        raise NotImplementedError()

    @property
    def preferred_width(self) -> float:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json_parameters(self):
        return {
            "margins":          self.margins.json(),
            "spacing":          self.spacing,
            "use_spacing":      self.use_spacing,
            "autofit":          self.autofit
        }

    def json_properties(self):
        return {
            "preferred_width":  self.preferred_width,
            "indent_left":      self.indent_left,
            "alignment":        self.alignment
        }

    def json(self):
        return {
            "cells":            [ c.json() for c in self.cells ],
            "parameters":       self.json_parameters(),
            "properties":       self.json_properties()
        }

    def remove(self):
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    @alignment.setter
    def alignment(self, value: HorizontalAlignment):
        raise NotImplementedError()

    @indent_left.setter
    def indent_left(self, value: float):
        raise NotImplementedError()

    @preferred_width.setter
    def preferred_width(self, value: float):
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    @margins.setter
    def margins(self, margins: Margins):
        raise NotImplementedError()

    @spacing.setter
    def spacing(self, value: float):
        raise NotImplementedError()

    @use_spacing.setter
    def use_spacing(self, enable: bool):
        raise NotImplementedError()

    @autofit.setter
    def autofit(self, enable: bool):
        raise NotImplementedError()