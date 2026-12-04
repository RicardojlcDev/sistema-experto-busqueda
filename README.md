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

## Pruebas de validación

```bash
python tests/probar_validacion.py
```

Corre la validación sobre todos los ejemplos y sobre casos inválidos extra, e imprime los hechos detectados y si cada caso coincide con lo esperado.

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
