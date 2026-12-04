# CLAUDE.md

Proyecto escolar: sistema experto (IA simbólica) que carga problemas en JSON (grafos, laberintos, optimización), los valida, hace preguntas dinámicas, recomienda algoritmos con reglas IF–THEN, los ejecuta con trazas y compara resultados. El enunciado completo está en `docs/manual.md`. Plazo muy corto: priorizar que funcione sobre que sea perfecto.

Stack: Python 3.12 + Streamlit + pandas + networkx + matplotlib. Textos, nombres de variables y mensajes en español.

## Arquitectura

La lógica está separada de la interfaz: `core/` no importa Streamlit; `app.py` solo muestra y pide datos.

- `core/validacion.py` — `cargar_json(texto) -> (datos, error)` nunca lanza excepción. `analizar(datos) -> hechos` (dict) con `tipo` (`lista_simple` | `ponderado` | `laberinto` | `heuristico` | `optimizacion`), `valido`, `errores`, `advertencias` y propiedades (`es_reciproco`, `tiene_ciclos`, `es_conexo`, `es_arbol`, `raiz`, `costos_no_negativos`, `tiene_heuristica`, ...). `hechos["grafo"]` es el grafo normalizado `{nodo: {vecino: costo}}` (lista simple => costo 1; laberinto => nodos `"fila,col"`, 4 movimientos). Los demás módulos deben trabajar sobre ese formato.
- `core/reglas.py` — preguntas dinámicas + motor IF–THEN (pendiente).
- `core/algoritmos.py` — BFS, DFS, UCS, Greedy, A\*, Hill Climbing, genético; cada uno devuelve traza (lista de dicts → DataFrame) y resultado (pendiente).
- `core/visualizacion.py` — figuras networkx/matplotlib (pendiente).
- `core/comparacion.py` — métricas y conclusión automática (pendiente).

## Comandos

- App: `streamlit run app.py`
- Pruebas de validación: `python tests/probar_validacion.py` (debe terminar en "N/N casos OK"). Al agregar un ejemplo a `ejemplos_json/`, agregar su resultado esperado en `ESPERADO` y una fila en `ejemplos_json/README.md`.
