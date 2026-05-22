# popup_list_view.py
from PyQt5.Qt                       import Qt, QModelIndex, QStandardItemModel, QStandardItem
from PyQt5.QtWidgets                import QListView, QHBoxLayout
from PyQt5.QtCore                   import pyqtSignal
from PyQt5.QtGui                    import QIcon
from classes.qt.composite_objects   import QAbstractCompositePopupDialog


class QPopupListView(QAbstractCompositePopupDialog):
    """ Popup-список, как в ComboBox, с возможностью одновременной установки иконок и текста """
    clicked = pyqtSignal(QModelIndex)

    def _init_userinterface(self):
        self._listview = QListView()

    def _setup_layouts(self):
        layout = QHBoxLayout()
        layout.addWidget(self._listview)
        layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._listview.clicked.connect(self._on_listview_clicked)

    def _setup_controls(self):
        self._listview.setModel(QStandardItemModel())

    def _on_listview_clicked(self, index: QModelIndex):
        self.clicked.emit(index)
        self.accept()

    def a_addItem(self, icon: QIcon, text: str):
        model : QStandardItemModel = self._listview.model()
        model.appendRow([QStandardItem(icon, text)])

    def setEditTriggers(self, triggers):
        self._listview.setEditTriggers(triggers)

    def currentIndex(self) -> int:
        return self._listview.currentIndex().row()

    def setCurrentIndex(self, index: int):
        self._listview.setCurrentIndex(self._listview.model().index(index, 0))