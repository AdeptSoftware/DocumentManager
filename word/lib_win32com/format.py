# format.py
from word.enums                     import SpecialIndentType, HorizontalAlignment, OutlineLevel, LineSpacingRule
from word.abstract.format           import AbstractFormat
from word.lib_win32com.constants    import WD_PARAGRAPH_ALIGNMENT_MAP, WD_LINE_SPACING_RULE_MAP
from word.lib_win32com.constants    import WD_OUTLINE_LEVEL_MAP, PT2CM, XX2PT
from word                           import indent


class Format(AbstractFormat):
    def __init__(self, obj):
        self._object = obj

    @property
    def h_alignment(self) -> HorizontalAlignment:
        return WD_PARAGRAPH_ALIGNMENT_MAP.get(self._object.Alignment)

    @property
    def right_indent(self) -> float:
        return PT2CM * self._object.RightIndent

    @property
    def left_indent(self) -> float:
        return PT2CM * indent.get_display_left_indent(self._object.FirstLineIndent, self._object.LeftIndent)

    @property
    def special_indent(self) -> float:
        # Всегда показывает значение, которое отображено в самом приложении
        return PT2CM * self._object.FirstLineIndent

    @property
    def special_indent_type(self) -> SpecialIndentType:
        special_indent = self._object.FirstLineIndent
        if special_indent < 0:
            return SpecialIndentType.OUTDENT
        elif special_indent > 0:
            return SpecialIndentType.INDENT
        else:
            return SpecialIndentType.NONE

    @property
    def before_spacing(self) -> float:
        return self._object.SpaceBefore

    @property
    def after_spacing(self) -> float:
        return self._object.SpaceAfter

    @property
    def line_spacing(self) -> float:
        if self.line_spacing_rule in (LineSpacingRule.AT_LEAST, LineSpacingRule.EXACTLY):
            return self._object.LineSpacing
        return XX2PT * self._object.LineSpacing

    @property
    def line_spacing_rule(self) -> LineSpacingRule:
        return WD_LINE_SPACING_RULE_MAP.get(self._object.LineSpacingRule)

    @property
    def outline_level(self) -> OutlineLevel:
        return WD_OUTLINE_LEVEL_MAP.get(self._object.OutlineLevel)

    # ======== ========= ========= ========= ========= ========= ========= =========

    @h_alignment.setter
    def h_alignment(self, value: HorizontalAlignment):
        if value != HorizontalAlignment.AUTO:
            self._object.Alignment = WD_PARAGRAPH_ALIGNMENT_MAP.key(value)

    @right_indent.setter
    def right_indent(self, value: float):
        self._object.RightIndent = value / PT2CM

    @left_indent.setter
    def left_indent(self, displayed_value: float):
        self._object.LeftIndent = indent.get_program_left_indent(self._object.FirstLineIndent, displayed_value / PT2CM)

    @special_indent.setter
    def special_indent(self, value: float):
        left_indent                  = self._object.LeftIndent
        old_spec_indent              = self._object.FirstLineIndent
        new_spec_indent              = value / PT2CM
        self._object.LeftIndent      = indent.recalc_program_left_indent(left_indent, old_spec_indent, new_spec_indent)
        self._object.FirstLineIndent = new_spec_indent

    @special_indent_type.setter
    def special_indent_type(self, value: SpecialIndentType):
        if value != SpecialIndentType.AUTO:
            special_indent = self._object.FirstLineIndent
            if (special_indent < 0 and value == SpecialIndentType.INDENT) or \
               (special_indent > 0 and value == SpecialIndentType.OUTDENT):
                self._object.FirstLineIndent = -1.0 * special_indent
            elif special_indent != 0 and value == SpecialIndentType.NONE:
                self._object.FirstLineIndent = 0.0

    @before_spacing.setter
    def before_spacing(self, value: float):
        self._object.SpaceBefore = value

    @after_spacing.setter
    def after_spacing(self, value: float):
        self._object.SpaceAfter = value

    @line_spacing.setter
    def line_spacing(self, value: float):
        if self.line_spacing_rule not in (LineSpacingRule.AT_LEAST, LineSpacingRule.EXACTLY):
            value /= XX2PT
        self._object.LineSpacing = value

    @line_spacing_rule.setter
    def line_spacing_rule(self, value: LineSpacingRule):
        if value != LineSpacingRule.AUTO:
            self._object.LineSpacingRule = WD_LINE_SPACING_RULE_MAP.key(value)

    @outline_level.setter
    def outline_level(self, value: OutlineLevel):
        if value != OutlineLevel.AUTO:
            self._object.OutlineLevel = WD_OUTLINE_LEVEL_MAP.key(value)