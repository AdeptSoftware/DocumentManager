# dialog_table_parameters.py - диалог "Свойства таблицы"
from PyQt5.QtWidgets                import QLabel, QGridLayout, QPushButton
from formatting.structures import TableProperties, HorizontalAlignment
from classes.qt.composite_objects   import QAbstractCompositeDialog
from classes.qt.preset_combo_box    import QPresetComboBox
from classes.qt.spin_box_ex         import QSpinBoxEx


class TablePropertiesDialog(QAbstractCompositeDialog):
    def __init__(self, parent, data: TableProperties):
        assert data is not None
        self._data                  = data
        super().__init__(parent, "Свойства таблицы", (275, 150))

    def _init_userinterface(self):
        # Размер
        self._lbl_size              = QLabel("Размеры")
        self._lbl_preferred_width   = QLabel("Ширина таблицы:")
        self._spn_preferred_width   = QSpinBoxEx(suffix=" см")
        # Выравнивание
        self._lbl_alignment         = QLabel("Выравнивание")
        self._lbl_indent            = QLabel("Отступ слева:")
        self._spn_indent            = QSpinBoxEx(suffix=" см")
        self._lbl_h_alignment       = QLabel("По горизонтали:")
        self._cbx_h_alignment       = QPresetComboBox()
        # Dialog Buttons
        self._btn_accept            = QPushButton("ОК")
        self._btn_reject            = QPushButton("Отмена")

    def _setup_layouts(self):
        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_size,               0, 0)
        layout1.addWidget(self._lbl_preferred_width,    1, 0)
        layout1.addWidget(self._spn_preferred_width,    1, 1)

        layout2 = QGridLayout()
        layout2.addWidget(self._lbl_alignment,          0, 0)
        layout2.addWidget(self._lbl_h_alignment,        1, 0)
        layout2.addWidget(self._cbx_h_alignment,        1, 1)
        layout2.addWidget(self._lbl_indent,             2, 0)
        layout2.addWidget(self._spn_indent,             2, 1)
        layout2.setContentsMargins(0, 5, 0, 0)

        layout3 = QGridLayout()
        layout3.addWidget(self._btn_accept,             0, 0)
        layout3.addWidget(self._btn_reject,             0, 1)

        layout = QGridLayout()
        layout.addLayout(layout1,                       0, 0)
        layout.addLayout(layout2,                       1, 0)
        layout.addLayout(layout3,                       2, 0)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(2)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_reject.clicked.connect(self.reject)
        self._btn_accept.clicked.connect(self.accept)
        self._cbx_h_alignment.currentIndexChanged.connect(self._on_alignment_changed)

    def _setup_controls(self):
        self._cbx_h_alignment.a_presetHorizontalAlignment(justify=False)

        self._spn_indent.setFixedWidth(125)
        self._cbx_h_alignment.setFixedWidth(125)
        self._spn_preferred_width.setFixedWidth(125)

        self._spn_indent.setValue(self._data.indent_left)
        self._cbx_h_alignment.setCurrentIndex(self._data.alignment)
        self._spn_preferred_width.setValue(self._data.preferred_width)

        self._spn_indent.setDisabled(self._data.alignment != HorizontalAlignment.LEFT)

    def _on_alignment_changed(self):
        disabled = HorizontalAlignment(self._cbx_h_alignment.currentIndex()) != HorizontalAlignment.LEFT
        self._spn_indent.setDisabled(disabled)
        if disabled:
            self._spn_indent.setValue(None)

    def accept(self):
        self._data.preferred_width  = self._spn_preferred_width.value()
        self._data.alignment        = HorizontalAlignment(self._cbx_h_alignment.currentIndex())
        self._data.indent_left      = self._spn_indent.value()
        super().accept()
