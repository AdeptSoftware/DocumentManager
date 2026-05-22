# tab_formatting_paragraph.py
from PyQt5.QtWidgets                        import QGridLayout, QVBoxLayout, QGroupBox
from PyQt5.QtWidgets                        import QLabel, QLineEdit, QComboBox, QCheckBox, QSpinBox
from PyQt5.Qt                               import Qt, QPixmap, QIcon, QTransform, QSize
from formatting.structures                  import FormattingParagraph, FormattingWarning
from formatting.structures                  import VerticalAlignment, TextCase
from formatting.structures                  import TextManipulation, LineAction, LineActionPlace
from formatting.structures                  import SourceFormat, TargetFormat, TextDirection
from formatting.dialogs.dialog_text_format  import ParagraphFormatDialog, ParagraphFormat
from formatting.dialogs.popup_text_font     import PopupTextFontDialog, TextFont
from classes.qt.composite_objects           import QAbstractCompositeWidget
from classes.qt.preset_combo_box            import QPresetComboBox
from classes.qt.push_button_ex              import QPushButtonEx
from classes.qt.icon_push_button_ex         import QIconPushButtonEx
from formatting.utils                       import *


class FormattingParagraphTab(QAbstractCompositeWidget):
    def __init__(self, parent, data: FormattingParagraph):
        assert data is not None
        self._data                      = data
        self._data.src                  = init_struct(SourceFormat,     self._data.src)
        self._data.dst                  = init_struct(TargetFormat,     self._data.dst)
        self._data.src.font             = init_struct(TextFont,         self._data.src.font)
        self._data.dst.font             = init_struct(TextFont,         self._data.dst.font)
        self._data.src.paragraph        = init_struct(ParagraphFormat,  self._data.src.paragraph)
        self._data.dst.paragraph        = init_struct(ParagraphFormat,  self._data.dst.paragraph)
        self._data.dst.manipulation     = init_struct(TextManipulation, self._data.dst.manipulation)
        super().__init__(parent)

    def _init_userinterface(self):
        # Исходный формат и содержимое абзацев
        self._box_source                = QGroupBox("Поиск по параметрам и содержимому абзацев: ")
        self._lbl_src_find              = QLabel("Искать в ⃰:")
        self._lbl_v_alignment           = QLabel("Верт. выравнивание:")
        self._chk_src_para              = QCheckBox("Тексте")
        self._chk_src_table             = QCheckBox("Таблицах")
        self._lbl_src_text              = QLabel("Текст:")
        self._txt_src_regex             = QLineEdit()
        self._btn_src_font              = QPushButtonEx("Шрифт")
        self._btn_src_para              = QPushButtonEx("Абзац")
        self._cbx_src_align             = QPresetComboBox()
        self._lbl_src_regex             = QLabel("RegEx:")
        self._chk_src_ignore_case       = QCheckBox("Без учёта регистра")
        self._btn_src_orientation       = QIconPushButtonEx()
        # Конечный формат и содержимое абзацев
        self._box_destination           = QGroupBox("Преобразовать в ⃰: ")
        ## Основные параметры
        self._lbl_dst_case              = QLabel("Стиль:")
        self._cbx_dst_case              = QPresetComboBox()
        self._btn_dst_font              = QPushButtonEx("Шрифт")
        self._btn_dst_para              = QPushButtonEx("Абзац")
        self._cbx_dst_align             = QPresetComboBox()
        self._btn_dst_orientation       = QIconPushButtonEx()
        ## Дополнительные параметры
        self._lbl_dst_line              = QLabel("Текст:")
        self._txt_dst_line_text         = QLineEdit()
        self._cbx_dst_line_action       = QPresetComboBox()
        self._cbx_dst_line_place        = QComboBox()
        self._spn_dst_line_count        = QSpinBox()

    def _setup_layouts(self):
        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_src_find,               0, 0)
        layout1.addWidget(self._chk_src_para,               0, 1)
        layout1.addWidget(self._chk_src_table,              0, 2)
        layout1.addWidget(self._lbl_v_alignment,            0, 3)
        layout1.setAlignment(Qt.AlignLeft)

        layout2 = QGridLayout()
        layout2.addWidget(self._lbl_src_text,               0, 0)
        layout2.addWidget(self._txt_src_regex,              0, 1)
        layout2.addWidget(self._btn_src_font,               0, 2)
        layout2.addWidget(self._btn_src_para,               0, 3)
        layout2.addWidget(self._btn_src_orientation,        0, 4)
        layout2.addWidget(self._cbx_src_align,              0, 5)

        layout3 = QGridLayout()
        layout3.addWidget(self._lbl_src_regex,              0, 0)
        layout3.addWidget(self._chk_src_ignore_case,        0, 1)
        layout3.setAlignment(Qt.AlignLeft)

        layout4 = QVBoxLayout()
        layout4.addLayout(layout1)
        layout4.addLayout(layout2)
        layout4.addLayout(layout3)
        self._box_source.setLayout(layout4)
        layout4.setContentsMargins(5, 2, 2, 2)
        layout4.setSpacing(1)

        layout5 = QGridLayout()
        layout5.addWidget(self._lbl_dst_case,               0, 0)
        layout5.addWidget(self._cbx_dst_case,               0, 1)
        layout5.addWidget(self._btn_dst_font,               0, 2)
        layout5.addWidget(self._btn_dst_para,               0, 3)
        layout5.addWidget(self._btn_dst_orientation,        0, 4)
        layout5.addWidget(self._cbx_dst_align,              0, 5)

        layout6 = QGridLayout()
        layout6.addWidget(self._lbl_dst_line,               0, 0)
        layout6.addWidget(self._txt_dst_line_text,          0, 1)
        layout6.addWidget(self._cbx_dst_line_action,        0, 2)
        layout6.addWidget(self._cbx_dst_line_place,         0, 3)
        layout6.addWidget(self._spn_dst_line_count,         0, 4)
        layout6.setSpacing(1)

        layout7 = QVBoxLayout()
        layout7.addLayout(layout5)
        layout7.addLayout(layout6)
        self._box_destination.setLayout(layout7)
        layout7.setContentsMargins(5, 2, 2, 2)
        layout7.setSpacing(1)

        layout = QVBoxLayout()
        layout.addLayout(layout1)
        layout.addWidget(self._box_source)
        layout.addWidget(self._box_destination)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(1)
        layout.addStretch()
        self.setLayout(layout)

    def _init_callbacks(self):
        self._cbx_dst_line_action.currentIndexChanged.connect(self._on_combobox_line_action)
        self._cbx_dst_line_place.currentIndexChanged.connect(self._on_combobox_line_place)
        self._chk_src_table.clicked.connect(self._on_checkbox_search_in_table)
        self._btn_src_para.clicked.connect(self._on_button_src_paragraph)
        self._btn_dst_para.clicked.connect(self._on_button_dst_paragraph)
        self._btn_src_font.clicked.connect(self._on_button_src_font)
        self._btn_dst_font.clicked.connect(self._on_button_dst_font)

    def _setup_controls(self):
        self._txt_dst_line_text.setPlaceholderText("Введите текст для добавления")
        self._txt_src_regex.setPlaceholderText("[Любой] Введите RegEx-фильтр")
        self._spn_dst_line_count.setSuffix(" абз.")

        self._cbx_dst_case.a_presetTextCase("[Без изменения стиля написания]")
        self._cbx_dst_align.a_presetVerticalAlignment("[Любое]")
        self._cbx_src_align.a_presetVerticalAlignment("[Любое]")
        self._cbx_dst_line_action.a_presetTextAction("[Без действия]")
        self._cbx_dst_line_place.addItems(["до", "", "после"])

        atlas     = QPixmap("icons/atlas32.png")
        pixmap    = atlas.copy(288, 64, 32, 32)
        t         = QTransform()
        icons     = [QIcon(pixmap), QIcon(pixmap.transformed(t.rotate(-90))), QIcon(pixmap.transformed(t.rotate(180)))]
        self._btn_src_orientation.a_setIcons(icons)
        self._btn_dst_orientation.a_setIcons(icons)

        self._update_controls()
        self._set_fixed_width()

        self._on_checkbox_search_in_table()
        self._spn_dst_line_count.setMinimum(1)

    def _setup_tooltips(self):
        self._cbx_src_align.setToolTip("Изначальное вертикальное выравнивание текста в таблицах")
        self._cbx_dst_align.setToolTip("Вертикальное выравнивание текста в таблицах после форматирования")
        self._chk_src_ignore_case.setToolTip("В включенном состоянии не различает заглавные и прописные символы")
        self._btn_src_orientation.setToolTip("Направление текста в ячейках")
        self._btn_dst_orientation.setToolTip("Направление текста в ячейках")

        hint = """
        RegEx - это формальный язык, работающий с текстом. Позволяет производить поиск и манипулировать подстроками.
        Справочник по регулярным выражениям: *не забыть вставить*
        Отладка регулярных выражений: regex101.com (не забудьте переключиться на python)
        
        Примеры использования:
        "каждый" - найти все параграфы, в которых встречается слово "каждый", для манипуляций с ними
        "кажд(ый)" - добавление группы позволяет выделить определенную часть строки для манипуляций с ней
        Можно использовать любые сложные паттерны, которые поддерживает RegEx
        """
        self._txt_src_regex.setToolTip(hint)

    def _update_controls(self):
        self._chk_src_table.setChecked(self._data.src.check_tables)
        self._chk_src_para.setChecked(self._data.src.check_paragraphs)
        self._txt_src_regex.setText(self._data.src.regex or "")
        self._cbx_dst_case.setCurrentIndex(self._data.dst.text_case)
        self._cbx_src_align.setCurrentIndex(self._data.src.v_alignment)
        self._cbx_dst_align.setCurrentIndex(self._data.dst.v_alignment)
        self._btn_dst_orientation.a_setState(self._data.dst.text_direction)
        self._btn_src_orientation.a_setState(self._data.src.text_direction)
        self._txt_dst_line_text.setText(self._data.dst.manipulation.text or "")
        self._cbx_dst_line_action.setCurrentIndex(self._data.dst.manipulation.action)
        self._cbx_dst_line_place.setCurrentIndex(self._data.dst.manipulation.place)
        self._spn_dst_line_count.setValue(self._data.dst.manipulation.count)
        self._chk_src_ignore_case.setChecked(self._data.src.regex_ignore_case)

        update_checkable_button(self._btn_src_para, ParagraphFormat, self._data.src.paragraph)
        update_checkable_button(self._btn_dst_para, ParagraphFormat, self._data.dst.paragraph)
        update_checkable_button(self._btn_src_font, TextFont,        self._data.src.font)
        update_checkable_button(self._btn_dst_font, TextFont,        self._data.dst.font)

    def _set_fixed_width(self):
        self._lbl_src_find.setFixedWidth(96)
        self._chk_src_para.setFixedWidth(106)
        self._chk_src_table.setFixedWidth(231)

        self._lbl_src_text.setFixedWidth(45)
        self._btn_src_font.setFixedWidth(60)
        self._btn_src_para.setFixedWidth(60)
        self._btn_src_orientation.setFixedSize(QSize(28, 28))
        self._cbx_src_align.setFixedWidth(140)

        self._lbl_src_regex.setFixedWidth(45)
        self._chk_src_ignore_case.setFixedWidth(157)

        self._lbl_dst_case.setFixedWidth(45)
        self._btn_dst_font.setFixedWidth(60)
        self._btn_dst_para.setFixedWidth(60)
        self._btn_dst_orientation.setFixedSize(QSize(28, 28))
        self._cbx_dst_align.setFixedWidth(140)

        self._lbl_dst_line.setFixedWidth(45)
        self._txt_dst_line_text.setFixedWidth(239)
        self._cbx_dst_line_action.setFixedWidth(120)
        self._cbx_dst_line_place.setFixedWidth(100)

    def _on_checkbox_search_in_table(self):
        disabled = not self._chk_src_table.isChecked()
        self._btn_src_orientation.setDisabled(disabled)
        self._btn_dst_orientation.setDisabled(disabled)
        self._cbx_src_align.setDisabled(disabled)
        self._cbx_dst_align.setDisabled(disabled)

    def _on_button_src_paragraph(self):
        dialog = ParagraphFormatDialog(self, self._data.src.paragraph)
        if dialog.exec_():
            update_checkable_button(self._btn_src_para, ParagraphFormat, self._data.src.paragraph)

    def _on_button_dst_paragraph(self):
        dialog = ParagraphFormatDialog(self, self._data.dst.paragraph)
        if dialog.exec_():
            update_checkable_button(self._btn_dst_para, ParagraphFormat, self._data.dst.paragraph)

    def _on_button_src_font(self):
        dialog = PopupTextFontDialog(self, self._data.src.font)
        point  = self._btn_src_font.mapToGlobal(self._btn_src_font.rect().bottomLeft())
        point.setX(point.x() - (dialog.width() - self._btn_src_font.width()) // 2)
        dialog.exec_(point)
        update_checkable_button(self._btn_src_font, TextFont, self._data.src.font)

    def _on_button_dst_font(self):
        dialog = PopupTextFontDialog(self, self._data.dst.font)
        point  = self._btn_dst_font.mapToGlobal(self._btn_dst_font.rect().bottomLeft())
        point.setX(point.x() - (dialog.width() - self._btn_dst_font.width()) // 2)
        dialog.exec_(point)
        update_checkable_button(self._btn_dst_font, TextFont, self._data.dst.font)

    def _on_combobox_line_action(self):
        action = self._cbx_dst_line_action.currentIndex()
        place  = self._cbx_dst_line_place.currentIndex()
        match action:
            case LineAction.APPEND:
                self._spn_dst_line_count.setDisabled(place == LineActionPlace.CURRENT)
                self._txt_dst_line_text.setDisabled(False)
                self._cbx_dst_line_place.setDisabled(False)
                self._cbx_dst_line_place.setItemText(LineActionPlace.CURRENT, "взамен")
            case LineAction.REMOVE:
                self._spn_dst_line_count.setDisabled(place == LineActionPlace.CURRENT)
                self._txt_dst_line_text.setDisabled(True)
                self._cbx_dst_line_place.setDisabled(False)
                self._cbx_dst_line_place.setItemText(LineActionPlace.CURRENT, "параграф")
            case _:
                self._spn_dst_line_count.setDisabled(True)
                self._txt_dst_line_text.setDisabled(True)
                self._cbx_dst_line_place.setDisabled(True)

    def _on_combobox_line_place(self):
        action = self._cbx_dst_line_action.currentIndex()
        place  = self._cbx_dst_line_place.currentIndex()
        self._spn_dst_line_count.setDisabled(action == LineAction.NONE or place == LineActionPlace.CURRENT)

    def a_checkData(self) -> FormattingWarning:
        self._update()
        if not self._data.src.check_tables and not self._data.src.check_paragraphs:
            return FormattingWarning.NO_FIELDS

        other               = TargetFormat()
        other.font          = TextFont()
        other.paragraph     = ParagraphFormat()
        other.manipulation  = TextManipulation()
        if self._data.dst.compare(other):
            return FormattingWarning.NO_FORMAT
        return FormattingWarning.NONE

    def _update(self):
        self._data.src.check_paragraphs     = self._chk_src_para.isChecked()
        self._data.src.check_tables         = self._chk_src_table.isChecked()
        self._data.src.regex                = self._txt_src_regex.text() or None
        self._data.src.regex_ignore_case    = self._chk_src_ignore_case.isChecked()
        self._data.src.text_direction       = TextDirection(self._btn_src_orientation.a_getState())
        self._data.src.v_alignment          = VerticalAlignment(self._cbx_src_align.currentIndex())

        self._data.dst.text_direction       = TextDirection(self._btn_dst_orientation.a_getState())
        self._data.dst.v_alignment          = VerticalAlignment(self._cbx_dst_align.currentIndex())
        self._data.dst.text_case            = TextCase(self._cbx_dst_case.currentIndex())

        self._data.dst.manipulation.text    = self._txt_dst_line_text.text() or None
        self._data.dst.manipulation.action  = LineAction(self._cbx_dst_line_action.currentIndex())
        self._data.dst.manipulation.place   = LineActionPlace(self._cbx_dst_line_place.currentIndex())
        self._data.dst.manipulation.count   = self._spn_dst_line_count.value()

        match self._data.dst.manipulation.action:
            case LineAction.NONE:
                self._data.dst.manipulation       = TextManipulation()
            case LineAction.REMOVE:
                self._data.dst.manipulation.text  = None
            case _:
                pass

        if self._data.dst.manipulation.place == LineActionPlace.CURRENT:
            self._data.dst.manipulation.count = 0
