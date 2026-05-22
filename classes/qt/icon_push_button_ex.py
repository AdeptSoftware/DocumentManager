# icon_push_button_ex.py
from classes.qt.push_button_ex  import QPushButtonEx, Qt, QPushButtonExMode
from PyQt5.QtGui                import QIcon, QColor
from typing                     import List


class QIconPushButtonEx(QPushButtonEx):
    def __init__(self):
        super().__init__(None, QPushButtonExMode.CHECKED)
        self._checked_color     = QColor(  0, 102, 204, 120)  # Голубой
        self._unchecked_color   = QColor(255, 255, 255,   0)  # Без фона
        self._icons             = [ QIcon() ]
        self._current_icon      = -1

    def _on_clicked(self):
        self.a_setState(self._current_icon + 1)
        self.update()

    def a_getState(self) -> int:
        return self._current_icon

    def a_setState(self, value: int):
        if value < 0 or value >= len(self._icons):
            self._current_icon  = -1
            self._state         = Qt.Unchecked
            self.setIcon(self._icons[0])
        else:
            self._current_icon  = value
            self._state         = Qt.Checked
            self.setIcon(self._icons[self._current_icon])

    def a_setIcons(self, icons: List[QIcon]):
        assert icons
        self._icons = icons
        self.a_setState(-1)