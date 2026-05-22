# image.py
from word.abstract.paragraph    import AbstractParagraph
from word.abstract.image        import AbstractImage
from word.lib_docx.element      import XMLElement
from docx.shared                import Emu, Pt, Cm
from docx.oxml                  import parse_xml


# ======== ========= ========= ========= ========= ========= ========= =========

class _AbstractImageFormat(XMLElement):
    @property
    def width(self) -> float:
        raise NotImplementedError()

    @property
    def height(self) -> float:
        raise NotImplementedError()

    @width.setter
    def width(self, value: float):
        raise NotImplementedError()

    @height.setter
    def height(self, value: float):
        raise NotImplementedError()

    def remove(self):
        raise NotImplementedError()

# ======== ========= ========= ========= ========= ========= ========= =========

class _NewImageFormat(_AbstractImageFormat):
    @property
    def width(self) -> float:
        return self._object.extent.cx.cm

    @property
    def height(self) -> float:
        return self._object.extent.cy.cm

    @width.setter
    def width(self, value: float):
        value = Cm(value).emu
        self._lock_aspect_ratio(False)
        self._object.extent.cx = value                          # Размер самого изображения
        self._object.graphic.graphicData.pic.spPr.cx = value    # Размер области, в которое рисуется

    @height.setter
    def height(self, value: float):
        value = Cm(value).emu
        self._lock_aspect_ratio(False)
        self._object.extent.cy = value
        self._object.graphic.graphicData.pic.spPr.cy = value

    def _lock_aspect_ratio(self, enable):
        frame = self._find(self._object, ["wp:cNvGraphicFramePr"])
        if frame is None:
            wp = self._object.nsmap["wp"]
            self._object.append(parse_xml(f"<wp:cNvGraphicFramePr xmlns:wp=\"{wp}\"></wp:cNvGraphicFramePr>"))
            frame = self._find(self._object, ["wp:cNvGraphicFramePr"])
        locks = self._find(frame, ["a:graphicFrameLocks"])
        if locks is None:
            frame.append(parse_xml(f"<a:graphicFrameLocks xmlns:a=\"{self._object.graphic.nsmap['a']}\"/>"))
            locks = self._find(frame, ["a:graphicFrameLocks"])
        self._set(locks, "noChangeAspect", str(int(enable)))

    def remove(self):
        image  = self._object.getparent()
        parent = image.getparent()
        parent.remove(image)

# ======== ========= ========= ========= ========= ========= ========= =========

class _OldImageFormat(_AbstractImageFormat):
    def __init__(self, obj):
        super().__init__(obj)
        self._height = None
        self._width  = None

        style = self._get(self._object, "style")
        if style is None:
            raise RuntimeError("The image doesn't contain style data!")

        for part in style.split(';'):
            if "height:" in part:
                self._height = float(part.split(':')[1].replace("pt", ""))
            elif "width:" in part:
                self._width  = float(part.split(':')[1].replace("pt", ""))
        if self._height is None or self._width is None:
            raise RuntimeError("The image hasn't size!")

    @property
    def width(self) -> float:
        return Pt(self._width).cm

    @property
    def height(self) -> float:
        return Pt(self._height).cm

    @width.setter
    def width(self, value: float):
        width = round(Cm(value).pt, 2)
        style = self._get(self._object, "style")
        self._set(self._object, "style", style.replace(f"width:{self._width}", f"width:{width}"))
        self._width = width

    @height.setter
    def height(self, value: float):
        height = round(Cm(value).pt, 2)
        style  = self._get(self._object, "style")
        self._set(self._object, "style", style.replace(f"height:{self._height}", f"height:{height}"))
        self._height = height

    def remove(self):
        self._object.getparent().remove(self._object)

# ======== ========= ========= ========= ========= ========= ========= =========

class Image(AbstractImage, XMLElement):
    def __init__(self, document, obj, paragraph, new_format):
        super().__init__(obj)
        self._document   = document
        self._paragraph  = paragraph
        self._shape_data = None                                                                                         # type: _AbstractImageFormat
        self._read(new_format)

    @property
    def paragraph(self) -> AbstractParagraph:
        return self._paragraph

    @property
    def width(self) -> None | float:
        return self._shape_data.width

    @property
    def height(self) -> None | float:
        return self._shape_data.height

    def _read(self, new_format):
        if new_format:
            self._shape_data = _NewImageFormat(self._find(self._object, ["wp:inline"]))
        else:
            self._shape_data = _OldImageFormat(self._find(self._object, [".//v:shape"]))

    # ======== ========= ========= ========= ========= ========= ========= =========

    @width.setter
    def width(self, value: float):
        self._shape_data.width = value

    @height.setter
    def height(self, value: float):
        self._shape_data.height = value

    def autofit(self):
        paragraph_format        = self._paragraph.format
        setup                   = self._document.sections[0]

        page_width              = Emu(setup.page_width - (setup.left_margin + setup.right_margin)).cm
        paragraph_indents       = paragraph_format.left_indent + paragraph_format.right_indent
        width                   = page_width - paragraph_indents

        aspect_ratio            = self._shape_data.width / self._shape_data.height
        height                  = width / aspect_ratio

        self._shape_data.width  = width
        self._shape_data.height = height

    def remove(self):
        self._shape_data.remove()