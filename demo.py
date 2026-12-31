"""외부 계정이나 인프라 없이 실행하는 MaintenanceFlow 합성 예제다."""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from maintenance import *

print(diagnose([[62,2],[65,3],[79,6],[98,9]]))
