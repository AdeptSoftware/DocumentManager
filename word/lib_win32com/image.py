# image.py
from word.abstract.paragraph        import AbstractParagraph
from word.abstract.image            import AbstractImage
from word.lib_win32com.constants    import PT2CM


class Image(AbstractImage):
    def __init__(self, obj, paragraph: AbstractParagraph):
        self._paragraph = paragraph
        self._object    = obj

    @property
    def paragraph(self) -> AbstractParagraph:
        return self._paragraph

    @property
    def width(self) -> float:
        return PT2CM * self._object.Width

    @property
    def height(self) -> float:
        return PT2CM * self._object.Height

    # ======== ========= ========= ========= ========= ========= ========= =========

    @width.setter
    def width(self, value: float):
        self._object.LockAspectRatio = False
        self._object.Width = value / PT2CM

    @height.setter
    def height(self, value: float):
        self._object.LockAspectRatio = False
        self._object.Height = value / PT2CM

    def autofit(self):
        paragraph_format                = self._paragraph.format
        setup                           = self._object.Application.ActiveDocument.PageSetup

        page_width                      = setup.PageWidth - (setup.LeftMargin + setup.RightMargin)
        paragraph_indents               = (paragraph_format.left_indent + paragraph_format.right_indent) / PT2CM
        width                           = page_width - paragraph_indents

        # Если включить LockAspectRatio для старых форматов изображений, то оно не будет работать. Подстрахуемся
        self._object.LockAspectRatio    = False
        aspect_ratio                    = self._object.Width / self._object.Height
        height                          = width / aspect_ratio

        self._object.Width              = width
        self._object.Height             = height

    def remove(self):
        self._object.Delete()