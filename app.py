# app.py - класс приложения
import sys
from PyQt5.QtGui        import QIcon
from PyQt5.QtCore       import QPoint, Qt
from PyQt5.QtWidgets    import QApplication, QDialog, QWidget, QVBoxLayout


class Application:
    """ Класс-обёртка над QApplication, содержащий главное окно приложения """
    def __init__(self, w : int, h : int, title : str, icon : str=None, version : str = None):
        """
        :param w: высота окна
        :param h: ширина окна
        :param title: текст заголовка окна
        :param icon: путь до иконки окна
        """
        self._app = QApplication(sys.argv)
        self._wnd = QDialog()

        # Настроим внешний вид главного окна
        assert w > 0 and h > 0
        self._wnd.setGeometry(0, 0, w, h)
        self._wnd.setWindowIcon(QIcon(icon))
        self._wnd.setWindowTitle(f"{title} {f'v.{version}' if version else ''}")
        self._wnd.setWindowFlags(self._wnd.windowFlags() & ~Qt.WindowContextHelpButtonHint)

    def set(self, widget : QWidget):
        """ Установка widget на главное окно """
        if not widget:
            raise RuntimeError("Application error: widget invalid!")
        layout = QVBoxLayout()
        layout.addWidget(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        self._wnd.setLayout(layout)

    def move_to_center(self):
        """ Расположение главного окна приложения по центру """
        scr_rect = self._app.desktop().screenGeometry()
        wnd_size = self._wnd.size()
        wnd_pt   = QPoint(int((scr_rect.width()  - wnd_size.width())  / 2),
                          int((scr_rect.height() - wnd_size.height()) / 2))
        self._wnd.move(wnd_pt)

    def run(self):
        """ Запуск приложения """
        self._wnd.show()
        sys.exit(self._app.exec_())

    def set_window_title(self, title: str):
        self._wnd.setWindowTitle(title)
