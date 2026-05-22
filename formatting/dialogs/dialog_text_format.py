# dialog_text_format.py
from PyQt5.Qt                       import Qt
from PyQt5.QtWidgets                import QPushButton, QGridLayout, QLabel
from formatting.structures import ParagraphFormat, HorizontalAlignment, OutlineLevel
from formatting.structures import LineSpacingRule, SpecialIndentType
from classes.qt.composite_objects   import QAbstractCompositeDialog
from classes.qt.preset_combo_box    import QPresetComboBox
from classes.qt.spin_box_ex         import QSpinBoxEx
from math                           import floor, ceil


class ParagraphFormatDialog(QAbstractCompositeDialog):
    def __init__(self, parent, data: ParagraphFormat):
        assert data is not None
        self._data                  = data
        super().__init__(parent, "Абзац", (550, 275))

    def _init_userinterface(self):
        # Общие
        self._lbl_general           = QLabel("Общие")
        self._lbl_alignment         = QLabel("Выравнивание:")
        self._cbx_h_alignment       = QPresetComboBox()
        self._lbl_outline_level     = QLabel("Уровень:")
        self._cbx_outline_level     = QPresetComboBox()
        # Отступ
        self._lbl_indent            = QLabel("Отступ")
        self._lbl_indent_left       = QLabel("Слева:")
        self._spn_indent_left       = QSpinBoxEx(suffix=" см")
        self._lbl_indent_right      = QLabel("Справа:")
        self._spn_indent_right      = QSpinBoxEx(suffix=" см")
        self._lbl_indent_special    = QLabel("первая строка:")
        self._cbx_indent_spec_type  = QPresetComboBox()
        self._spn_indent_special    = QSpinBoxEx(suffix=" см")
        # Интервал
        self._lbl_spacing           = QLabel("Интервал")
        self._lbl_spacing_before    = QLabel("Слева:")
        self._spn_spacing_before    = QSpinBoxEx(suffix=" пт", step=6.0)
        self._lbl_spacing_after     = QLabel("Справа:")
        self._spn_spacing_after     = QSpinBoxEx(suffix=" пт", step=6.0)
        self._lbl_line_spacing      = QLabel("междустрочный:")
        self._cbx_line_spacing_rule = QPresetComboBox()
        self._spn_line_spacing      = QSpinBoxEx(step=0.5)
        # Dialog Buttons
        self._btn_accept            = QPushButton("ОК")
        self._btn_reject            = QPushButton("Отмена")

    def _setup_layouts(self):
        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_alignment,          0, 0)
        layout1.addWidget(self._cbx_h_alignment,        0, 1, alignment=Qt.AlignLeft)
        layout1.addWidget(self._lbl_outline_level,      1, 0)
        layout1.addWidget(self._cbx_outline_level,      1, 1, alignment=Qt.AlignLeft)
        layout1.setContentsMargins(10, 0, 0, 0)

        layout2 = QGridLayout()
        layout2.addWidget(self._lbl_indent_left,        0, 0)
        layout2.addWidget(self._spn_indent_left,        0, 1, alignment=Qt.AlignLeft)
        layout2.addWidget(self._lbl_indent_right,       1, 0)
        layout2.addWidget(self._spn_indent_right,       1, 1, alignment=Qt.AlignLeft)
        layout2.setContentsMargins(10, 0, 0, 0)

        layout3 = QGridLayout()
        layout3.addWidget(self._lbl_indent_special,     0, 0)
        layout3.addWidget(self._cbx_indent_spec_type,   1, 0)
        layout3.addWidget(self._spn_indent_special,     1, 1)
        layout3.setVerticalSpacing(2)

        layout4 = QGridLayout()
        layout4.addWidget(self._lbl_spacing_before,     0, 0)
        layout4.addWidget(self._spn_spacing_before,     0, 1, alignment=Qt.AlignLeft)
        layout4.addWidget(self._lbl_spacing_after,      1, 0)
        layout4.addWidget(self._spn_spacing_after,      1, 1, alignment=Qt.AlignLeft)
        layout4.setContentsMargins(10, 0, 0, 0)

        layout5 = QGridLayout()
        layout5.addWidget(self._lbl_line_spacing,       0, 0)
        layout5.addWidget(self._cbx_line_spacing_rule, 1, 0)
        layout5.addWidget(self._spn_line_spacing,       1, 1)
        layout5.setVerticalSpacing(2)

        layout = QGridLayout()
        layout.addWidget(self._lbl_general,             0, 0)
        layout.addLayout(layout1,                       1, 0)
        layout.addWidget(self._lbl_indent,              2, 0)
        layout.addLayout(layout2,                       3, 0)
        layout.addLayout(layout3,                       3, 1)
        layout.addWidget(self._lbl_spacing,             4, 0)
        layout.addLayout(layout4,                       5, 0)
        layout.addLayout(layout5,                       5, 1)
        layout.addWidget(self._btn_accept,              6, 0)
        layout.addWidget(self._btn_reject,              6, 1)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._cbx_line_spacing_rule.currentIndexChanged.connect(self._on_line_spacing_rule_changed)
        self._spn_line_spacing.valueChanged.connect(self._on_line_spacing_changed)

        self._cbx_indent_spec_type.currentIndexChanged.connect(self._on_special_indent_type_changed)
        self._spn_indent_special.valueChanged.connect(self._on_special_indent_changed)

        self._btn_accept.clicked.connect(self.accept)
        self._btn_reject.clicked.connect(self.reject)

    def _setup_controls(self):
        self._cbx_h_alignment.a_presetHorizontalAlignment()
        self._cbx_indent_spec_type.a_presetSpecialIndentType()
        self._cbx_outline_level.a_presetOutlineLevel()
        self._cbx_line_spacing_rule.a_presetLineSpacingRule()

        self._cbx_outline_level.setCurrentIndex(self._data.outline_level)
        self._cbx_h_alignment.setCurrentIndex(self._data.h_alignment)
        self._spn_indent_right.setValue(self._data.right_indent)
        self._spn_indent_left.setValue(self._data.left_indent)
        self._spn_indent_special.setValue(None if self._data.special_indent is None else abs(self._data.special_indent))
        self._cbx_indent_spec_type.setCurrentIndex(self._data.special_indent_type)
        self._spn_spacing_before.setValue(self._data.before_spacing)
        self._spn_spacing_after.setValue(self._data.after_spacing)
        self._cbx_line_spacing_rule.setCurrentIndex(self._data.line_spacing_rule)
        self._spn_line_spacing.setValue(self._data.line_spacing)

        self._lbl_general.setFixedWidth(200)
        self._lbl_indent.setFixedWidth(200)
        self._lbl_spacing.setFixedWidth(200)

        self._lbl_alignment.setFixedWidth(100)
        self._lbl_outline_level.setFixedWidth(100)
        self._lbl_indent_left.setFixedWidth(100)
        self._lbl_indent_right.setFixedWidth(100)
        self._lbl_spacing_before.setFixedWidth(100)
        self._spn_spacing_after.setFixedWidth(100)

        self._cbx_h_alignment.setFixedWidth(150)
        self._cbx_outline_level.setFixedWidth(150)
        self._spn_indent_left.setFixedWidth(125)
        self._spn_indent_right.setFixedWidth(125)
        self._spn_spacing_before.setFixedWidth(125)
        self._spn_spacing_after.setFixedWidth(125)

        self._cbx_line_spacing_rule.setFixedWidth(125)
        self._spn_line_spacing.setFixedWidth(125)

        self._cbx_indent_spec_type.setFixedWidth(125)
        self._spn_indent_special.setFixedWidth(125)

        self._spn_line_spacing.setDecimals(1, True)
        self._spn_spacing_before.setDecimals(1, True)
        self._spn_spacing_after.setDecimals(1, True)

        self._spn_indent_left.setRange(-55.87, 55.87)
        self._spn_indent_right.setRange(-55.87, 55.87)

    def _on_special_indent_type_changed(self):
        _type = SpecialIndentType(self._cbx_indent_spec_type.currentIndex())
        if _type in (SpecialIndentType.INDENT, SpecialIndentType.OUTDENT):
            if self._spn_indent_special.value() is None:
                self._spn_indent_special.setValue(1.25)
        else:
            self._spn_indent_special.setValue(None)

    def _on_special_indent_changed(self, value: float | None, is_step_up: bool | None):
        index = SpecialIndentType.AUTO if value is None else SpecialIndentType.INDENT
        self._cbx_indent_spec_type.currentIndexChanged.disconnect()
        self._cbx_indent_spec_type.setCurrentIndex(index)
        value = self._spn_indent_special.value()
        if is_step_up is not None and value is not None:
            # Логика округления чисел после ввода дробных чисел с 2-мя и числами после запятой
            string = str(value)
            if '.' in string:
                string = string.rstrip('0')
                if len(string.split('.')[1]) > 1:
                    value = floor(value * 10) / 10 if is_step_up else ceil(value * 10) / 10
                    self._spn_indent_special.setValue(value)
                    self._spn_indent_special.selectAll()
        self._cbx_indent_spec_type.currentIndexChanged.connect(self._on_special_indent_type_changed)

    def _on_line_spacing_rule_changed(self):
        rule = LineSpacingRule(self._cbx_line_spacing_rule.currentIndex())
        if rule == LineSpacingRule.AUTO:
            self._spn_line_spacing.setValue(None)
            self._spn_line_spacing.setSuffix("")
        elif rule in (LineSpacingRule.AT_LEAST, LineSpacingRule.EXACTLY):
            if not self._spn_line_spacing.suffix():
                self._spn_line_spacing.setValue(12.0)
            self._spn_line_spacing.setSuffix(" пт")
        else:
            if rule == LineSpacingRule.SINGLE:
                self._spn_line_spacing.setValue(1.0)
            elif rule == LineSpacingRule.ONE_POINT_FIVE:
                self._spn_line_spacing.setValue(1.5)
            elif rule == LineSpacingRule.DOUBLE:
                self._spn_line_spacing.setValue(2.0)
            elif rule == LineSpacingRule.MULTIPLE:
                self._spn_line_spacing.setValue(3.0)
            self._spn_line_spacing.setSuffix("")

    def _on_line_spacing_changed(self):
        rule = LineSpacingRule(self._cbx_line_spacing_rule.currentIndex())
        if rule < LineSpacingRule.AT_LEAST:
            self._cbx_line_spacing_rule.currentIndexChanged.disconnect()
            self._cbx_line_spacing_rule.setCurrentIndex(LineSpacingRule.MULTIPLE)
            self._cbx_line_spacing_rule.currentIndexChanged.connect(self._on_line_spacing_rule_changed)

    def accept(self):
        special_indent_type             = SpecialIndentType(self._cbx_indent_spec_type.currentIndex())
        coef                            = 1 if special_indent_type != SpecialIndentType.OUTDENT else -1
        special_indent                  = self._spn_indent_special.value()

        self._data.outline_level        = OutlineLevel(self._cbx_outline_level.currentIndex())
        self._data.h_alignment          = HorizontalAlignment(self._cbx_h_alignment.currentIndex())
        self._data.line_spacing_rule    = LineSpacingRule(self._cbx_line_spacing_rule.currentIndex())
        self._data.line_spacing         = self._spn_line_spacing.value()
        self._data.right_indent         = self._spn_indent_right.value()
        self._data.left_indent          = self._spn_indent_left.value()
        self._data.after_spacing        = self._spn_spacing_after.value()
        self._data.before_spacing       = self._spn_spacing_before.value()
        self._data.special_indent       = special_indent * coef if special_indent is not None else None
        self._data.special_indent_type  = special_indent_type
        super().accept()