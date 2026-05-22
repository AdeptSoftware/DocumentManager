# tab_formatting.py
from PyQt5.QtWidgets                        import QLabel, QLineEdit, QPushButton, QListView, QMessageBox, QFileDialog
from PyQt5.QtWidgets                        import QDialog, QGridLayout, QAbstractItemView, QFrame
from PyQt5.QtWidgets                        import QApplication, QCheckBox
from PyQt5.QtCore                           import QStringListModel, QTimer
from classes.qt.composite_objects           import QAbstractCompositeWidget
from formatting.logic.formatter import Formatter
from formatting.dialogs.dialog_base_style   import FormattingBaseStyleDialog
from formatting.dialogs.dialog_formatting   import FormattingItemDialog
from formatting.data_manager                     import FormattingManager
from classes.settings                       import Settings
from pathlib                                import Path


class FormattingTab(QAbstractCompositeWidget):
    def __init__(self, parent):
        self._formatting_manager = None                                                                                 # type: FormattingManager
        super().__init__(parent)
        self._reset()

        # Загрузка ранее открытых документов
        settings = Settings()
        if settings.formatting.last_fmt_filename:
            self._load(settings.formatting.last_fmt_filename)
        if settings.formatting.last_document:
            self._txt_doc_path.setText(settings.formatting.last_document)
        if settings.formatting.last_style_filename:
            self._update_style_controls(settings.formatting.last_style_filename)

        self._on_expert_mode_changed(settings.formatting.expert_mode, False)
        self._chk_expert_mode.setChecked(settings.formatting.expert_mode)
        self._chk_expert_mode.clicked.connect(self._on_expert_mode_changed)

    def _init_userinterface(self):
        # Файл с настройками форматирования
        self._lbl_file_title        = QLabel("Файл ⃰:")
        self._txt_file_path         = QLineEdit()
        self._btn_file_browse       = QPushButton("🗀")
        self._btn_file_create       = QPushButton("➕")
        # Список правил и управление ими
        self._lbl_items_title       = QLabel("Порядок форматирования:")
        self._lst_items             = QListView()
        self._btn_items_new         = QPushButton("➕")
        self._btn_items_delete      = QPushButton("➖")
        self._btn_items_edit        = QPushButton("🖋️")
        self._btn_items_up          = QPushButton("⬆")
        self._btn_items_down        = QPushButton("⬇")
        # Сохранение и отмена изменений файла
        self._btn_changes_accept    = QPushButton("Сохранить")
        self._btn_changes_decline   = QPushButton("Отменить изменения")
        # Секция обработки документа
        self._chk_expert_mode       = QCheckBox("Эксперт:")
        self._txt_doc_style         = QLineEdit()
        self._btn_doc_style_browse  = QPushButton("🗀")
        self._btn_doc_style_new     = QPushButton("➕")
        self._btn_doc_style_delete  = QPushButton("➖")
        self._btn_doc_style_edit    = QPushButton("🖋️")
        self._lbl_doc_title         = QLabel("Применить к ⃰:")
        self._txt_doc_path          = QLineEdit()
        self._btn_doc_browse        = QPushButton("🗀")
        self._btn_doc_run           = QPushButton("Запуск")

    def _setup_layouts(self):
        layout0 = QGridLayout()
        layout0.addWidget(self._lbl_file_title,      0, 0)
        layout0.addWidget(self._txt_file_path,       0, 1)
        layout0.addWidget(self._btn_file_browse,     0, 2)
        layout0.addWidget(self._btn_file_create,     0, 3)

        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_items_title,     0, 0)
        layout1.addWidget(self._lst_items,           1, 0)

        layout2 = QGridLayout()
        layout2.addWidget(self._btn_items_new,       0, 0)
        layout2.addWidget(self._btn_items_delete,    0, 1)
        layout2.addWidget(self._btn_items_up,        0, 2)
        layout2.addWidget(self._btn_items_down,      0, 3)
        layout2.addWidget(self._btn_items_edit,      0, 4)

        layout3 = QGridLayout()
        layout3.addWidget(self._btn_changes_accept,  0, 0)
        layout3.addWidget(self._btn_changes_decline, 0, 1)

        line    = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setMidLineWidth(2)

        layout4 = QGridLayout()
        layout4.setContentsMargins(10, 5, 5, 5)
        layout4.addWidget(line,                      0, 0)

        layout5 = QGridLayout()
        layout5.addWidget(self._chk_expert_mode,     0, 0)
        layout5.addWidget(self._txt_doc_style,       0, 1)
        layout5.addWidget(self._btn_doc_style_browse,0, 2)
        layout5.addWidget(self._btn_doc_style_new,   0, 3)
        layout5.addWidget(self._btn_doc_style_delete,0, 4)
        layout5.addWidget(self._btn_doc_style_edit,  0, 5)

        layout6 = QGridLayout()
        layout6.addWidget(self._lbl_doc_title,       0, 0)
        layout6.addWidget(self._txt_doc_path,        0, 1)
        layout6.addWidget(self._btn_doc_browse,      0, 2)
        layout6.addWidget(self._btn_doc_run,         0, 3)

        layout = QGridLayout()
        layout.addLayout(layout0, 0, 0)
        layout.addLayout(layout1, 1, 0)
        layout.addLayout(layout2, 2, 0)
        layout.addLayout(layout3, 3, 0)
        layout.addLayout(layout4, 4, 0)
        layout.addLayout(layout5, 5, 0)
        layout.addLayout(layout6, 6, 0)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_file_browse.clicked.connect(self._on_file_browse)
        self._btn_file_create.clicked.connect(self._on_file_create)
        self._btn_items_new.clicked.connect(self._on_new_item)
        self._btn_items_delete.clicked.connect(self._on_del_item)
        self._btn_items_up.clicked.connect(self._on_button_up)
        self._btn_items_down.clicked.connect(self._on_button_down)
        self._btn_items_edit.clicked.connect(self._on_button_edit)
        self._btn_changes_accept.clicked.connect(self._on_accept)
        self._btn_changes_decline.clicked.connect(self._on_decline)
        self._btn_doc_style_browse.clicked.connect(self._on_style_browse)
        self._btn_doc_style_delete.clicked.connect(self._on_style_delete)
        self._btn_doc_style_edit.clicked.connect(self._on_style_edit)
        self._btn_doc_style_new.clicked.connect(self._on_style_new)
        self._btn_doc_browse.clicked.connect(self._on_doc_browse)
        self._btn_doc_run.clicked.connect(self._on_run)
        self._lst_items.doubleClicked.connect(self._on_button_edit)

    def _setup_controls(self):
        self._lst_items.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self._btn_doc_run.setFixedWidth(94)
        self._btn_doc_browse.setFixedWidth(30)
        self._txt_doc_path.setDisabled(True)
        self._txt_doc_path.setPlaceholderText("Выберите *.docx, для которого нужно применить форматирование →")
        self._txt_file_path.setPlaceholderText("Выберите файл с правилами форматирования →")
        self._txt_file_path.setDisabled(True)
        self._btn_file_browse.setFixedWidth(30)
        self._btn_file_create.setFixedWidth(30)
        self._btn_doc_style_new.setFixedWidth(30)
        self._btn_doc_style_delete.setFixedWidth(30)
        self._btn_doc_style_edit.setFixedWidth(30)
        self._btn_doc_style_browse.setFixedWidth(30)
        self._txt_doc_style.setDisabled(True)
        self._txt_doc_style.setPlaceholderText("[Автоопределение] Можно выбрать параметры документа по умолчанию →")
        self._chk_expert_mode.setFixedWidth(100)
        self._lbl_doc_title.setFixedWidth(100)

        self._txt_doc_style.setText("")

    def _setup_tooltips(self):
        self._txt_file_path.setToolTip("Путь до файла с правилами форматирования")
        self._btn_file_browse.setToolTip("Открыть файл с правилами форматирования")
        self._btn_file_create.setToolTip("Создать новый файл с правила форматирования")
        self._btn_items_new.setToolTip("Создать правило")
        self._btn_items_delete.setToolTip("Удалить правило")
        self._btn_items_up.setToolTip("Переместить правило на одну позицию вверх")
        self._btn_items_down.setToolTip("Переместить правило на одну позицию вниз")
        self._btn_items_edit.setToolTip("Редактировать правило")
        self._txt_doc_style.setToolTip("Базовый стиль - набор значений по умолчанию")
        self._btn_doc_style_browse.setToolTip("Открыть файл с базовым стилем")
        self._btn_doc_style_new.setToolTip("Создать новый базовый стиль")
        self._btn_doc_style_delete.setToolTip("Удалить базовый стиль")
        self._btn_doc_style_edit.setToolTip("Редактировать базовый стиль")
        self._txt_doc_path.setToolTip("Путь до docx-файла")
        self._btn_doc_browse.setToolTip("Открыть файл, к которому необходимо применить правила форматирования")

    def _reset(self):
        """ Сброс настроек """
        if self._formatting_manager and self._formatting_manager.is_modified():
            if QMessageBox.question(self, "Подтверждение сохранений изменений", "Сохранить изменения?",
                                    QMessageBox.Cancel | QMessageBox.Ok, QMessageBox.Ok) == QMessageBox.Ok:
                self._formatting_manager.accept()
        self._formatting_manager = None

        model = self._lst_items.model()
        if model:
            model.removeRows(0, model.rowCount())

        self._txt_file_path.setText("")
        self._btn_items_new.setDisabled(False)
        self._btn_items_delete.setDisabled(True)
        self._btn_items_up.setDisabled(True)
        self._btn_items_down.setDisabled(True)
        self._btn_items_edit.setDisabled(True)
        self._btn_changes_accept.setDisabled(True)
        self._btn_changes_decline.setDisabled(True)

    def _load(self, filename: str):
        """ Загрузка файла с правилами форматирования """
        # Подготовка
        self._reset()
        try:
            self._formatting_manager = FormattingManager(filename)
            data                     = self._formatting_manager.data

            # Загрузка данных в элементы управления
            self._txt_file_path.setText(self._formatting_manager.path)

            strings = [item.name for item in data.items]
            model   = QStringListModel()
            model.setStringList(strings)
            self._lst_items.setModel(model)
            self._lst_items.selectionModel().selectionChanged.connect(self._on_listview_selection_changed)
        except FileExistsError:
            QMessageBox.warning(self, "Внимание!", f"Файл не существует!\n{filename}", QMessageBox.Ok)
            filename = None
        except TypeError:
            QMessageBox.warning(self, "Внимание!", f"Файл поврежден!\n{filename}", QMessageBox.Ok)
            filename = None

        # Сохраняем информацию о загруженном файле
        settings = Settings()
        settings.formatting.last_fmt_filename = filename

    def _create_fmt_manager(self) -> bool:
        # Предупредим пользователя, что нельзя создать новое правило без файла с настройками
        if QMessageBox.Yes != QMessageBox.warning(
                self,
                "Предупреждение",
                "Перед добавлением нового правила для форматирования необходимо задать файл, в котором правила будут "
                "храниться.\nЖелаете создать новый файл?",
                QMessageBox.No | QMessageBox.Yes, QMessageBox.Yes):
            return False
        return self._on_file_create()

    def _on_listview_modified(self, disabled=False):
        self._btn_changes_accept.setDisabled(disabled)
        self._btn_changes_decline.setDisabled(disabled)

    def _on_listview_selection_changed(self):
        model = self._lst_items.model()                                                                                 # type: QStringListModel
        index = self._lst_items.currentIndex().row()
        count = model.rowCount() - 1
        self._btn_items_edit.setDisabled(False)
        self._btn_items_delete.setDisabled(index < 0)
        self._btn_items_up.setDisabled(index <= 0)
        self._btn_items_down.setDisabled(index >= count)

    def _on_listview_swap_items(self, index1, index2):
        # Обновим положение элементов списка
        model: QStringListModel = self._lst_items.model()
        items = model.stringList()
        items[index1], items[index2] = items[index2], items[index1]
        model.setStringList(items)

        # Установим новое выделение
        index = model.index(index2)
        self._lst_items.setCurrentIndex(index)

        # Обновим положение правил в памяти
        self._formatting_manager.data.items.swap(index1, index2)
        self._on_listview_modified()

    def _on_file_create(self):
        """ Создание файла с правилами форматирования """
        result = QFileDialog.getSaveFileName(self, "Создание", "userdata", "Файлы с правилами форматирования (*.dmf);")
        filename = result[0]
        if filename:
            file = Path(filename)
            file.write_text("{}")
            self._load(filename)
            return True
        return False

    def _on_file_browse(self):
        """ Открытие файла с правилами форматирования """
        result   = QFileDialog.getOpenFileName(self, "Открытие", "userdata", "Файлы с правилами форматирования (*.dmf)")
        filename = result[0]
        if filename:
            self._load(filename)
            self._btn_items_new.setFocus()
        else:
            self._reset()
            settings = Settings()
            settings.formatting.last_fmt_filename = None

    def _on_doc_browse(self):
        """ Открытие файла с правилами форматирования """
        settings = Settings()
        last_dir = settings.formatting.last_document or "."
        result   = QFileDialog.getOpenFileName(self, "Открытие", last_dir, "Документы Word (*.docx)")
        filename = result[0]
        if filename:
            self._txt_doc_path.setText(filename)
            self._btn_doc_run.setDisabled(False)
            self._btn_doc_run.setFocus()
            settings.formatting.last_document = filename
        else:
            self._txt_doc_path.setText("")
            settings.formatting.last_document = None

    def _edit_item(self, item):
        modified = item.copy()
        dialog   = FormattingItemDialog(self, modified)
        if dialog.exec_() != QDialog.Accepted:
            return False
        item.update(modified)
        self._on_listview_modified()
        return True

    def _on_button_edit(self):
        index = self._lst_items.currentIndex()
        item  = self._formatting_manager.data.items[index.row()]
        if self._edit_item(item):
            # Обновляем список правил
            model: QStringListModel = self._lst_items.model()
            model.setData(index, item.name)

    def _on_new_item(self):
        if not self._formatting_manager:
            if not self._create_fmt_manager():
                return

        item = self._formatting_manager.data.items.create()
        if self._edit_item(item):
            # Обновляем список правил
            model: QStringListModel = self._lst_items.model()
            items = model.stringList()
            items.append(f"{item.name}")
            model.setStringList(items)

            index = model.index(model.rowCount()-1)
            self._lst_items.setCurrentIndex(index)
            self._on_listview_modified()
        else:
            self._formatting_manager.data.items.remove(item)

    def _on_del_item(self):
        index = self._lst_items.currentIndex()
        row   = index.row()
        # Обновляем список правил
        model: QStringListModel = self._lst_items.model()
        items = model.stringList()
        items.pop(row)
        model.setStringList(items)

        # Установим новый выделенный элемент
        count = model.rowCount()
        if count != 0:
            if row >= count:
                index = model.index(count - 1)
            self._lst_items.setCurrentIndex(index)
        else: # список пуст
            self._on_listview_selection_changed()
            self._btn_items_edit.setDisabled(True)
        self._on_listview_modified()

        # Удаляем правило из памяти
        self._formatting_manager.data.items.delete(row)

    def _on_button_up(self):
        # Обновим положение элементов списка
        row = self._lst_items.currentIndex().row()
        self._on_listview_swap_items(row, row-1)

    def _on_button_down(self):
        # Обновим положение элементов списка
        row = self._lst_items.currentIndex().row()
        self._on_listview_swap_items(row, row+1)

    def _on_accept(self):
        self._formatting_manager.accept()
        self._on_listview_modified(disabled=True)

    def _on_decline(self):
        result = QMessageBox.question(self, "Предупреждение", "Вы точно хотите отменить все изменения?",
                                      QMessageBox.No | QMessageBox.Yes, QMessageBox.No)
        if result == QMessageBox.Yes:
            self._formatting_manager.decline()
            self._load(self._formatting_manager.path)
            self._on_listview_modified(disabled=True)

    def _update_style_controls(self, filename, update_settings=True):
        if update_settings:
            settings = Settings()
            settings.formatting.last_style_filename = filename

        self._txt_doc_style.setText(filename)
        if self._chk_expert_mode.isChecked():
            self._btn_doc_style_delete.setDisabled(not filename)
            self._btn_doc_style_edit.setDisabled(not filename)

    def _on_style_browse(self):
        """ Открытие файла со стилем документа (настройки документа по умолчанию) """
        result = QFileDialog.getOpenFileName(self, "Открытие", "userdata", "Файлы с базовым стилем (*.dms)")
        filename = result[0]
        if filename:
            self._update_style_controls(filename)
        else:
            self._update_style_controls("")

    def _on_style_delete(self):
        settings = Settings()
        path     = Path(self._txt_doc_style.text())
        if path.exists() and path.is_file():
            path.unlink()
        else:
            QMessageBox.warning(self, "Внимание!", f"Файл недоступен для удаления!\n{filename}", QMessageBox.Ok)
        self._txt_doc_style.setText("")
        settings.formatting.last_style_filename = ""
        self._btn_doc_style_edit.setDisabled(True)
        self._btn_doc_style_delete.setDisabled(True)

    def _on_style_edit(self):
        dialog = FormattingBaseStyleDialog(self, self._txt_doc_style.text())
        dialog.exec_()

    def _on_style_new(self):
        result = QFileDialog.getSaveFileName(self, "Создание", "userdata", "Файлы с базовым стилем (*.dms)")
        filename = result[0]
        if filename:
            dialog = FormattingBaseStyleDialog(self, filename)
            if dialog.exec_() == QDialog.Accepted:
                self._update_style_controls(filename)

    def _on_expert_mode_changed(self, checked, update_settings=True):
        self._btn_doc_style_browse.setDisabled(not checked)
        self._btn_doc_style_new.setDisabled(not checked)

        empty = self._txt_doc_style.text() != ""
        self._btn_doc_style_delete.setDisabled(not empty)
        self._btn_doc_style_edit.setDisabled(not empty)

        if update_settings:
            settings = Settings()
            settings.formatting.expert_mode = checked

    def _on_run(self):
        if self._btn_changes_accept.isEnabled():
            self._on_accept()
            QApplication.processEvents()

        instr_file = Path(self._txt_file_path.text())
        style_file = Path(self._txt_doc_style.text())
        w_document = Path(self._txt_doc_path.text())

        if not instr_file.exists() or not instr_file.is_file():
            QMessageBox.warning(self, "Внимание!", f"Выберите файл с правилами форматирования", QMessageBox.Ok)
            return

        if not w_document.exists() or not w_document.is_file():
            QMessageBox.warning(self, "Внимание!", f"Файл для редактирования не выбран/существует", QMessageBox.Ok)
            return

        if self._chk_expert_mode.isChecked():
            if not style_file.exists() or not style_file.is_file():
                style_file = Formatter.create_document_styles(w_document)
        else:
            style_file = None

        self._btn_doc_run.setDisabled(True)

        formatter = Formatter()
        formatter.state_callback(self._on_formatter_state_changed)
        formatter.run(w_document, style_file, instr_file)

        # Возвращаем исходное состояние и сообщаем о завершении
        QTimer.singleShot(2500, lambda: self._on_formatter_complete(str(w_document)))

    def _on_formatter_state_changed(self, text):
        self._txt_doc_path.setText(text)
        QApplication.processEvents()
        print(text)

    def _on_formatter_complete(self, filename):
        self._txt_doc_path.setText(filename)
        self._btn_doc_run.setDisabled(False)




