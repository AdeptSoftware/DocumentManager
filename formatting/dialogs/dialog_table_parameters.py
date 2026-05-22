# dialog_table_parameters.py - диалог "Параметры таблицы"
from PyQt5.QtWidgets                import QLabel, QGridLayout, QVBoxLayout, QPushButton
from formatting.structures import TableParameters, Margins
from classes.qt.composite_objects   import QAbstractCompositeDialog
from classes.qt.tristate_check_box  import QTriCheckBox
from classes.qt.spin_box_ex         import QSpinBoxEx


class TableParametersDialog(QAbstractCompositeDialog):
    def __init__(self, parent, data: TableParameters):
        assert data is not None
        self._data                      = data
        super().__init__(parent, "Параметры таблицы")

    def _init_userinterface(self):
        # Поля ячеек
        self._lbl_table_margins         = QLabel("Поля ячеек по умолчанию")
        self._lbl_table_margin_top      = QLabel("верхнее:")
        self._lbl_table_margin_left     = QLabel("левое:")
        self._lbl_table_margin_bottom   = QLabel("нижнее:")
        self._lbl_table_margin_right    = QLabel("правое:")
        self._spn_table_margin_top      = QSpinBoxEx(suffix=" см")
        self._spn_table_margin_left     = QSpinBoxEx(suffix=" см")
        self._spn_table_margin_bottom   = QSpinBoxEx(suffix=" см")
        self._spn_table_margin_right    = QSpinBoxEx(suffix=" см")
        # Интервалы между ячейками
        self._lbl_cell_spacing          = QLabel("Интервалы между ячейками по умолчанию")
        self._chk_cell_spacing          = QTriCheckBox("Интервалы между ячейками:")
        self._spn_cell_spacing          = QSpinBoxEx(suffix=" см")
        # Параметры таблицы
        self._lbl_table_parameters      = QLabel("Параметры")
        self._chk_table_autofit         = QTriCheckBox("Автоподбор размеров по содержимому")
        # Dialog Buttons
        self._btn_accept                = QPushButton("ОК")
        self._btn_reject                = QPushButton("Отмена")

    def _setup_layouts(self):
        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_table_margins,          0, 0)

        layout2 = QGridLayout()
        layout2.addWidget(self._lbl_table_margin_top,       0, 0)
        layout2.addWidget(self._spn_table_margin_top,       0, 1)
        layout2.addWidget(self._lbl_table_margin_left,      0, 2)
        layout2.addWidget(self._spn_table_margin_left,      0, 3)
        layout2.addWidget(self._lbl_table_margin_bottom,    1, 0)
        layout2.addWidget(self._spn_table_margin_bottom,    1, 1)
        layout2.addWidget(self._lbl_table_margin_right,     1, 2)
        layout2.addWidget(self._spn_table_margin_right,     1, 3)
        layout2.setContentsMargins(5, 0, 0, 0)

        layout3 = QGridLayout()
        layout3.addWidget(self._lbl_cell_spacing,           0, 0)

        layout4 = QGridLayout()
        layout4.addWidget(self._chk_cell_spacing,           0, 0)
        layout4.addWidget(self._spn_cell_spacing,           0, 1)

        layout5 = QGridLayout()
        layout5.addWidget(self._lbl_table_parameters,       0, 0)

        layout6 = QGridLayout()
        layout6.addWidget(self._chk_table_autofit,          0, 0)

        layout7 = QGridLayout()
        layout7.addWidget(self._btn_accept,                 0, 0)
        layout7.addWidget(self._btn_reject,                 0, 1)

        layout = QVBoxLayout()
        layout.addLayout(layout1)
        layout.addLayout(layout2)
        layout.addLayout(layout3)
        layout.addLayout(layout4)
        layout.addLayout(layout5)
        layout.addLayout(layout6)
        layout.addLayout(layout7)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_accept.clicked.connect(self.accept)
        self._btn_reject.clicked.connect(self.reject)
        self._chk_cell_spacing.clicked.connect(self._on_chk_cell_spacing_clicked)

    def _setup_controls(self):
        self._chk_cell_spacing.setChecked(self._data.use_spacing)
        self._spn_cell_spacing.setDisabled(not self._data.use_spacing)
        self._spn_cell_spacing.setValue(self._data.spacing)
        self._chk_table_autofit.setChecked(self._data.autofit)

        self._spn_table_margin_bottom.setFixedWidth(125)
        self._spn_table_margin_right.setFixedWidth(125)
        self._spn_table_margin_left.setFixedWidth(125)
        self._spn_table_margin_top.setFixedWidth(125)
        self._spn_cell_spacing.setFixedWidth(125)

        if self._data.margins:
            self._spn_table_margin_bottom.setValue(self._data.margins.bottom)
            self._spn_table_margin_right.setValue(self._data.margins.right)
            self._spn_table_margin_left.setValue(self._data.margins.left)
            self._spn_table_margin_top.setValue(self._data.margins.top)

    def _on_chk_cell_spacing_clicked(self):
        self._spn_cell_spacing.setValue(None)
        self._spn_cell_spacing.setDisabled(not self._chk_cell_spacing.isChecked())

    def accept(self):
        self._data.autofit      = self._chk_table_autofit.isChecked()
        self._data.use_spacing  = self._chk_cell_spacing.isChecked()
        self._data.spacing      = self._spn_cell_spacing.value()
        self._data.margins      = Margins({
                                    "left":   self._spn_table_margin_left.value(),
                                    "top":    self._spn_table_margin_top.value(),
                                    "right":  self._spn_table_margin_right.value(),
                                    "bottom": self._spn_table_margin_bottom.value()
                                  })
        if self._data.use_spacing and self._data.spacing is None:
            self._data.use_spacing = None
        if self._data.margins.compare(Margins()):
            self._data.margins = None
        super().accept()