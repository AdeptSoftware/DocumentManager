# document.py
from word.abstract.document         import AbstractDocument, AbstractParagraph, AbstractTable, AbstractImage
from word.lib_win32com.paragraph    import Paragraph
from word.lib_win32com.table        import Table, Cell
from word.lib_win32com.image        import Image
from typing                         import Tuple
from win32com                       import client


class Document(AbstractDocument):
    def __init__(self, filename: str):
        self._client   = client.Dispatch("Word.Application")
        self._document = self._client.Documents.Open(filename)

    def __del__(self):
        if not self._client.Visible:
            self._document.Close()
            self._client.Quit()

    @property
    def paragraphs(self) -> Tuple[AbstractParagraph]:
        objects = []
        for obj in self._document.Paragraphs:
            if not obj.Range.Information(12): # исключаем параграфы из таблицы
                objects.append(Paragraph(obj, None))
        return tuple(objects)

    @property
    def tables(self) -> Tuple[AbstractTable]:
        return tuple(Table(obj) for obj in self._document.Tables)

    @property
    def images(self) -> Tuple[AbstractImage]:
        images  = []
        for obj in self._document.Paragraphs:
            in_table = obj.Range.Information(12)
            if in_table:
                rng = obj.Range
                if rng.Cells.Count == 0:
                    continue # параграф после строки таблицы в нем не может быть изображений
                paragraph = Paragraph(obj, Cell(rng.Cells(1)))
            else:
                paragraph = Paragraph(obj, None)

            for shape in obj.Range.InlineShapes:
                images.append(Image(shape, paragraph))

        return tuple(images)

    # ======== ========= ========= ========= ========= ========= ========= =========

    def save(self, filename):
        self._document.SaveAs(filename)