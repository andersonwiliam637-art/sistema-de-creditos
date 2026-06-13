from datetime import datetime
from database import Database

class Solicitud:
    def __init__(self, db: Database):
        self.db = db

    def nueva_solicitud(self, nombre: str, ingreso: float, deuda: float, 
                       monto_solicitado: float = 0.0, comentarios: str = ""):
        
        score = self.calcular_score(ingreso, deuda)
        decision = self.evaluar_decision(score)
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        query = '''
        INSERT INTO solicitudes 
        (nombre, ingreso, deuda, score, decision, fecha)
        VALUES (?, ?, ?, ?, ?, ?)
        '''
        self.db.execute(query, (nombre, ingreso, deuda, score, decision, fecha))
        
        print(f"\n✅ ¡Solicitud guardada exitosamente!")
        print(f"   Nombre   : {nombre}")
        print(f"   Score    : {score}")
        print(f"   Decisión : {decision}")

    def calcular_score(self, ingreso: float, deuda: float) -> float:
        if ingreso <= 0:
            return 300.0
        ratio = deuda / ingreso
        score = max(300, min(850, 850 - (ratio * 450) + (ingreso / 30)))
        return round(score, 1)

    def evaluar_decision(self, score: float) -> str:
        if score >= 700:
            return "APROBADO"
        elif score >= 550:
            return "APROBADO CON CONDICIONES"
        else:
            return "RECHAZADO"

    def ver_todas(self):
        return self.db.fetch_all("SELECT * FROM solicitudes ORDER BY fecha DESC")

    def generar_reporte_aprobados(self):
        query = "SELECT * FROM solicitudes WHERE decision = 'APROBADO' ORDER BY fecha DESC"
        registros = self.db.fetch_all(query)
        
        print("\n" + "="*70)
        print("          REPORTE DE SOLICITUDES APROBADAS")
        print("="*70)
        print(f"Total de aprobados: {len(registros)}\n")
        
        with open("reporte_aprobados.txt", "w", encoding="utf-8") as f:
            f.write("REPORTE DE SOLICITUDES APROBADAS\n")
            f.write("="*60 + "\n\n")
            
            for r in registros:
                linea = (f"Fecha: {r['fecha']}\n"
                        f"Nombre: {r.get('nombre', 'N/A')}\n"
                        f"Ingreso:Q{r['ingreso']:,.2f}\n"
                        f"Deuda:Q{r['deuda']:,.2f}\n"
                        f"Score: {r['score']}\n"
                        f"Decisión: {r['decision']}\n"
                        f"{'-'*60}\n")
                print(linea.strip())
                f.write(linea)
        
        print(f"\n📄 Reporte guardado como: reporte_aprobados.txt")