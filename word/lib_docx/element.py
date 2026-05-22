# element.py
from docx.oxml.ns import qn


class XMLElement:
    def __init__(self, obj):
        self._object = obj

    @property
    def _element(self):
        return self._object._element                                                                                    # noqa

    @property
    def _parent(self):
        return self._object._parent                                                                                     # noqa

    @staticmethod
    def _find(element, tags: list, *attributes):
        if element is None:
            return None

        if tags:
            tag = tags.pop(0)
            if isinstance(tag, list):
                return [ XMLElement._find(element, [sub] + tags.copy(), *attributes) for sub in tag ]
            if isinstance(tag, str):
                if tag.startswith('.'):
                    element = element.find(tag, namespaces=element.nsmap)
                else:
                    element = element.find(qn(tag))
                return XMLElement._find(element, tags, *attributes)
            else:
                raise ValueError(f"Unknown value type: {type(tag)}")
        elif attributes:
            return XMLElement._get(element, *attributes)
        else:
            return element

    @staticmethod
    def _get(element, *attributes):
        values = []
        for attribute in attributes:
            if ':' in attribute:
                values.append(element.get(qn(attribute)))
            else:
                values.append(element.get(attribute))
        if len(values) == 1:
            return values[0]
        return values

    @staticmethod
    def _set(element, attribute, value):
        if ':' in attribute:
            attribute = qn(attribute)
        element.set(attribute, str(value))

    @staticmethod
    def _make(element, tag: str, attributes):
        if ':' in tag:
            tag = qn(tag)
        return element.makeelement(tag, {qn(key) if ':' in key else key: value for key, value in attributes.items()})


    @staticmethod
    def _setx(element, tags: list, attribute: str, value: str):
        if tags:
            tag = tags.pop(0)
            if tag.startswith('.'):
                e = element.find(tag, namespaces=element.nsmap)
            else:
                e = element.find(qn(tag))

            if e is None:
                e = element.makeelement(qn(tag), {})
                element.append(e)
            XMLElement._setx(e, tags, attribute, value)
        else:
            XMLElement._set(element, attribute, value)


class Element(XMLElement):
    def __init__(self, obj, styles=None):
        super().__init__(obj)
        self._styles = styles