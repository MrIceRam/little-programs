from pathlib import Path
import sys,win32com.client as com
w=com.DispatchEx('Word.Application')
w.Visible=False;w.DisplayAlerts=0;w.AutomationSecurity=3
p=Path(sys.argv[1]).resolve()
try:
 d=w.Documents.Open(str(p),ConfirmConversions=False,ReadOnly=False,AddToRecentFiles=False,Visible=False)
 d.Repaginate()
 if len(sys.argv)>2:
  for t in d.TablesOfContents:t.Update()
  d.Repaginate()
  for t in d.TablesOfContents:t.UpdatePageNumbers()
  d.Fields.Update()
  d.Repaginate()
  d.Fields.Update()
  d.Save()
 print(d.ComputeStatistics(2),d.OMaths.Count,d.InlineShapes.Count)
 d.ExportAsFixedFormat(str(p.with_suffix('.pdf')),17,CreateBookmarks=1)
 d.Close(False)
finally:w.Quit(False)
