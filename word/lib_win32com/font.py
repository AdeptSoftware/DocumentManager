# font.py
from word.abstract.font             import AbstractFont
from word.enums                     import UnderlineType, StrikethroughType, ColorIndex
from word.lib_win32com.constants    import WD_UNDERLINE_MAP, WD_COLOR_INDEX_MAP
from word.color                     import Color
from word.lib_win32com.text         import prepare_text


import re
_REGEX = re.compile(r"<w:color(.*?)/>")


class Font(AbstractFont):
    def __init__(self, obj):
        self._object = obj

    @property
    def text(self) -> str:
        return prepare_text(self._object)

    @property
    def name(self) -> str:
        return self._object.Font.Name

    @property
    def size(self) -> float:
        return self._object.Font.Size

    @property
    def bold(self) -> bool:
        return bool(self._object.Font.Bold)

    @property
    def italic(self) -> bool:
        return bool(self._object.Font.Italic)

    @property
    def underline(self) -> UnderlineType:
        return WD_UNDERLINE_MAP.get(self._object.Font.Underline)

    @property
    def strikethrough(self) -> StrikethroughType:
        if self._object.Font.StrikeThrough:
            return StrikethroughType.SINGLE
        if self._object.Font.DoubleStrikeThrough:
            return StrikethroughType.DOUBLE
        return StrikethroughType.NONE

    @property
    def subscript(self) -> bool:
        return bool(self._object.Font.Subscript)

    @property
    def superscript(self) -> bool:
        return bool(self._object.Font.Superscript)

    @property
    def text_color(self) -> Color:
        """
        theme_color = self._object.Font.TextColor.ObjectThemeColor
        if theme_color >= 0:
            if theme_color < 12:
                theme = self._object.Document.DocumentTheme.ThemeColorScheme
                return int(Color.fromBGR(theme.Colors(theme_color + 1).RGB | 0xFF000000))
            else:
                ???
        """
        xml = self._object.WordOpenXML
        if "w:themeColor" in xml:
            content = _REGEX.findall(xml)
            if len(content) == 1:
                content = content[0].strip().split(' ')
                content = [ item.split('=') for item in content ]
                content = { key: value.removeprefix('\"').removesuffix('\"') for key, value in content }
                return int(Color.fromHex(content["w:val"]))
        if self._object.Font.TextColor.ObjectThemeColor > 12:
            pass
            # Этот код выполняется когда попадается текст с текстовым эффектом "текст 1"
            # При этом сам текст состоит из пробелов. В этом случае отсутствует информация о wdThemeColorText1
            # Что с этим делать решительно не понятно
        return int(Color.fromBGR(self._object.Font.TextColor.RGB | 0xFF000000))

    @property
    def highlight_index(self) -> ColorIndex:
        return WD_COLOR_INDEX_MAP.get(self._object.HighlightColorIndex)

    @property
    def underline_color(self) -> int:
        return int(Color.fromBGR(self._object.Font.UnderlineColor))

    # ======== ========= ========= ========= ========= ========= ========= =========

    def delete(self):
        self._object.Delete()

    def split(self, index) -> AbstractFont:
        text = self.text
        if index <= 0 or index > len(text):
            raise ValueError("Index out of range")

        self.text, substring = text[:index], text[index:]

        rng = self._object.Duplicate
        rng.Collapse(0)
        rng.Text = substring
        return Font(run)

    # ======== ========= ========= ========= ========= ========= ========= =========

    @text.setter
    def text(self, value: str):
        self._object.Text = value

    @name.setter
    def name(self, value: str):
        self._object.Font.Name = value

    @size.setter
    def size(self, value: float):
        self._object.Font.Size = value

    @bold.setter
    def bold(self, enable: bool):
        self._object.Font.Bold = enable

    @italic.setter
    def italic(self, enable: bool):
        self._object.Font.Italic = enable

    @underline.setter
    def underline(self, value: UnderlineType):
        self._object.Font.Underline = WD_UNDERLINE_MAP.key(value)

    @strikethrough.setter
    def strikethrough(self, value: StrikethroughType):
        match value:
            case StrikethroughType.SINGLE:
                self._object.Font.StrikeThrough       = True
            case StrikethroughType.DOUBLE:
                self._object.Font.DoubleStrikeThrough = True
            case StrikethroughType.NONE:
                self._object.Font.StrikeThrough       = False
                self._object.Font.DoubleStrikeThrough = False
            case _:
                raise ValueError(f"Unsupported StrikethroughType: {value}")

    @subscript.setter
    def subscript(self, enable: bool):
        self._object.Font.Subscript = enable

    @superscript.setter
    def superscript(self, enable: bool):
        self._object.Font.Superscript = enable

    @text_color.setter
    def text_color(self, argb: int):
        self._object.Font.Color = Color.fromARGB(argb).toBGR()

    @highlight_index.setter
    def highlight_index(self, index: ColorIndex):
        self._object.HighlightColorIndex = WD_COLOR_INDEX_MAP.key(index)

    @underline_color.setter
    def underline_color(self, argb: int):
        self._object.Font.UnderlineColor = Color.fromARGB(argb).toBGR()
