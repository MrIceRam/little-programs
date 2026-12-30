from pathlib import Path
import win32com.client as com
import sys
p=Path('КР19/Оськин_КВБО-11-24_Вариант_19.docx').resolve()
app=com.DispatchEx("Word.Application")
app.Visible=False
app.DisplayAlerts=0
app.AutomationSecurity=3
try:
 d=app.Documents.Open(str(p),ConfirmConversions=False,ReadOnly=True,AddToRecentFiles=False,Visible=False)
 d.Repaginate()
 print(d.ComputeStatistics(2),'pages',d.OMaths.Count,'equations',d.InlineShapes.Count,'images')
 d.ExportAsFixedFormat(str(p.with_suffix('.pdf')),17,CreateBookmarks=1)
 d.Close(False)
finally:
 app.Quit(False)
