# popup_text_font.py
from PyQt5.QtWidgets                import QHBoxLayout, QGridLayout, QComboBox
from PyQt5.Qt                       import Qt, QIcon, QPixmap, QFontDatabase, QFont, QAbstractItemView, QRegExp
from PyQt5.QtGui                    import QColor, QStandardItemModel, QStandardItem, QRegExpValidator
from formatting.structures import TextFont, UnderlineType, StrikethroughType, ColorIndex
from classes.qt.push_button_ex      import QPushButtonEx, QPushButtonExMode
from classes.qt.popup_list_view     import QPopupListView
from classes.qt.popup_color_picker  import QPopupColorPicker
from classes.qt.composite_objects   import QAbstractCompositePopupDialog
from enum                           import IntEnum
from typing                         import List


class _DTFButton(IntEnum):
    BOLD                            = 0
    ITALIC                          = 1
    UNDERLINE                       = 2
    STRIKEOUT                       = 3
    SUBSCRIPT                       = 4
    SUPERSCRIPT                     = 5
    PARAGRAPH_COLOR                 = 6
    HIGHLIGHT_COLOR                 = 7
    UNDERLINE_COLOR                 = 8


class PopupTextFontDialog(QAbstractCompositePopupDialog):
    _TEXT_COLOR                     = Qt.black
    _UNDERLINE_COLOR                = Qt.black
    _HIGHLIGHT_COLOR                = Qt.yellow

    def __init__(self, parent, data: TextFont):
        assert data is not None
        self._data                  = data
        self._icons                 = None                                                                              # type: List[QIcon]
        super().__init__(parent, (350, 70))

    def _init_userinterface(self):
        self._cbx_name              = QComboBox()
        self._cbx_size              = QComboBox()
        self._btn_bold              = QPushButtonEx(mode=QPushButtonExMode.TRISTATE)
        self._btn_italic            = QPushButtonEx(mode=QPushButtonExMode.TRISTATE)
        self._btn_underline         = QPushButtonEx(mode=QPushButtonExMode.CHECKED)
        self._btn_strikethrough     = QPushButtonEx(mode=QPushButtonExMode.CHECKED)
        self._btn_subscript         = QPushButtonEx(mode=QPushButtonExMode.TRISTATE)
        self._btn_superscript       = QPushButtonEx(mode=QPushButtonExMode.TRISTATE)
        self._btn_text_color        = QPushButtonEx(mode=QPushButtonExMode.CHECKED)
        self._btn_highlight_index   = QPushButtonEx(mode=QPushButtonExMode.CHECKED)
        self._btn_underline_color   = QPushButtonEx(mode=QPushButtonExMode.CHECKED)

    def _setup_layouts(self):
        layout1 = QHBoxLayout()
        layout1.addWidget(self._cbx_name)
        layout1.addWidget(self._cbx_size)

        layout2 = QHBoxLayout()
        layout2.addWidget(self._btn_bold)
        layout2.addWidget(self._btn_italic)
        layout2.addWidget(self._btn_underline)
        layout2.addWidget(self._btn_strikethrough)
        layout2.addWidget(self._btn_subscript)
        layout2.addWidget(self._btn_superscript)
        layout2.addWidget(self._btn_text_color)
        layout2.addWidget(self._btn_highlight_index)
        layout2.addWidget(self._btn_underline_color)

        layout = QGridLayout()
        layout.addLayout(layout1, 0, 0)
        layout.addLayout(layout2, 1, 0)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(2)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_strikethrough.clicked.connect(self._on_strikethrough_callback)
        self._btn_underline.clicked.connect(self._on_underline_callback)
        self._btn_text_color.clicked.connect(self._on_text_color_callback)
        self._btn_highlight_index.clicked.connect(self._on_highlight_index_callback)
        self._btn_underline_color.clicked.connect(self._on_underline_color_callback)

        self._btn_superscript.clicked.connect(self._on_superscript_callback)
        self._btn_subscript.clicked.connect(self._on_subscript_callback)

        self._btn_underline.a_setToolbox(self._on_underline_tool_callback)
        self._btn_strikethrough.a_setToolbox(self._on_strikeout_tool_callback)
        self._btn_text_color.a_setToolbox(self._on_text_color_toolbox_callback)
        self._btn_highlight_index.a_setToolbox(self._on_highlight_index_toolbox_callback)
        self._btn_underline_color.a_setToolbox(self._on_underline_color_toolbox_callback)

    def _setup_controls(self):
        atlas = QPixmap("icons/atlas32.png")
        icons = [QIcon(atlas.copy(index*32, 64, 32, 32)) for index in range(9)]
        ctrls = [self._btn_bold, self._btn_italic, self._btn_underline, self._btn_strikethrough, self._btn_subscript,
                 self._btn_superscript, self._btn_text_color, self._btn_highlight_index, self._btn_underline_color]
        self._icons = icons

        self._cbx_size.setFixedWidth(50)
        for index, ctrl in enumerate(ctrls):
            ctrl.setIcon(icons[index])
            ctrl.setFixedSize(32 + 8 * int(ctrl.a_hasToolbox()), 32)

        sizes  = ["", "8", "9", "10", "11", "12", "14", "16", "18", "20", "22", "24", "26", "36", "48", "72"]
        self._cbx_size.addItems(sizes)
        self._cbx_size.setEditable(True)
        self._cbx_size.setFixedWidth(65)
        self._cbx_size.setValidator(QRegExpValidator(QRegExp(r"^([1-9]\d?\d?([\.,]5)?)$")))

        self._init_font_list()

        self._btn_bold.setChecked(self._data.bold)
        self._btn_italic.setChecked(self._data.italic)
        self._btn_subscript.setChecked(self._data.subscript)
        self._btn_superscript.setChecked(self._data.superscript)
        self._btn_underline.setChecked(self._data.underline != UnderlineType.AUTO)
        self._btn_strikethrough.setChecked(self._data.strikethrough != UnderlineType.AUTO)
        self._btn_text_color.setChecked(self._data.text_color is not None)
        self._btn_highlight_index.setChecked(self._data.highlight_index != ColorIndex.NONE)
        self._btn_underline_color.setChecked(self._data.underline_color is not None)

        unchecked_color = QColor(192, 192, 192, 120)
        self._btn_underline.a_setColors(unchecked=unchecked_color)
        self._btn_strikethrough.a_setColors(unchecked=unchecked_color)
        self._btn_text_color.a_setColors(unchecked=unchecked_color)
        self._btn_highlight_index.a_setColors(unchecked=unchecked_color)
        self._btn_underline_color.a_setColors(unchecked=unchecked_color)

        if self._data.size is not None:
            self._cbx_size.setCurrentText(str(self._data.size).replace('.', ','))

        index = self._data.highlight_index
        flag  = self._data.highlight_index == ColorIndex.NONE
        color = QColor(self._HIGHLIGHT_COLOR) if flag else QPopupColorPicker.a_getColorByIndex(index)
        self._set_color(self._btn_highlight_index, icons[_DTFButton.HIGHLIGHT_COLOR], color)

        color = QColor(self._TEXT_COLOR) if self._data.text_color is None else self._data.text_color
        self._set_color(self._btn_text_color, icons[_DTFButton.PARAGRAPH_COLOR], color)

        color = QColor(self._UNDERLINE_COLOR) if self._data.underline_color is None else self._data.underline_color
        self._set_color(self._btn_underline_color, icons[_DTFButton.UNDERLINE_COLOR], color)

    def _setup_tooltips(self):
        self._btn_bold.setToolTip("Полужирный")
        self._btn_italic.setToolTip("Курсив")
        self._btn_underline.setToolTip("Подчеркнутый")
        self._btn_strikethrough.setToolTip("Зачеркнутый")
        self._btn_subscript.setToolTip("Подстрочный знак")
        self._btn_superscript.setToolTip("Надстрочный знак")
        self._btn_text_color.setToolTip("Цвет шрифта")
        self._btn_highlight_index.setToolTip("Цвет выделения текста")
        self._btn_underline_color.setToolTip("Цвет подчеркивания")

    def _init_font_list(self):
        values = ["Times New Roman", "Calibri"]
        items  = QFontDatabase().families()
        fonts  = [ items.pop(items.index(value)) for value in values if value in items ] + items
        model  = QStandardItemModel()
        model.appendRow(QStandardItem("[Любой шрифт]"))
        for name in fonts:
            item = QStandardItem(name)
            item.setFont(QFont(name, 10))
            model.appendRow(item)
        self._cbx_name.setModel(model)

        if self._data.name is not None and self._data.name in fonts:
            self._cbx_name.setCurrentIndex(fonts.index(self._data.name) + 1)

    @staticmethod
    def _set_color(ctrl: QPushButtonEx, icon: QIcon, color: QColor | int):
        color  = Qt.white if color is None else (QColor.fromRgb(color) if isinstance(color, int) else color)
        pixmap = icon.pixmap(32, 32)
        image  = pixmap.toImage()
        for x in range(image.width()):
            for y in range(image.height()):
                if image.pixelColor(x, y) == Qt.white:
                    image.setPixelColor(x, y, color)
        ctrl.setIcon(QIcon(QPixmap.fromImage(image)))

    def _popup_listview_from_atlas(self, ctrl, img_x, img_y, img_w, img_h, items, current_index):
        listview = QPopupListView(self)
        atlas    = QPixmap("icons/atlas32.png")
        atlas.setMask(atlas.createMaskFromColor(Qt.white))  # Прозрачность
        for index, item in enumerate(items):
            listview.a_addItem(QIcon(atlas.copy(img_x + (index * img_w), img_y, img_w, img_h)), item)
        listview.setFixedWidth(200)
        listview.setCurrentIndex(current_index)
        listview.setEditTriggers(QAbstractItemView.NoEditTriggers)
        if listview.exec_(ctrl.mapToGlobal(ctrl.rect().bottomLeft())):
            index = listview.currentIndex()
            ctrl.setChecked(None if index == 0 else True)
            return index
        return current_index

    def _on_strikeout_tool_callback(self):
        index = self._data.strikethrough + 1
        items = ["[Без изменений]", "Без зачеркивания", "Одинарное", "Двойное"]
        index = self._popup_listview_from_atlas(self._btn_strikethrough, 0, 96, 32, 32, items, index)
        self._data.strikethrough = StrikethroughType(index - 1)

    def _on_underline_tool_callback(self):
        items = ["[Без изменений]", "Без подчеркивания", "Только слова", "Одинарное", "Двойное", "Точечное",
                 "Пунктирное", "Длинный штрих", "Точка-тире", "Точка-точка-тире", "Волнистое", "Двойное волнистое",
                 "Толстое одинарное", "Толстое точечное", "Толстое пунктирное", "Толстое с длинным штрихом",
                 "Толстое точка-тире", "Толстое точка-точка-тире", "Толстое волнистое"]
        index = self._popup_listview_from_atlas(self._btn_underline, 0, 128, 32, 32, items, self._data.underline + 1)
        self._data.underline = UnderlineType(index - 1)

    def _on_clr_callback(self, ctrl, color_value: int | None, icon_type, other_colors=True) -> int | None:
        color = None if color_value is None else QColor(color_value)
        popup = QPopupColorPicker(color, other_colors)
        popup.move(ctrl.mapToGlobal(ctrl.rect().bottomLeft()))
        if popup.exec_():
            ctrl.setChecked(True)
            color = popup.a_getColor()
            self._set_color(ctrl, self._icons[icon_type], color)
        return None if color is None else color.rgb()

    def _on_text_color_toolbox_callback(self):
        _type = _DTFButton.PARAGRAPH_COLOR
        self._data.text_color = self._on_clr_callback(self._btn_text_color, self._data.text_color, _type)

    def _on_highlight_index_toolbox_callback(self):
        _type = _DTFButton.HIGHLIGHT_COLOR
        if self._data.highlight_index == ColorIndex.NONE:
            color_value = None
        else:
            color_value = QPopupColorPicker.a_getColorByIndex(self._data.highlight_index).rgb()
        color_value = self._on_clr_callback(self._btn_highlight_index, color_value, _type, False)
        index = ColorIndex.NONE if color_value is None else QPopupColorPicker.a_getColorIndex(QColor(color_value))
        self._data.highlight_index = ColorIndex(index)

    def _on_underline_color_toolbox_callback(self):
        _type = _DTFButton.UNDERLINE_COLOR
        self._data.underline_color = self._on_clr_callback(self._btn_underline_color, self._data.underline_color, _type)

    def _on_strikethrough_callback(self):
        if self._btn_strikethrough.isChecked() and self._data.strikethrough == StrikethroughType.AUTO:
            self._data.strikethrough = StrikethroughType.SINGLE

    def _on_underline_callback(self):
        if self._btn_underline.isChecked() and self._data.underline == UnderlineType.AUTO:
            self._data.underline = UnderlineType.SINGLE

    def _on_text_color_callback(self):
        if self._btn_text_color.isChecked() and self._data.text_color is None:
            self._data.text_color = QColor(self._TEXT_COLOR).rgb()

    def _on_highlight_index_callback(self):
        if self._btn_highlight_index.isChecked() and self._data.highlight_index == ColorIndex.NONE:
            self._data.highlight_index = ColorIndex(QPopupColorPicker.a_getColorIndex(QColor(self._HIGHLIGHT_COLOR)))

    def _on_underline_color_callback(self):
        if self._btn_underline_color.isChecked() and self._data.underline_color is None:
            self._data.underline_color = QColor(self._UNDERLINE_COLOR).rgb()

    def _on_script_callback(self, superscript_clicked):
        subscript   = self._btn_subscript.isChecked()
        superscript = self._btn_superscript.isChecked()
        if subscript and superscript:
            if superscript_clicked:
                self._btn_subscript.setChecked(False)
            else:
                self._btn_superscript.setChecked(False)

    def _on_subscript_callback(self):
        self._on_script_callback(False)

    def _on_superscript_callback(self):
        self._on_script_callback(True)

    def closeEvent(self, event):
        self._data.bold         = self._btn_bold.isChecked()
        self._data.italic       = self._btn_italic.isChecked()
        self._data.subscript    = self._btn_subscript.isChecked()
        self._data.superscript  = self._btn_superscript.isChecked()
        self._data.name         = self._cbx_name.currentText()
        self._data.size         = float(self._cbx_size.currentText().replace(',', '.') or 0)

        if self._cbx_name.currentIndex() == 0:
            self._data.name     = None
        if self._data.size == 0:
            self._data.size     = None

        if not self._btn_text_color.isChecked():
            self._data.text_color = None
        if not self._btn_highlight_index.isChecked():
            self._data.highlight_index = ColorIndex.NONE
        if not self._btn_underline_color.isChecked():
            self._data.underline_color = None
        if not self._btn_underline.isChecked():
            self._data.underline = UnderlineType.AUTO
        if not self._btn_strikethrough.isChecked():
            self._data.strikethrough = StrikethroughType.AUTO

        super().closeEvent(event)