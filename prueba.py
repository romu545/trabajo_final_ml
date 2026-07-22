import sys
import subprocess

print(f"✅ Python ejecutable: {sys.executable}")
print(f"✅ Versión: {sys.version}")

# Verificar que ucimlrepo esté disponible
try:
    import ucimlrepo
    print(f"✅ ucimlrepo versión {ucimlrepo.__version__} está disponible")
except ImportError:
    print("❌ ucimlrepo no encontrado en este kernel")
    print("Instalando...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "ucimlrepo"])
    import ucimlrepo
    print("✅ Instalado exitosamente")

# Ahora importar todo
from ucimlrepo import fetch_ucirepo
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("✅ Todas las librerías importadas correctamente")