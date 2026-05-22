# tab_formatting.py - вкладка форматирования
from PyQt5.QtWidgets    import QWidget, QGridLayout, QLabel
from PyQt5.QtCore       import Qt
from datetime           import datetime
from pathlib            import Path
import json


class TabAbout(QWidget):
    """ Вкладка на главной "О программе" """
    def __init__(self, parent, path="version.json"):
        super().__init__(parent)

        file  = Path(path)
        data  = json.loads(file.read_text())
        text  = f"build #{data["build"]} от {datetime.fromtimestamp(data["time"]).strftime("%d.%m.%Y")}"

        label = QLabel()
        label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)
        label.setText(
            f"DocumentManager ver.{data["version"]} ({text})\n\n"
            f"Автор: Дмитрий Сурков\n"
            f"e-mail: surkov.dmitr@mail.ru"
        )

        layout = QGridLayout()
        layout.addWidget(label)
        self.setLayout(layout)