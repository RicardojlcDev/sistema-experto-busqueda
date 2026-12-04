# Sistema experto para seleccionar, ejecutar y comparar algoritmos de búsqueda y optimización

Aplicación en Python + Streamlit que recibe un problema en JSON (grafo, laberinto u optimización), identifica sus propiedades, hace preguntas pertinentes, aplica reglas IF–THEN para recomendar algoritmos y experimentos, los ejecuta con trazas y compara los resultados.

Algoritmos: BFS, DFS, UCS, Greedy Best-First, A\*, Hill Climbing y algoritmo genético (opcional).

## Requisitos

- Python 3.10 o superior
- Dependencias en `requirements.txt` (streamlit, pandas, networkx, matplotlib)

## Ejecución (VS Code / terminal)

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Se abre el navegador en `http://localhost:8501`. Sube cualquier archivo de `ejemplos_json/` con el botón de carga.

## Uso de la aplicación

1. **Carga y validación:** sube un `.json` o elige uno de `ejemplos_json/` y pulsa *Cargar ejemplo*. Se muestran el tipo detectado, los hechos, los errores y las advertencias.
2. **Preguntas:** responde solo lo que el sistema pide; al guardar pueden aparecer nuevas preguntas. *Responder lo pendiente con valores por defecto* agiliza la demo.
3. **Sistema experto:** reglas activadas (SI … ENTONCES …), compatibilidad/pertinencia/utilidad, descartes, experimento elegido (se puede cambiar por otro compatible y marcar/desmarcar algoritmos) y, si aplica, la verificación de admisibilidad de h(n).
4. **Ejecución y trazas:** *Ejecutar experimento*; una sub-pestaña por algoritmo con figura, tabla de iteraciones, orden de búsqueda, ruta, resumen y condición de terminación.
5. **Comparación:** criterio prioritario, condiciones experimentales, tabla y gráficas comparativas y conclusión automática con veredicto sobre la hipótesis.

El botón **Reiniciar** de la barra lateral limpia todo para cargar otro archivo.

## Pruebas

```bash
python tests/probar_validacion.py   # clasificación y errores de todos los JSON
python tests/probar_algoritmos.py   # rutas, costos y "sin camino" de cada algoritmo (-v: trazas)
python tests/probar_reglas.py       # preguntas progresivas y reglas/experimentos (-v: detalle)
python tests/probar_app_flujo.py    # flujo completo sin interfaz + prueba de humo de app.py (-v: conclusiones)
```

`probar_app_flujo.py` guarda las figuras generadas en `tests/salida_figuras/` (útiles como evidencias para el reporte).

Reproducibilidad: Hill Climbing usa semilla 1 por defecto (con 3 reinicios encuentra la rama C→H del ejemplo 14); el genético usa semilla 0.

## Estructura

```
app.py                 Interfaz Streamlit (solo presentación)
core/
  validacion.py        Módulos 1-2: carga y análisis del JSON -> diccionario de hechos
  reglas.py            Módulos 3-4: preguntas dinámicas y reglas IF-THEN
  algoritmos.py        Módulo 5: algoritmos con tablas de traza
  visualizacion.py     Figuras de grafos, laberintos y convergencia
  comparacion.py       Módulo 6: métricas y conclusión automática
ejemplos_json/         Casos de prueba de la sección 10 (ver su README)
tests/                 Scripts de verificación
docs/manual.md         Enunciado del proyecto
```

## Formatos JSON aceptados

| Tipo | Ejemplo |
|---|---|
| Lista simple | `{"A": ["B", "C"], "B": ["A"], "C": ["A"]}` |
| Ponderado | `{"A": {"B": 2}, "B": {"A": 2}}` |
| Laberinto | `{"laberinto": [[0, 1], [0, 0]]}` (0 = libre, 1 = pared) |
| Heurístico | `{"grafo": {...}, "heuristica": {"A": 3, "B": 0}}` |
| Optimización | `{"tipo": "optimizacion", "dominio": {"min": 0, "max": 10, "paso": 1}, "valores_objetivo": [...]}` |
