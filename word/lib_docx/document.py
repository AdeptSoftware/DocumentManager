# document.py
from word.structures            import WordStyleFile
from word.abstract.document     import AbstractDocument, AbstractParagraph, AbstractTable, AbstractImage
from word.lib_docx.table        import Table, Cell, unique_cells
from word.lib_docx.paragraph    import Paragraph
from word.lib_docx.element      import Element
from word.lib_docx.image        import Image
from typing                     import Tuple
from docx.oxml.text.paragraph   import CT_P
from docx.oxml.table            import CT_Tbl
from docx.table                 import Table as _Table
from docx.text.paragraph        import Paragraph as _Paragraph
import docx


class Document(AbstractDocument, Element):
    def __init__(self, filename: str, styles: WordStyleFile):
        super().__init__(docx.Document(filename), styles)

    @property
    def paragraphs(self) -> Tuple[AbstractParagraph]:
        return tuple(Paragraph(obj, self._styles, None) for obj in self._object.paragraphs)

    @property
    def tables(self) -> Tuple[AbstractTable]:
        return tuple(Table(obj, self._styles) for obj in self._object.tables)

    @property
    def images(self) -> Tuple[AbstractImage]:
        images  = []

        def read_paragraph(paragraph, parent):
            p = Paragraph(paragraph, self._styles, parent)
            def create_image(e, new_format: bool):
                images.append(Image(self._object, e, p, new_format))

            for run in paragraph.runs:
                element = Element._find(run.element, ["w:drawing"])
                if element is not None:
                    create_image(element, True)
                    continue
                element = Element._find(run.element, ["w:pict"])
                if element is not None:
                    create_image(element, False)
                    continue

        for child in self._element.body.iterchildren():
            if isinstance(child, CT_P):
                read_paragraph(_Paragraph(child, self._element.body), None)
            elif isinstance(child, CT_Tbl):
                for cell, r, c in unique_cells(_Table(child, self._element.body)):
                    for obj in cell.paragraphs:
                        read_paragraph(obj, Cell(cell, self._styles, r, c))

        return tuple(images)

    # ======== ========= ========= ========= ========= ========= ========= =========

    def save(self, filename):
        self._object.save(filename)