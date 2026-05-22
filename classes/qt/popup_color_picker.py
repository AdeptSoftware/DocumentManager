# popup_color_picker.py
from PyQt5.QtGui                    import QPalette
from PyQt5.QtWidgets                import QDialog, QPushButton, QGridLayout, QVBoxLayout, QColorDialog
from PyQt5.Qt                       import Qt, QColor
from typing                         import List
from classes.qt.composite_objects   import QAbstractCompositePopupDialog
from classes.qt.push_button_ex      import QPushButtonEx, QPushButtonExMode
from functools                      import partial


class QPopupColorPicker(QAbstractCompositePopupDialog):
    """ Popup-диалог выбора цвета с предустановленным набором """
    _COLORS_IN_ROW = 3
    _COLORS_IN_COL = 5
    _PRESET_COLORS = [
        QColor(255, 255,   0), QColor(  0, 255,   0), QColor(  0, 255, 255), QColor(255,   0, 255), QColor(  0, 0, 255),
        QColor(255,   0,   0), QColor(  0,   0, 128), QColor(  0, 128, 128), QColor(  0, 128,   0), QColor(128, 0, 128),
        QColor(128,   0,   0), QColor(128, 128,   0), QColor(128, 128, 128), QColor(192, 192, 192), QColor(  0, 0,   0),
        QColor(255, 255, 255)
    ]

    def __init__(self, color: QColor | None, other_colors=True):
        assert color is None or isinstance(color, QColor)
        self._other_colors  = other_colors
        self._current_color = color
        super().__init__(None)

    def _init_userinterface(self):
        self._btn_colors    = [ QPushButtonEx() for _ in range(self._COLORS_IN_ROW * self._COLORS_IN_COL) ]
        self._btn_no_color  = QPushButton("Без цвета")
        self._btn_dialog    = QPushButton("Другие цвета")

    def _setup_layouts(self):
        layout1 = QGridLayout()
        for row in range(self._COLORS_IN_ROW):
            for col in range(self._COLORS_IN_COL):
                layout1.addWidget(self._btn_colors[(row * self._COLORS_IN_COL) + col], row, col)

        layout2 = QGridLayout()
        layout2.addWidget(self._btn_no_color, 0, 0)
        layout2.addWidget(self._btn_dialog,   0, 1)

        layout = QVBoxLayout()
        layout.addLayout(layout1)
        layout.addLayout(layout2)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_dialog.clicked.connect(self._on_call_pick_color_dialog)
        self._btn_no_color.clicked.connect(self._on_pick_no_color)
        for index in range(self._COLORS_IN_ROW * self._COLORS_IN_COL):
            self._btn_colors[index].clicked.connect(partial(self._on_pick_color, index))
            self._btn_colors[index].setFixedSize(32, 32)

    def _setup_controls(self):
        for index in range(self._COLORS_IN_ROW * self._COLORS_IN_COL):
            self._btn_colors[index].a_setColors(unchecked=QPopupColorPicker._PRESET_COLORS[index])

        if not self._other_colors:
            self._btn_dialog.setDisabled(True)
            self._btn_dialog.setVisible(False)

    def _on_pick_color(self, index):
        self._current_color = QPopupColorPicker._PRESET_COLORS[index]
        self.accept()

    def _on_pick_no_color(self):
        self._current_color = QColor(255, 255, 255)
        self.accept()

    def _on_call_pick_color_dialog(self):
        color  = Qt.white if self._current_color is None else self._current_color
        dialog = QColorDialog(color, self)
        if dialog.exec_():
            self._current_color = dialog.selectedColor()
            self.accept()

    def a_getColor(self) -> QColor | None:
        return self._current_color

    @staticmethod
    def a_getColorIndex(color: QColor | None) -> int | None:
        for index, preset in enumerate(QPopupColorPicker._PRESET_COLORS):
            if preset == color:
                return index
        return None

    @staticmethod
    def a_getColorByIndex(index: int) -> QColor:
        return QPopupColorPicker._PRESET_COLORS[index]


