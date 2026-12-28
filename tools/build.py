"""Build every tool from _source/ and copy each finished page into its folder."""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "_source"

for folder, script in (("compare", "tools/build.py"), ("redline", "tools/make_index.py"), ("packet", "tools/build.py")):
    subprocess.run([sys.executable, str(SOURCE / folder / script)], check=True)

for page, folder in (("compare/index.html", "compare"), ("redline/index.html", "redline"),
                     ("packet/index.html", "packet"), ("packet/watch.html", "tracker"), ("whip/index.html", "whip")):
    (ROOT / folder).mkdir(exist_ok=True)
    shutil.copy(SOURCE / page, ROOT / folder / "index.html")
    print(folder + "/index.html")
