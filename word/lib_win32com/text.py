# text.py


def prepare_text(rng) -> str:
    text = rng.Text
    if '\r' in text:
        if text[-1] == '\x07': # управляющий символ, встречающийся в таблицах
            text = text[:-1]
        text = text.replace('\r', '')
        if text and len(text) == max(1, rng.InlineShapes.Count):
            if f"<w:t>{text}</w:t>" not in rng.WordOpenXML:
                return "" # это управляющий символ
    return text