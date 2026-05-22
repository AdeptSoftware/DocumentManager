# dialog_formatting.py - содержит диалог, управляющий созданием правила форматирования
from PyQt5.QtWidgets                            import QLabel, QLineEdit, QGridLayout, QPushButton, QMessageBox
from classes.qt.check_tab_widget                import QCheckTabWidget
from classes.qt.composite_objects               import QAbstractCompositeDialog
from formatting.structures import FormattingItem, FormattingItemType, FormattingWarning
from formatting.tabs.tab_formatting_paragraph   import FormattingParagraphTab, FormattingParagraph
from formatting.tabs.tab_formatting_table       import FormattingTableTab, FormattingTable
from formatting.tabs.tab_formatting_image       import FormattingImageTab, FormattingImage
from formatting.utils                           import *


class FormattingItemDialog(QAbstractCompositeDialog):
    def __init__(self, parent, data: FormattingItem):
        self._data              = data
        self._data.paragraph    = init_struct(FormattingParagraph,      self._data.paragraph)
        self._data.table        = init_struct(FormattingTable,          self._data.table)
        self._data.image        = init_struct(FormattingImage,          self._data.image)
        super().__init__(parent, "Редактирование правила", (600, 300))

    def _init_userinterface(self):
        # Название правила
        self._lbl_item_name     = QLabel("Имя ⃰:")
        self._txt_item_name     = QLineEdit()
        # Область форматирования
        self._lbl_options       = QLabel("Область форматирования:")
        self._tab_opts          = QCheckTabWidget()
        self._tab_opt_parag     = FormattingParagraphTab(self._tab_opts,self._data.paragraph)
        self._tab_opt_table     = FormattingTableTab(self._tab_opts,    self._data.table)
        self._tab_opt_image     = FormattingImageTab(self._tab_opts,    self._data.image)
        # Сохранение/отмена редактирования
        self._btn_accept        = QPushButton("ОК")
        self._btn_reject        = QPushButton("Отмена")

    def _setup_layouts(self):
        # Настройка положения элементов управления
        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_item_name, 0, 0)
        layout1.addWidget(self._txt_item_name, 0, 1)

        layout2 = QGridLayout()
        layout2.addWidget(self._lbl_options,    0, 0)
        layout2.addWidget(self._tab_opts,       1, 0)

        layout3 = QGridLayout()
        layout3.addWidget(self._btn_accept,     0, 0)
        layout3.addWidget(self._btn_reject,     0, 1)

        layout  = QGridLayout()
        layout.addLayout(layout1,               0, 0)
        layout.addLayout(layout2,               1, 0)
        layout.addLayout(layout3,               2, 0)
        self.setLayout(layout)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)

    def _init_callbacks(self):
        self._btn_accept.clicked.connect(self.accept)
        self._btn_reject.clicked.connect(self.reject)
        self._tab_opts.a_checkboxClicked.connect(self._on_tab_header_clicked)

    def _setup_controls(self):
        self._tab_opts.a_addTab(self._tab_opt_parag, "Абзац", checked=(self._data.type == FormattingItemType.PARAGRAPH))
        self._tab_opts.a_addTab(self._tab_opt_table, "Таблица", checked=(self._data.type == FormattingItemType.TABLE))
        self._tab_opts.a_addTab(self._tab_opt_image, "Рисунок", checked=(self._data.type == FormattingItemType.IMAGE))
        self._tab_opts.setCurrentIndex(int(self._data.type or 0))

        self._txt_item_name.setPlaceholderText("Задайте имя правила форматирования")
        self._txt_item_name.setText(self._data.name)

    def _get_item_type(self):
        for idx in range(self._tab_opts.count()):
            if self._tab_opts.a_getCheck(idx):
                return FormattingItemType(idx)
        return FormattingItemType.NONE

    def accept(self):
        warning         = FormattingWarning.NONE
        self._data.name = self._txt_item_name.text().strip()
        self._data.type = self._get_item_type()
        if not self._data.name:
            warning = FormattingWarning.NO_NAME
        elif self._data.type == FormattingItemType.NONE:
            warning = FormattingWarning.NO_TYPE
        else:
            match self._data.type:
                case FormattingItemType.PARAGRAPH:
                    warning = self._tab_opt_parag.a_checkData()
                case FormattingItemType.TABLE:
                    warning = self._tab_opt_table.a_checkData()
                case FormattingItemType.IMAGE:
                    warning = self._tab_opt_image.a_checkData()
                case _:
                    raise RuntimeError(f"Unknown warning type! {warning}")

        if warning != FormattingWarning.NONE:
            match warning:
                case FormattingWarning.NO_NAME:
                    text = "Не выбрано имя правила форматирования!"
                case FormattingWarning.NO_TYPE:
                    text = "Не выбрана область форматирования!\nУстановите галочку в нужной вкладке и повторите попытку"
                case FormattingWarning.NO_FIELDS:
                    text = "Не заполнены обязательные поля!\nЗаполните поля с \"*\" и повторите попытку"
                case FormattingWarning.NO_FORMAT:
                    text = "Пустой формат!\nИзменить хотя бы одно значение по умолчанию"
                case _:
                    text = "Unknown trouble"
            QMessageBox.warning(self, "Предупреждение", text, QMessageBox.Ok)
        else:
            super().accept()

    def _on_tab_header_clicked(self, index, checked=None):
        """ Реализация переключения checkbox'ов (активен может быть только один) """
        for idx in range(self._tab_opts.count()):
            if idx != index:
                self._tab_opts.a_setCheck(idx, False)
