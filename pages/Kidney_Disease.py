import os
import runpy

page_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "app", "pages", "3_Kidney_Disease.py"))
if os.path.exists(page_path):
    runpy.run_path(page_path, run_name="__main__")
else:
    raise FileNotFoundError(page_path)
