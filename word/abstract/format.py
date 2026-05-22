# format.py
from word.structures import HorizontalAlignment, LineSpacingRule, OutlineLevel, SpecialIndentType


class AbstractFormat:
    @property
    def h_alignment(self) -> HorizontalAlignment:
        raise NotImplementedError()

    @property
    def left_indent(self) -> float:
        raise NotImplementedError()

    @property
    def right_indent(self) -> float:
        raise NotImplementedError()

    @property
    def special_indent(self) -> float:
        raise NotImplementedError()

    @property
    def special_indent_type(self) -> SpecialIndentType:
        raise NotImplementedError()

    @property
    def before_spacing(self) -> float:
        raise NotImplementedError()

    @property
    def after_spacing(self) -> float:
        raise NotImplementedError()

    @property
    def line_spacing(self) -> float:
        raise NotImplementedError()

    @property
    def line_spacing_rule(self) -> LineSpacingRule:
        raise NotImplementedError()

    @property
    def outline_level(self) -> OutlineLevel:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "h_alignment":          self.h_alignment,
            "outline_level":        self.outline_level,
            "left_indent":          self.left_indent,
            "right_indent":         self.right_indent,
            "special_indent":       self.special_indent,
            "special_indent_type":  self.special_indent_type,
            "before_spacing":       self.before_spacing,
            "after_spacing":        self.after_spacing,
            "line_spacing":         self.line_spacing,
            "line_spacing_rule":    self.line_spacing_rule
        }

    # ======== ========= ========= ========= ========= ========= ========= =========

    @h_alignment.setter
    def h_alignment(self, value: HorizontalAlignment):
        raise NotImplementedError()

    @left_indent.setter
    def left_indent(self, value: float):
        raise NotImplementedError()

    @right_indent.setter
    def right_indent(self, value: float):
        raise NotImplementedError()

    @special_indent.setter
    def special_indent(self, value: float):
        raise NotImplementedError()

    @special_indent_type.setter
    def special_indent_type(self, value: SpecialIndentType):
        raise NotImplementedError()

    @before_spacing.setter
    def before_spacing(self, value: float):
        raise NotImplementedError()

    @after_spacing.setter
    def after_spacing(self, value: float):
        raise NotImplementedError()

    @line_spacing.setter
    def line_spacing(self, value: float):
        raise NotImplementedError()

    @line_spacing_rule.setter
    def line_spacing_rule(self, value: LineSpacingRule):
        raise NotImplementedError()

    @outline_level.setter
    def outline_level(self, value: OutlineLevel):
        raise NotImplementedError()
