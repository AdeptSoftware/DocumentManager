# font.py
from word.abstract.font         import AbstractFont
from word.lib_docx.element      import Element
from word.lib_docx.constants    import WD_COLOR_INDEX_MAP, WD_UNDERLINE_MAP
from word.color                 import Color
from word.enums                 import UnderlineType, StrikethroughType, ColorIndex
from docx.enum.text             import WD_UNDERLINE, WD_COLOR_INDEX
from docx.shared                import Emu, Pt, RGBColor
from docx.oxml                  import OxmlElement
from docx.text.run              import Run as _Run
from copy                       import deepcopy


class Font(AbstractFont, Element):
    def __init__(self, obj, styles):
        super().__init__(obj, styles)
        self._runs  = [obj]

    # ======== ========= ========= ========= ========= ========= ========= =========

    def append(self, run):
        # Добавление run, которые имеют те же параметры шрифта (идут друг за другом)
        # Удалять копии нельзя, так как достоверно знать невозможно о том, есть ли там какая-то еще полезная информация
        # Пример: run ничем не отчается от другого в плане параметров шрифта, но содержит изображение
        self._runs.append(run)

    def compare(self, font: "Font"):
        if self._element.rPr is None and font._element.rPr is None:
            return True
        if self._element.rPr is None and font._element.rPr is not None:
            return False
        if self._element.rPr is not None and font._element.rPr is None:
            return False
        return self._element.rPr.xml == font._element.rPr.xml

    def delete(self):
        parent = self._element.getparent()
        for run in self._runs:
            parent.remove(run.element)
        self._object = None
        self._runs.clear()

    def split(self, index) -> AbstractFont:
        text = self.text
        if index <= 0 or index > len(text):
            raise ValueError("Index out of range")

        self.text, substring = text[:index], text[index:]
        r   = OxmlElement("w:r")
        self._element.addnext(r)
        r.append(deepcopy(self._element.rPr))
        run = _Run(r, self._element.getparent())
        run.text = substring
        return Font(run, self._styles)

    # ======== ========= ========= ========= ========= ========= ========= =========

    @property
    def text(self) -> str:
        return "".join([run.text.replace('\n', '') for run in self._runs])

    @property
    def name(self) -> str:
        name = self._object.font.name
        return self._styles.text_font.name if name is None else name

    @property
    def size(self) -> float:
        # Пустые абзацы не содержат информацию о размере абзаца
        size = self._object.font.size
        if size is None:
            size = self._find(self._object.element.rPr, ["w:sz"], "w:val")
            if size is None: # Иногда размеры хранятся в "w:p" (paragraph), а не "w:r" (run)
                size = self._find(self._element.getparent(), ["w:pPr", "w:rPr", "w:sz"], "w:val")
            return self._styles.text_font.size if size is None else float(size) / 2.0
        return Emu(size).pt

    @property
    def bold(self) -> bool:
        bold = self._object.font.bold
        return self._styles.text_font.bold if bold is None else bold

    @property
    def italic(self) -> bool:
        italic = self._object.font.italic
        return self._styles.text_font.italic if italic is None else italic

    @property
    def underline(self) -> UnderlineType:
        underline_type = self._object.font.underline
        if underline_type is None:
            return self._styles.text_font.underline
        return WD_UNDERLINE_MAP.get(underline_type)

    @property
    def strikethrough(self) -> StrikethroughType:
        if self._object.font.strike:
            return StrikethroughType.SINGLE
        if self._object.font.double_strike:
            return StrikethroughType.DOUBLE
        return self._styles.text_font.strikethrough

    @property
    def subscript(self) -> bool:
        subscript = self._object.font.subscript
        return self._styles.text_font.subscript if subscript is None else subscript

    @property
    def superscript(self) -> bool:
        superscript = self._object.font.superscript
        return self._styles.text_font.superscript if superscript is None else superscript

    @property
    def text_color(self) -> int:
        color = self._object.font.color.rgb
        return self._styles.text_font.text_color if color is None else int(Color(*color))

    @property
    def highlight_index(self) -> ColorIndex:
        index = self._object.font.highlight_color
        if index == WD_COLOR_INDEX.AUTO:
            return self._styles.text_font.highlight_index
        return WD_COLOR_INDEX_MAP.get(index)

    @property
    def underline_color(self) -> int:
        color = self._find(self._element.rPr, ["w:u"], "w:color")
        if color is None or color == "auto":
            return self._styles.text_font.underline_color
        return int(Color.fromHex(color))

    # ======== ========= ========= ========= ========= ========= ========= =========

    @text.setter
    def text(self, value: str):
        self._object.text = value

        for run in self._runs[1:]:
            run.element.getparent().remove(run.element)
        self._runs = [ self._object ]

    @name.setter
    def name(self, value: str):
        for run in self._runs:
            run.font.name = value

    @size.setter
    def size(self, value: float):
        for run in self._runs:
            run.font.size = Pt(value)

    @bold.setter
    def bold(self, enable: bool):
        for run in self._runs:
            run.font.bold = enable

    @italic.setter
    def italic(self, enable: bool):
        for run in self._runs:
            run.font.italic = enable

    @underline.setter
    def underline(self, value: UnderlineType):
        for run in self._runs:
            run.font.underline = WD_UNDERLINE_MAP.key(value)

    @strikethrough.setter
    def strikethrough(self, value: StrikethroughType):
        for run in self._runs:
            match value:
                case StrikethroughType.SINGLE:
                    run.font.strike         = True
                    run.font.double_strike  = False
                case StrikethroughType.DOUBLE:
                    run.font.strike         = False
                    run.font.double_strike  = True
                case StrikethroughType.NONE:
                    run.font.strike         = False
                    run.font.double_strike  = False
                case _:
                    raise ValueError(f"Unsupported StrikethroughType: {value}")

    @subscript.setter
    def subscript(self, enable: bool):
        for run in self._runs:
            run.font.subscript = enable

    @superscript.setter
    def superscript(self, enable: bool):
        for run in self._runs:
            run.font.superscript = enable

    @text_color.setter
    def text_color(self, argb: int):
        for run in self._runs:
            run.font.color.rgb = RGBColor(*Color.fromARGB(argb).as3Component())

    @highlight_index.setter
    def highlight_index(self, index: ColorIndex):
        for run in self._runs:
            run.font.highlight_color = WD_COLOR_INDEX_MAP.key(index)

    @underline_color.setter
    def underline_color(self, argb: int):
        for run in self._runs:
            p    = run.element.rPr
            elem = self._find(p, ["w:u"])
            if elem is None:
                clr = str(Color.fromARGB(argb))
                p.append(self._make(p, "w:u", { "w:color": clr, "w:val": WD_UNDERLINE.SINGLE[1] }))
            else:
                self._set(elem, "w:color", RGBColor(*Color.fromARGB(argb).as3Component()))
