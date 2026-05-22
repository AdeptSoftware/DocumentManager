# main.py - точка входа
from app                import Application
from main               import MainWidget
from classes.version    import BuildTracker

tracker = BuildTracker()
app     = Application(w=750, h=500, title="DocumentManager", icon="icons/main.ico", version=tracker.version())
app.set(MainWidget())
app.move_to_center()
app.run()

""" 
# Что нужно переименовать:
Font:
strikeout -> strikethrough
font color, underline color, text highlight color
заливка - shading

Paragraph:
heading level -> outline level
indent first -> indentation special
spacing before, spacing after, line spacing
single, 1,5 lines, double, at least, exactly, multiple
отступ/выступ -> special indentation: none, first line, hanging

Table Option:
cell margins, spacing between cells

Table Properties:
indent from left
borders and shading
"""