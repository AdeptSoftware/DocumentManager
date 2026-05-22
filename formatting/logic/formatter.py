# formatter.py
from word.lib_win32com.reader               import WordBaseStyleReader
from word.lib_win32com.document             import Document as Win32Document
from word.lib_docx.document                 import Document as FastDocument
from word.abstract.document                 import AbstractDocument, AbstractParagraph
from formatting.structures                  import *
from formatting.logic.regular_expression    import RegExp
from formatting.logic.comparator            import ParagraphComparator
from formatting.logic.manipulation          import ParagraphManipulation
from formatting.logic.replacer              import Replacer, update_attributes, update_attribute
from pathlib                                import Path
from collections                            import OrderedDict
import json


class Formatter:
    def __init__(self):
        self._instructions  = None                                                                                      # type: FormattingFile
        self._document      = None                                                                                      # type: AbstractDocument
        self._comparator    = None                                                                                      # type: ParagraphComparator
        self._regex         = None                                                                                      # type: RegExp
        self._notify        = print

    def state_callback(self, callback):
        self._notify        = callback

    @staticmethod
    def create_document_styles(document: Path, output="userdata/last_doc_style.dms") -> Path:
        output = Path(output)
        reader = WordBaseStyleReader()
        reader.open(str(document))
        output.write_text(json.dumps(reader.json()))
        return output

    def run(self, document: Path, word_style_file: Path, instruction_file: Path):
        self._notify(f"\nЗапуск форматирования документа: {document}")
        self._notify("Чтение инструкций форматирования...")
        self._instructions = FormattingFile(json.loads(instruction_file.read_text()))

        if word_style_file is not None:
            self._notify(f"Загрузка значений по умолчанию...")
            styles = WordStyleFile(json.loads(word_style_file.read_text()))

            suffix = ".python_docx"
            self._notify(f"Подготовка содержимого документа...")
            self._document = FastDocument(str(document), styles)
        else:
            suffix = ".win32com"
            self._notify(f"Подготовка содержимого документа...")
            self._document = Win32Document(str(document))

        self._run_formatting()

        self._notify(f"Сохранение...")
        document = str(document).removesuffix(document.suffix) + suffix + document.suffix
        self._document.save(document)

        self._notify(f"Преобразование успешно завершено!")

    def _run_formatting(self):
        count = len(self._instructions.items)
        for index, instr in enumerate(self._instructions.items):
            self._notify(f"Выполнение #{index}/{count}: \"{instr.name}\"...")
            match instr.type:
                case FormattingItemType.PARAGRAPH:
                    self._paragraph(instr.paragraph)
                case FormattingItemType.TABLE:
                    self._table(instr.table)
                case FormattingItemType.IMAGE:
                    self._image(instr.image)
                case _:
                    pass

    def _paragraph(self, data: FormattingParagraph):
        self._regex = None if not data.src.regex else RegExp(data.src.regex, data.src.regex_ignore_case)
        self._comparator = ParagraphComparator(data.src, self._regex)
        if data.src.check_paragraphs:
            for paragraph in self._document.paragraphs:
                if self._comparator.check(paragraph):
                    self._update_paragraph(paragraph, data)

        if data.src.check_tables:
            for table in self._document.tables:
                for cell in table.cells:
                    for paragraph in cell.paragraphs:
                        if self._comparator.check(paragraph):
                            update_attribute(paragraph.parent, "v_alignment",    data.dst.v_alignment)
                            update_attribute(paragraph.parent, "text_direction", data.dst.text_direction)
                            self._update_paragraph(paragraph, data)

    def _update_paragraph(self, paragraph: AbstractParagraph, data: FormattingParagraph):
        replacer = Replacer(paragraph, self._regex)
        if data.dst.text_case != TextCase.AUTO:
            replacer.replace_case(data.dst.text_case)

        update_attributes(paragraph.format, data.dst.paragraph.json())
        replacer.replace_font_attributes(data.dst.font)

        if data.dst.manipulation is not None:
            manipulation = ParagraphManipulation(paragraph, replacer)
            manipulation.update(data.dst.manipulation)

    def _image(self, data: FormattingImage):
        for image in self._document.images:
            if data.remove_all:
                image.remove()
                continue

            if data.paragraph_format is not None:                                                                       # Важен порядок для autofit
                struct = OrderedDict(data.paragraph_format.json())
                struct.move_to_end("line_spacing")                                                                      # Сначала вызов line_spacing_rule
                update_attributes(image.paragraph.format, struct)

            if data.height is not None:
                image.height = data.height
            if not data.autofit:
                if data.width is not None:
                    image.width = data.width
            else:
                image.autofit()

    def _table(self, data: FormattingTable):
        for table in self._document.tables:
            if data.remove_all:
                table.remove()
                continue

            if data.table_parameters is not None:
                params = data.table_parameters.json()
                if "margins" in params and params["margins"] is not None:
                    params["margins"] = Margins(params["margins"])
                update_attributes(table, params)

            if data.table_properties is not None:
                update_attributes(table, data.table_properties.json())

        for table in self._document.tables:
            for cell in table.cells:
                if data.range_properties is None   or \
                  ((not data.range_properties.rows or self._has_index(data.range_properties.rows, cell.row_index)) and
                   (not data.range_properties.cols or self._has_index(data.range_properties.cols, cell.col_index))):
                    if data.range_properties is not None:
                        pass

                    if data.range_borders is not None:
                        update_attributes(cell.borders.left,   data.range_borders.left.json())
                        update_attributes(cell.borders.top,    data.range_borders.top.json())
                        update_attributes(cell.borders.right,  data.range_borders.right.json())
                        update_attributes(cell.borders.bottom, data.range_borders.bottom.json())

                    if data.range_shading is not None:
                        update_attributes(cell.shading, data.range_shading.json())

    @staticmethod
    def _has_index(spans: JsonTypedListProxy[Span], index: int):
        for span in spans:
            if span.start >= index and index <= span.end:
                return True
        return False

