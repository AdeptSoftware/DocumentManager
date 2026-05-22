# check_tab_widget.py - QTabWidget с QCheckBox'ами
from PyQt5.QtWidgets import QTabWidget, QWidget, QCheckBox, QTabBar, QHBoxLayout, QLabel
from PyQt5.QtCore    import pyqtSignal, Qt


class QCheckTabWidget(QTabWidget):
    """ Класс вкладки с CheckBox'ами """
    a_checkboxClicked = pyqtSignal(int, bool)

    def a_addTab(self, widget, title, checked):
        index    = super().count()
        # Создадим заголовок с checkbox
        header   = QWidget()
        checkbox = QCheckBox()
        layout   = QHBoxLayout(header)
        layout.addWidget(checkbox)
        layout.addWidget(QLabel(title))
        layout.setContentsMargins(0, 0, 0, 0)
        # Создаем вкладку
        super().addTab(widget, "")
        super().tabBar().setTabButton(index, QTabBar.LeftSide, header)
        # Настроим checkbox
        checkbox.setChecked(checked)
        checkbox.clicked.connect(lambda state, idx=index: self._on_checkbox_clicked(idx, state))

    def _on_checkbox_clicked(self, index, state):
        self.a_checkboxClicked.emit(index, (state == Qt.Checked))

    def a_getCheck(self, index) -> bool:
        header   = super().tabBar().tabButton(index, QTabBar.LeftSide)
        checkbox = header.findChild(QCheckBox)
        return checkbox.isChecked()

    def a_setCheck(self, index, checked: bool):
        header   = super().tabBar().tabButton(index, QTabBar.LeftSide)
        checkbox = header.findChild(QCheckBox)
        checkbox.setChecked(checked)
