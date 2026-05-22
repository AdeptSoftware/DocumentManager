from word.lib_win32com.reader   import WordBaseStyleReader, WordStyleFile
from word.lib_win32com.document import Document as Win32Document
from word.lib_docx.document     import Document as FastDocument
from word.structures            import *
from math                       import floor
import os


def recursive_comparer(obj1, obj2, path="", ignore=None):
    if ignore and any(item in path for item in ignore):
        return

    if type(obj1) is not type(obj2):
        print(f"{path}: instances have different types!\n{str(obj1)}\n{str(obj2)}")
        return

    if isinstance(obj1, list):
        if len(obj1) != len(obj2):
            print(f"{path}: lists of different lengths!\n{str(obj1)}\n{str(obj2)}")
            return

        for index in range(len(obj1)):
            recursive_comparer(obj1[index], obj2[index], f"{path}[{index}]", ignore)
        return

    if isinstance(obj1, dict):
        if len(obj1.keys()) != len(obj2.keys()):
            print(f"{path}: dicts of different lengths!\n{str(obj1)}\n{str(obj2)}")
            return

        for key in obj1:
            if key not in obj2:
                print(f"{path}: key \"{key}\" not found in other dict!")
                continue

            recursive_comparer(obj1[key], obj2[key], f"{path}[\"{key}\"]", ignore)
        return

    if isinstance(obj1, float):
        if floor(obj1 * 100.0) / 100.0 != floor(obj2 * 100.0) / 100.0:
            if obj1 == 0.0 or abs(obj2-obj1) / obj1 > 0.0035: # макс. погрешность при конвертации
                print(f"{path}: objects not equal!\n{obj1:2f}\n{obj2:2f}")
        return

    if obj1 != obj2:
        print(f"{path}: objects not equal!\n{str(obj1)}\n{str(obj2)}")


def check_all(document):
    reader = WordBaseStyleReader()
    reader.open(document)

    doc1   = FastDocument(document, WordStyleFile(reader.json()))
    doc2   = Win32Document(document)

    dict1  = doc1.json()
    dict2  = doc2.json()
    recursive_comparer(dict1, dict2, ignore=[
        # win32: Проблема с текстовым эффектом и темой wdThemeColorText1, если текст состоит из пробела
        "[\"paragraphs\"][4][\"fonts\"][11][\"text_color\"]",
        "[\"paragraphs\"][4][\"fonts\"][14][\"text_color\"]",
        # win32: Границы ячейки учитывают границы таблицы/соседних строк из-за чего показывает вычисленное значение
        "borders",
        # win32: Для объединенных ячеек невозможно получить высоту?
        "height"
    ])

    bp = 0


check_all(f"{os.path.dirname(os.path.abspath(__file__))}\\example.docx")