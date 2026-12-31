from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from anatomy import *
if stage>0:
 from garment import *
 from hair import *
 from details import *
finish()
