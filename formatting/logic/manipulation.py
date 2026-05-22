# manipulation.py
from formatting.structures      import TextManipulation, LineAction, LineActionPlace
from word.abstract.paragraph    import AbstractParagraph
from formatting.logic.replacer  import Replacer


class ParagraphManipulation:
    def __init__(self, paragraph: AbstractParagraph, replacer: Replacer):
        self._paragraph = paragraph
        self._replacer  = replacer

    def update(self, data: TextManipulation):
        regex = self._replacer.regex()
        if regex is None or regex.groups():
            match data.action:
                case LineAction.NONE:
                    return
                case LineAction.APPEND:  # до/после/вместо
                    self._append_action(data)
                case LineAction.REMOVE:  # до/после/этот параграф
                    self._remove_action(data)
                case _:
                    raise ValueError(f"Unknown LineAction: {data.action}")

    def _append_action(self, data: TextManipulation):
        match data.place:
            case LineActionPlace.BEFORE:
                for _ in range(data.count):
                    self._paragraph.insert_paragraph_before(data.text or "")
            case LineActionPlace.CURRENT:
                self._replacer.replace_text(data.text or "")
            case LineActionPlace.AFTER:
                for _ in range(data.count):
                    self._paragraph.insert_paragraph_after(data.text or "")
            case _:
                raise ValueError(f"Unknown LineAction: {data.action}")

    def _remove_action(self, data: TextManipulation):
        match data.place:
            case LineActionPlace.BEFORE:
                for _ in range(data.count):
                    p = self._paragraph.prev()
                    if p is None:
                        break
                    p.remove()
            case LineActionPlace.CURRENT:
                self._paragraph.remove()
            case LineActionPlace.AFTER:
                for _ in range(data.count):
                    p = self._paragraph.next()
                    if p is None:
                        break
                    p.remove()
            case _:
                raise ValueError(f"Unknown LineAction: {data.action}")