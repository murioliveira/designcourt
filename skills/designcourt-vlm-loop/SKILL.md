---
name: designcourt-vlm-loop
description: "Executa loop de julgamento visual VLM para UI gerada, comparando render com benchmarks de alto padrão."
version: "1.0.0"
---

# DesignCourt VLM Visual Judge Loop

## Objetivo
Erradicar o "paradoxo do linter" (código estático 100% aprovado, mas render visual bruto, feio ou datado).

## Protocolo

1. **Captura headless determinística**:
   Renderizar a página em 1440x900 e 390x844 usando o Chrome/Edge headless local:
   `node -e 'import { captureArtifactScreenshot } from "./src/vlm/render.mjs"; captureArtifactScreenshot("page.html", "page.png");'`

2. **Crítica Visual via VLM (`vision_analyze`)**:
   Avaliar 5 dimensões com régua de produto de produção (Linear, Stripe, Datadog moderno):
   - **surface_hierarchy**: Separação tonal sutil vs linhas duras de 1px em todo lugar.
   - **typography_polish**: Proporção, respiro, ausência de labels grudados e truncamento.
   - **spatial_rhythm**: Densidade com respiro; zero títulos estruturais de wireframe expostos ao usuário.
   - **component_maturity**: Componentes polidos com microestados vs botões crus nativos.
   - **color_restraint**: Uso funcional e comedido de cores semânticas em superfícies escuras.

3. **Ciclo de Auto-Correção**:
   Se `overall_taste_score < 8.0` ou qualquer critério `< 7.0`:
   - Aplicar os fixes concretos apontados pelo VLM no HTML/CSS.
   - Re-capturar screenshot.
   - Re-avaliar até aprovação `SHIP`.
