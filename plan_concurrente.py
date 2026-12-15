from datetime import datetime, timedelta
import argparse
import json
import os
import random
import time


class PlanConcurrente:
    def __init__(self, nombre_usuario="Usuario"):
        self.nombre = nombre_usuario
        self.fecha_inicio = datetime.now()

        # Bancos de acciones por área
        self.acciones_mentales = [
            "Leer 20 páginas de un libro de psicología o desarrollo personal",
            "Meditar 10 minutos (enfoque en claridad mental)",
            "Escribir 5 minutos de journaling sobre un desafío del día",
            "Practicar el pensamiento crítico: cuestionar una creencia propia",
            "Escuchar un podcast de 15-20 min sobre mentalidad de crecimiento",
            "Hacer un ejercicio de visualización de metas a 1 año",
            "Revisar y ajustar una creencia limitante",
            "Practicar gratitud: escribir 3 cosas concretas",
        ]

        self.acciones_economicas = [
            "Revisar gastos del día anterior y clasificarlos (necesidad vs deseo)",
            "Investigar 15 minutos sobre una fuente de ingreso adicional",
            "Ahorrar o invertir una cantidad fija (aunque sea pequeña)",
            "Aprender un concepto financiero nuevo (interés compuesto, cashflow, etc.)",
            "Contactar a 1 persona de tu red por valor o posible colaboración",
            "Mejorar un skill que aumente tu valor profesional (30 min)",
            "Analizar una oportunidad de negocio o freelance",
            "Revisar y optimizar un gasto recurrente",
        ]

        self.acciones_comunicacion = [
            "Practicar una frase asertiva frente al espejo (2-3 veces)",
            "Identificar una conversación reciente y analizar qué se pudo mejorar",
            "Escuchar activamente a alguien sin interrumpir ni dar consejos no pedidos",
            "Expresar una opinión de forma clara y respetuosa en una conversación real",
            "Practicar el 'yo siento / yo necesito' en lugar de acusar",
            "Observar el lenguaje corporal de una persona asertiva y anotar 2 gestos",
            "Pedir feedback a alguien de confianza sobre cómo te comunicas",
            "Preparar y ensayar una conversación difícil que tengas pendiente",
        ]

    def generar_plan_semanal(self, semanas=4):
        """Genera un plan concurrente de varias semanas."""
        plan = {
            "usuario": self.nombre,
            "fecha_inicio": self.fecha_inicio.strftime("%Y-%m-%d"),
            "duracion_semanas": semanas,
            "semanas": [],
        }

        for semana in range(1, semanas + 1):
            semana_data = {
                "numero": semana,
                "fecha_inicio": (
                    self.fecha_inicio + timedelta(weeks=semana - 1)
                ).strftime("%Y-%m-%d"),
                "enfoque_semanal": self._enfoque_semana(semana),
                "acciones_diarias": self._generar_acciones_diarias(),
            }
            plan["semanas"].append(semana_data)

        return plan

    def _enfoque_semana(self, semana):
        enfoques = [
            "Construir base: disciplina y claridad",
            "Profundizar en comunicación asertiva",
            "Acelerar resultados económicos",
            "Integración y consolidación de hábitos",
        ]
        return enfoques[(semana - 1) % len(enfoques)]

    def _generar_acciones_diarias(self):
        """Genera 3 acciones concurrentes (1 por área) para cada día."""
        dias = [
            "Lunes",
            "Martes",
            "Miércoles",
            "Jueves",
            "Viernes",
            "Sábado",
            "Domingo",
        ]
        acciones = {}

        for dia in dias:
            acciones[dia] = {
                "mental": random.choice(self.acciones_mentales),
                "economico": random.choice(self.acciones_economicas),
                "comunicacion": random.choice(self.acciones_comunicacion),
            }
        return acciones

    def imprimir_plan(self, plan):
        """Imprime el plan de forma legible."""
        print("=" * 70)
        print(f"PLAN CONCURRENTE DE CRECIMIENTO — {plan['usuario'].upper()}")
        print(
            f"Inicio: {plan['fecha_inicio']} | "
            f"Duración: {plan['duracion_semanas']} semanas"
        )
        print("=" * 70)
        print("\nOBJETIVO GENERAL:")
        print("  • Crecer mentalmente (claridad, disciplina y autoconocimiento)")
        print("  • Crecer económicamente (ingresos, ahorro e inversiones)")
        print("  • Mejorar comunicación con personas asertivas")
        print("\nLos tres planes se ejecutan EN PARALELO cada día.\n")

        for semana in plan["semanas"]:
            print("-" * 70)
            print(f"SEMANA {semana['numero']} | {semana['fecha_inicio']}")
            print(f"Enfoque: {semana['enfoque_semanal']}")
            print("-" * 70)

            for dia, acciones in semana["acciones_diarias"].items():
                print(f"\n  {dia}:")
                print(f"    🧠 Mental:       {acciones['mental']}")
                print(f"    💰 Económico:    {acciones['economico']}")
                print(f"    🗣️  Comunicación: {acciones['comunicacion']}")

        print("\n" + "=" * 70)
        print("RECOMENDACIONES DE USO:")
        print("  1. Elige 1-2 acciones por área al día (no intentes hacer todas).")
        print("  2. Prioriza la consistencia sobre la intensidad.")
        print("  3. Al final de cada semana, revisa qué funcionó y ajusta.")
        print("  4. Las personas asertivas respetan tus límites y expresan los suyos.")

    def iniciar(self, semanas=4, archivo_plan="/root/plan_concurrente.json",
                archivo_log="/root/plan_concurrente.log", intervalo_segundos=86400):
        """Mantiene el plan activo y registra una acción diaria durante el periodo."""
        plan = self.generar_plan_semanal(semanas)

        with open(archivo_plan, "w", encoding="utf-8") as archivo:
            json.dump(plan, archivo, ensure_ascii=False, indent=2)

        total_dias = semanas * 7
        dias_espanol = [
            "Lunes",
            "Martes",
            "Miércoles",
            "Jueves",
            "Viernes",
            "Sábado",
            "Domingo",
        ]

        for dia_transcurrido in range(total_dias):
            fecha = self.fecha_inicio + timedelta(days=dia_transcurrido)
            numero_semana = dia_transcurrido // 7 + 1
            nombre_dia = dias_espanol[fecha.weekday()]
            acciones = plan["semanas"][numero_semana - 1]["acciones_diarias"][nombre_dia]

            registro = (
                f"[{fecha.strftime('%Y-%m-%d')}] "
                f"Semana {numero_semana} - {nombre_dia}\n"
                f"  Mental: {acciones['mental']}\n"
                f"  Económico: {acciones['economico']}\n"
                f"  Comunicación: {acciones['comunicacion']}\n"
            )

            with open(archivo_log, "a", encoding="utf-8") as archivo:
                archivo.write(registro)

            print(registro, flush=True)

            if dia_transcurrido < total_dias - 1:
                time.sleep(intervalo_segundos)

        print(
            f"\nPlan de {semanas} semanas completado.",
            flush=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plan concurrente de crecimiento")
    parser.add_argument("--nombre", default="Usuario")
    parser.add_argument("--semanas", type=int, default=4)
    parser.add_argument(
        "--iniciar",
        action="store_true",
        help="Mantener el plan activo durante las semanas indicadas",
    )
    args = parser.parse_args()

    planificador = PlanConcurrente(args.nombre)

    if args.iniciar:
        if args.semanas < 1:
            parser.error("--semanas debe ser al menos 1")
        planificador.iniciar(semanas=args.semanas)
    else:
        plan = planificador.generar_plan_semanal(args.semanas)
        planificador.imprimir_plan(plan)
