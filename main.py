# main.py - виджет главного окна
from PyQt5.QtWidgets                import QWidget, QTabWidget, QVBoxLayout
from formatting.tabs.tab_formatting import FormattingTab
from about.tab_about                import TabAbout


class MainWidget(QWidget):
    """ Содержимое главного окна приложения """
    def __init__(self):
        super().__init__()
        self._tab = QTabWidget()

        self._init_userinterface()
        self._create_tabs()

    def _create_tabs(self):
        self._tab.addTab(FormattingTab(self), "Форматирование")
        self._tab.addTab(TabAbout(self),        "О программе")

    def _init_userinterface(self):
        layout = QVBoxLayout()
        layout.addWidget(self._tab)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(5)
        self.setLayout(layout)