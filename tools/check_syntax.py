import py_compile
from pathlib import Path
import sys
import traceback

files = [p for p in Path('.').rglob('*.py') if 'venv' not in p.parts and '.venv' not in p.parts]
err = False
for f in files:
    try:
        py_compile.compile(str(f), doraise=True)
    except Exception:
        err = True
        print('ERROR in', f)
        traceback.print_exc()
if err:
    sys.exit(1)
print('All files compiled successfully')
