# dialog_table_borders.py - диалог "Границы таблицы"
from PyQt5.QtWidgets                import QLabel, QPushButton, QGridLayout, QComboBox
from PyQt5.QtGui                    import QPixmap, QIcon
from PyQt5.Qt                       import QColor, Qt
from formatting.structures import TableBorders, TableBorder, BorderPattern, TableShading, ShadingPattern
from formatting.utils               import init_struct
from classes.qt.composite_objects   import QAbstractCompositeDialog
from classes.qt.popup_color_picker  import QPopupColorPicker
from classes.qt.preset_combo_box    import QPresetComboBox


class TableBordersAndShadingDialog(QAbstractCompositeDialog):
    _DEFAULT_SHADING_COLOR = QColor(255, 255, 255)
    _DEFAULT_BORDER_COLOR  = QColor(0, 0, 0)

    def __init__(self, parent, borders: TableBorders, shading: TableShading):
        assert borders is not None and shading is not None
        self._data_shading          = shading
        self._data_borders          = borders
        self._data_borders.left     = init_struct(TableBorder, self._data_borders.left)
        self._data_borders.top      = init_struct(TableBorder, self._data_borders.top)
        self._data_borders.right    = init_struct(TableBorder, self._data_borders.right)
        self._data_borders.bottom   = init_struct(TableBorder, self._data_borders.bottom)
        # Буферные переменные
        self._border_color          = None if borders.left.color is None else QColor.fromRgba(borders.left.color)
        self._shading_color         = None if shading.color is None else QColor.fromRgba(shading.color)
        super().__init__(parent, "Границы и заливка", (440, 140))

    def _init_userinterface(self):
        # Границы
        self._lbl_border            = QLabel("Границы")
        self._lbl_border_type       = QLabel("Тип:")
        self._cbx_border_type       = QPresetComboBox()
        self._btn_border_color      = QPushButton()
        self._lbl_border_width      = QLabel("Толщина:")
        self._cbx_border_width      = QComboBox()
        # Заливка
        self._lbl_shading           = QLabel("Заливка")
        self._lbl_shading_pattern   = QLabel("Узор:")
        self._cbx_shading_pattern   = QPresetComboBox()
        self._btn_shading_color     = QPushButton()
        # Dialog Buttons
        self._btn_accept            = QPushButton("ОК")
        self._btn_reject            = QPushButton("Отмена")

    def _setup_layouts(self):
        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_border_type,    0, 0)
        layout1.addWidget(self._cbx_border_type,    0, 1)
        layout1.addWidget(self._btn_border_color,   0, 2)

        layout2 = QGridLayout()
        layout2.addWidget(self._lbl_border_width,   0, 0)
        layout2.addWidget(self._cbx_border_width,   0, 1)

        layout3 = QGridLayout()
        layout3.addWidget(self._lbl_shading_pattern,0, 0)
        layout3.addWidget(self._cbx_shading_pattern,0, 1)
        layout3.addWidget(self._btn_shading_color,  0, 2)

        layout = QGridLayout()
        layout.addWidget(self._lbl_border,          0, 0)
        layout.addLayout(layout1,                   1, 0)
        layout.addLayout(layout2,                   1, 1)
        layout.addWidget(self._lbl_shading,         2, 0)
        layout.addLayout(layout3,                   3, 0)
        layout.addWidget(self._btn_accept,          4, 0)
        layout.addWidget(self._btn_reject,          4, 1)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_border_color.clicked.connect(self._on_border_color_clicked)
        self._btn_shading_color.clicked.connect(self._on_shading_color_clicked)
        self._btn_accept.clicked.connect(self.accept)
        self._btn_reject.clicked.connect(self.reject)

    def _setup_controls(self):
        border_type_items     = ["[Без изменений]", "Без границ", "Сплошная", "Точечная", "Пунктирная", "Штриховая",
                                 "Точка-тире", "Точка-точка-тире", "Двойная", "Тройная"]
        border_type_items    += [""]*(len(BorderPattern)-10)
        border_type_items[20] = "Двойная волнистая"
        border_type_items[19] = "Волнистая"

        border_width_keys     = [None, 0.00, 0.25, 0.50, 0.75, 1.00, 1.50, 2.25, 3.00, 4.50, 6.00]
        border_width_values   = ["[Без изменений]", "0,00 пт", "0,25 пт", "0,50 пт", "0,75 пт", "1,00 пт",
                                                    "1,50 пт", "2,25 пт", "3,00 пт", "4,50 пт", "6,00 пт"]

        fill_pattern_items    = ["[Без изменений]", "Нет", "Сплошн. (100,0%)", "5,0%", "10,0%", "12,5%", "15,0%",
                                 "20,0%", "25,0%", "30,0%", "35,0%", "37,5%", "40,0%", "45,0%", "50,0%", "55,0%",
                                 "60,0%", "62,5%", "65,0%", "70,0%", "75,0%", "80,0%", "85,0%", "87,5%", "90,0%",
                                 "95,0%", "Темн. гориз.", "Темн. верт.", "Темн. диаг. вниз", "Темн. диаг. вверх",
                                 "Темн. сетка", "Темн. решетка", "Светл. гориз.", "Светл. верт.", "Светл. диаг. вниз",
                                 "Светл. диаг. вверх", "Светл. сетка", "Светл. решетка"]

        self._cbx_border_width.addItems(border_width_values)
        self._cbx_shading_pattern.addItems(fill_pattern_items)
        self._cbx_border_type.addItems(border_type_items)

        atlas = QPixmap("icons/atlas32.png")
        atlas.setMask(atlas.createMaskFromColor(Qt.white))  # Прозрачность
        for index, _ in enumerate(BorderPattern):
            self._cbx_border_type.setItemIcon(index,     QIcon(atlas.copy(index*32,  0, 32, 32)))
        for index, _ in enumerate(ShadingPattern):
            self._cbx_shading_pattern.setItemIcon(index, QIcon(atlas.copy(index * 32, 32, 32, 32)))

        self._cbx_shading_pattern.view().setFixedWidth(175)
        self._cbx_border_type.view().setFixedWidth(175)
        self._btn_border_color.setFixedSize(20, 20)
        self._btn_shading_color.setFixedSize(20, 20)
        self._lbl_shading_pattern.setFixedWidth(40)
        self._lbl_border_type.setFixedWidth(40)

        self._update_border_button(self._border_color, self._data_borders.left.pattern <= BorderPattern.NONE)
        self._update_shading_button(self._shading_color, self._data_shading.pattern   <= ShadingPattern.CLEAR)
        self._cbx_shading_pattern.setCurrentIndex(self._data_shading.pattern)
        self._cbx_border_type.setCurrentIndex(self._data_borders.left.pattern)

        if self._data_borders.left.width in border_width_keys:
            self._cbx_border_width.setCurrentIndex(border_width_keys.index(self._data_borders.left.width))
        else:
            self._cbx_border_width.addItem(f"{round(self._data_borders.left.width, 5)} пт".replace('.', ','))
            self._cbx_border_width.setCurrentIndex(self._cbx_border_width.count() - 1)

    def _setup_tooltips(self):
        self._cbx_shading_pattern.currentIndexChanged.connect(self._on_shading_pattern_changed)
        self._cbx_border_type.currentIndexChanged.connect(self._on_border_type_changed)
        self._btn_border_color.setToolTip("Цвет границы")
        self._btn_shading_color.setToolTip("Цвет заливки")

    @staticmethod
    def _on_color_picker(ctrl, color: QColor) -> QColor:
        popup = QPopupColorPicker(color if color else None)
        if popup.exec_(ctrl.mapToGlobal(ctrl.rect().bottomLeft())):
            return popup.a_getColor()
        return color

    def _on_border_color_clicked(self):
        self._border_color = self._on_color_picker(self._btn_border_color, self._border_color)
        self._update_border_button(self._border_color, False)

    def _on_shading_color_clicked(self):
        self._shading_color = self._on_color_picker(self._btn_shading_color, self._shading_color)
        self._update_shading_button(self._shading_color, False)

    def _update_shading_button(self, color: QColor, disabled: bool):
        self._btn_shading_color.setDisabled(disabled)
        self._btn_shading_color.setText("-" if disabled else "")
        self._btn_shading_color.setStyleSheet(f"""background-color: {(color or self._DEFAULT_SHADING_COLOR).name()};
                                               border: None;""")


    def _update_border_button(self, color: QColor, disabled: bool):
        self._btn_border_color.setDisabled(disabled)
        self._btn_border_color.setText("-" if disabled else "")
        self._btn_border_color.setStyleSheet(f"""border: 2px solid {(color or self._DEFAULT_BORDER_COLOR).name()};
                                                 background-color: white;""")

    def _on_border_type_changed(self):
        border_type = BorderPattern(self._cbx_border_type.currentIndex())
        if border_type <= BorderPattern.NONE:
            self._update_border_button(None, True)
            self._border_color = None
        else:
            self._btn_border_color.setDisabled(False)
            self._btn_border_color.setText("")

    def _on_shading_pattern_changed(self):
        shading_pattern = ShadingPattern(self._cbx_shading_pattern.currentIndex())
        if shading_pattern <= ShadingPattern.CLEAR:
            self._update_shading_button(None, True)
            self._shading_color = None
        else:
            self._btn_shading_color.setDisabled(False)
            self._btn_shading_color.setText("")

    def accept(self):
        width = self._cbx_border_width.currentText()
        width = float(width.replace(" пт", "").replace(',', '.')) if width[0] != '[' else None

        border                          = TableBorder()
        border.width                    = width
        border.color                    = self._border_color.rgb() if self._border_color else None
        border.pattern                  = BorderPattern(self._cbx_border_type.currentIndex())
        if border.compare(TableBorder()):
            border                      = None
        elif border.pattern > BorderPattern.NONE and border.color is None:
            border.color = self._DEFAULT_BORDER_COLOR.rgb()

        self._data_borders.left         = border
        self._data_borders.top          = border
        self._data_borders.right        = border
        self._data_borders.bottom       = border

        self._data_shading.pattern      = ShadingPattern(self._cbx_shading_pattern.currentIndex())
        self._data_shading.color        = self._shading_color.rgb() if self._shading_color else None
        if self._data_shading.pattern > ShadingPattern.CLEAR and self._data_shading.color is None:
            self._data_shading.color = self._DEFAULT_SHADING_COLOR.rgb()

        super().accept()