# paragraph.py
from word.abstract.paragraph    import AbstractParagraph, AbstractFont, AbstractFormat
from word.lib_docx.element      import Element
from word.lib_docx.format       import Format
from word.lib_docx.font         import Font
from typing                     import Tuple
from docx.oxml                  import OxmlElement
from docx.text.paragraph        import Paragraph as _Paragraph
from copy                       import deepcopy


class Paragraph(AbstractParagraph, Element):
    def __init__(self, obj, styles, parent):
        super().__init__(obj, styles)
        self._parent_object = parent

    @property
    def parent(self):
        return self._parent_object

    @property
    def text(self) -> str:
        return self._object.text.replace('\n', '')

    @property
    def fonts(self) -> Tuple[AbstractFont]:
        fonts = []
        last  = None
        for run in self._object.runs:
            font = Font(run, self._styles)
            if last is not None and last.compare(font):
                last.append(run)
                continue
            fonts.append(font)
            last = font

        if not fonts:
            # fix python-docx: для пустых абзацев не создает run, хотя минимальная информация о шрифтах есть
            run = self._object.add_run()
            obj = self._find(self._element.pPr, ["w:rPr"])
            if obj is not None:
                # run.element.rPr при создании None. Поэтому вызывать run.element.remove(run.rPr) не нужно
                run.element.append(deepcopy(obj))
            fonts.append(Font(run, self._styles))
        return tuple(fonts)

    @property
    def format(self) -> AbstractFormat:
        styles = self._styles.table_format if self.parent else self._styles.paragraph_format
        return Format(self._object, styles)

    # ======== ========= ========= ========= ========= ========= ========= =========

    def _copy_paragraph_format_and_font(self, p, text, font_index):
        paragraph = _Paragraph(p, self._element.getparent())
        if self._element.pPr is not None:
            p.append(deepcopy(self._element.pPr))
        run = paragraph.add_run()
        if self._element.r_lst and self._element.r_lst[font_index].rPr is not None:
            r = self._element.r_lst[font_index]
            run.element.append(deepcopy(r.rPr))
        run.text = text

    def insert_paragraph_before(self, text: str):
        p = OxmlElement("w:p")
        self._element.addprevious(p)
        self._copy_paragraph_format_and_font(p, text, 0)

    def insert_paragraph_after(self, text: str):
        p = OxmlElement("w:p")
        self._element.addnext(p)
        self._copy_paragraph_format_and_font(p, text, -1)

    def remove(self):
        paragraph = self._element
        parent    = paragraph.getparent()
        if len(parent.p_lst) > 1:
            parent.remove(paragraph)
        else:
            self.text = ""
        self._object = None

    def prev(self) -> AbstractParagraph | None:
        p      = None
        parent = self._element.getparent()
        if parent is not None:
            for paragraph in parent.p_lst:
                if paragraph is self._element:
                    break
                p = paragraph
        return None if p is None else Paragraph(_Paragraph(p, parent), self._styles, self._parent_object)

    def next(self) -> AbstractParagraph | None:
        p      = None
        flag   = False
        parent = self._element.getparent()
        for paragraph in parent.p_lst:
            if flag:
                p = paragraph
                break
            if paragraph is self._element:
                flag = True
        return None if p is None else Paragraph(_Paragraph(p, parent), self._styles, self._parent_object)

    def has_image(self) -> bool:
        return len(self._element.xpath(".//w:drawing")) > 0

    # ======== ========= ========= ========= ========= ========= ========= =========

    @text.setter
    def text(self, value: str):
        self._object.text = value