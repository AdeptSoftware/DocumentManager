# document.py
from word.abstract.paragraph    import AbstractParagraph
from word.abstract.table        import AbstractTable
from word.abstract.image        import AbstractImage
from typing                     import Tuple


class AbstractDocument:
    @property
    def paragraphs(self) -> Tuple[AbstractParagraph]:
        raise NotImplementedError()

    @property
    def tables(self) -> Tuple[AbstractTable]:
        raise NotImplementedError()

    @property
    def images(self) -> Tuple[AbstractImage]:
        raise NotImplementedError()

    # ======== ========= ========= ========= ========= ========= ========= =========

    def json(self):
        return {
            "paragraphs":   [ p.json() for p in self.paragraphs ],
            "tables":       [ t.json() for t in self.tables ],
            "images":       [ i.json() for i in self.images ]
        }

    # ======== ========= ========= ========= ========= ========= ========= =========

    def save(self, filename):
        raise NotImplementedError()
