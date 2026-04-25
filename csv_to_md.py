# csv_to_md.py
import pandas as pd
import sys

def generar_wiki(csv_path, machine_name="Máquina Local"):
    try:
        # Cargar CSV
        df = pd.read_csv(csv_path)
        
        # Agrupar por versión y N, calculando el promedio de tiempo en ms
        summary = df.groupby(['version', 'n'])['tiempo_ms'].mean().unstack()
        summary = summary.round(2)
        
        # Generar Markdown
        md = f"### Resultados del Benchmark: {machine_name}\n\n"
        md += "| Versión | N=1000 (ms) | N=2000 (ms) | N=3000 (ms) |\n"
        md += "|---|---|---|---|\n"
        
        for index, row in summary.iterrows():
            # Maneja la posible ausencia de columnas si un test falló o no se corrió para ese N
            v1000 = row.get(1000, 'N/A')
            v2000 = row.get(2000, 'N/A')
            v3000 = row.get(3000, 'N/A')
            md += f"| `{index}` | {v1000} | {v2000} | {v3000} |\n"
            
        print(md)
        
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {csv_path}. Ejecuta el benchmark primero.")
    except Exception as e:
        print(f"Ocurrió un error al procesar los datos: {e}")

if __name__ == "__main__":
    nombre_maquina = sys.argv[1] if len(sys.argv) > 1 else "Máquina Local"
    generar_wiki("resultados.csv", nombre_maquina)