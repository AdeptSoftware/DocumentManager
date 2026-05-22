# format.py
from word.abstract.format       import AbstractFormat
from word.enums                 import SpecialIndentType, HorizontalAlignment, LineSpacingRule, OutlineLevel
from word.lib_docx.constants    import WD_PARAGRAPH_ALIGNMENT_MAP, WD_SPECIAL_INDENT_TYPE_MAP, WD_LINE_SPACING_MAP
from word.lib_docx.element      import Element
from docx.shared                import Emu, Cm, Pt
from word                       import indent


class Format(AbstractFormat, Element):
    @property
    def h_alignment(self) -> HorizontalAlignment:
        alignment = self._object.paragraph_format.alignment
        if alignment is None:
            return self._styles.h_alignment
        return WD_PARAGRAPH_ALIGNMENT_MAP.get(alignment)

    @property
    def left_indent(self) -> float:
        left_indent = self._object.paragraph_format.left_indent
        if left_indent is None:
            left_indent = Cm(self._styles.left_indent).emu
        special_indent = self._object.paragraph_format.first_line_indent
        if special_indent is None:
            special_indent = Cm(self._styles.special_indent).emu
        return Emu(indent.get_display_left_indent(special_indent, left_indent)).cm

    @property
    def right_indent(self) -> float:
        value = self._object.paragraph_format.right_indent
        return self._styles.right_indent if value is None else Emu(value).cm

    @property
    def special_indent(self) -> float:
        value = self._object.paragraph_format.first_line_indent
        return self._styles.special_indent if value is None else Emu(value).cm

    @property
    def special_indent_type(self) -> SpecialIndentType:
        special_indent = self._object.paragraph_format.first_line_indent
        if special_indent is None:
            return self._styles.special_indent_type
        return SpecialIndentType(2 if special_indent < 0 else bool(special_indent))

    @property
    def before_spacing(self) -> float:
        spacing = self._object.paragraph_format.space_before
        return self._styles.before_spacing if spacing is None else Emu(spacing).pt

    @property
    def after_spacing(self) -> float:
        spacing = self._object.paragraph_format.space_after
        return self._styles.after_spacing if spacing is None else Emu(spacing).pt

    @property
    def line_spacing(self) -> float:
        spacing = self._object.paragraph_format.line_spacing
        if spacing is not None:
            if self.line_spacing_rule in (LineSpacingRule.AT_LEAST, LineSpacingRule.EXACTLY):
                return Emu(spacing).pt
            return spacing
        return self._styles.line_spacing

    @property
    def line_spacing_rule(self) -> LineSpacingRule:
        spacing_rule = self._object.paragraph_format.line_spacing_rule
        if spacing_rule is None:
            return self._styles.line_spacing_rule
        return WD_LINE_SPACING_MAP.get(spacing_rule)

    @property
    def outline_level(self) -> OutlineLevel:
        level = self._find(self._element, ["w:pPr", "w:outlineLvl"], "w:val")
        return self._styles.outline_level if level is None else OutlineLevel(int(level) + 1)

    # ======== ========= ========= ========= ========= ========= ========= =========

    @h_alignment.setter
    def h_alignment(self, value: HorizontalAlignment):
        if value != HorizontalAlignment.AUTO:
            self._object.paragraph_format.alignment = WD_PARAGRAPH_ALIGNMENT_MAP.key(value)

    @left_indent.setter
    def left_indent(self, value: float):
        special_indent = self._object.paragraph_format.first_line_indent
        if special_indent is None:
            special_indent = self._styles.special_indent
        left_indent = indent.get_program_left_indent(special_indent, Cm(value).emu)
        self._object.paragraph_format.left_indent = left_indent

    @right_indent.setter
    def right_indent(self, value: float):
        self._object.paragraph_format.right_indent = Cm(value).emu

    @special_indent.setter
    def special_indent(self, value: float):
        old_left_indent = self._object.paragraph_format.left_indent
        if old_left_indent is None:
            old_left_indent = self._styles.left_indent

        old_spec_indent = self._object.paragraph_format.first_line_indent
        if old_spec_indent is None:
            old_spec_indent = self._styles.special_indent

        new_spec_indent = Cm(value).emu
        new_left_indent = indent.recalc_program_left_indent(old_left_indent, old_spec_indent, new_spec_indent)
        self._object.paragraph_format.left_indent       = new_left_indent
        self._object.paragraph_format.first_line_indent = new_spec_indent

    @special_indent_type.setter
    def special_indent_type(self, value: SpecialIndentType):
        if value != SpecialIndentType.AUTO:
            special_indent = self.special_indent
            if special_indent is not None:
                if (special_indent < 0 and value == SpecialIndentType.INDENT) or \
                   (special_indent > 0 and value == SpecialIndentType.OUTDENT):
                    self._object.paragraph_format.first_line_indent = Emu(-1.0 * special_indent)
                elif special_indent != 0 and value == SpecialIndentType.NONE:
                    self._object.paragraph_format.first_line_indent = Emu(0.0)

    @before_spacing.setter
    def before_spacing(self, value: float):
        self._object.paragraph_format.space_before = Pt(value)

    @after_spacing.setter
    def after_spacing(self, value: float):
        self._object.paragraph_format.space_after = Pt(value)

    @line_spacing.setter
    def line_spacing(self, value: float):
        if self.line_spacing_rule in (LineSpacingRule.AT_LEAST, LineSpacingRule.EXACTLY):
            self._object.paragraph_format.line_spacing = Pt(value)
        else:
            self._object.paragraph_format.line_spacing = value

    @line_spacing_rule.setter
    def line_spacing_rule(self, value: LineSpacingRule):
        if value != LineSpacingRule.AUTO:
            self._object.paragraph_format.line_spacing_rule = WD_LINE_SPACING_MAP.key(value)

    @outline_level.setter
    def outline_level(self, value: OutlineLevel):
        if value != OutlineLevel.AUTO:
            p = self._object.paragraph_format.element.pPr
            if p.outlineLvl is not None:
                p.remove(p.outlineLvl)
            if value > OutlineLevel.LEVEL_0:
                p.append(self._make(p, "w:outlineLvl", {"w:val": str(value-1)}))
