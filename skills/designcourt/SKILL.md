---
name: designcourt
description: "Universal design decision arbitrator and visual craft engine for AI coding agents. Includes the Court Design System (CDS) with physical tokens, aesthetic flavors, and micro-craft component primitives. Operates at Start, Middle, and End to eliminate the 'normal' and produce world-class UI."
version: "0.4.0"
author: "DesignCourt Team"
metadata:
  framework: "agnostic"
  stage: "start-middle-end"
  replaces: ["refero", "mobbin", "impeccable", "heroui-pro-design-taste", "rams-ai"]
---

# DesignCourt v0.4.0 — The Universal Design Arbitrator & Court Design System (CDS)

DesignCourt transforms AI coding agents from blind code generators into intentional design architects. It operates across the entire generation lifecycle: **Start (Intent & Blueprints)**, **Middle (Craft & Court Design System)**, and **End (Visual Arbitration & Self-Healing)**.

---

## 1. INÍCIO: O Arquiteto de Decisão (Decision Architecture)

Antes de gerar a primeira linha de código, o agente não alucina nem depende de screenshots externas passivas. Ele estabelece o **Contrato de Intenção** e seleciona o **Blueprint Estrutural**.

### 1.1 Contrato de Intenção Comportamental

Defina 3 variáveis mandatórias no plano mental:

1. **Âncora Primária de Atenção (Visual Gravity Center):**
   - Qual elemento deve capturar a visão do usuário nos primeiros 200ms? (Ex: métrica de liquidez, formulário de conversão, terminal interativo).
   - Não pode haver duas âncoras primárias no mesmo campo visual.

2. **Orçamento Cognitivo & Modo de Superfície:**
   - `Persuade` (Landing / Marketing): Baixa densidade, respiro amplo (`gap-8` a `gap-16`), contraste focado na ação de conversão, prova técnica proeminente.
   - `Operate` (Dashboard / Fintech / DevTools): Alta densidade (`gap-3` a `gap-4`), tipografia compacta, números tabulares, dados escaneáveis, layout master-detail.
   - `Read` (Documentação / Editorial): Largura máxima de linha de 65ch (`max-w-prose`), ritmo vertical estrito, subtítulos informativos.
   - `Experience` (App / Spatial): Foco imersivo, transições contidas, feedback tátil em micro-interações.

3. **Caminho do Primeiro Valor (First-Value Path):**
   - Elimine o "Design da Esperança" (telas e dashboards vazios esperando dados).
   - Toda área vazia deve conter: (a) estado de pré-visualização, (b) 1 botão com ação direta para gerar o primeiro dado, ou (c) fluxo de onboarding acelerado.

### 1.2 Blueprints Canônicos

* `split-hero-proof`: 60% esquerda (Headline com tracking negativo, proposta única, CTA primário) + 40% direita (Terminal interativo, preview funcional de UI ou métrica real).
* `metrics-ledger-strip`: Grid de 3 ou 4 cards métricos: valor grande no topo, sparkline oposto à label, 1 card destacado como âncora principal. Números em `tabular-nums`.
* `decision-ladder`: Tabela ou cards de precificação com quebra intencional de simetria: plano recomendado 10-15% mais alto, com borda sutil de destaque e badge de validação.
* `master-detail-workspace`: Sidebar persistente à esquerda (240-280px) com navegação semântica + Header contextual + Área de trabalho com tabela densa e painel lateral de inspeção.

---

## 2. COURT DESIGN SYSTEM (CDS): OS 3 EIXOS DE CRAFT TANGÍVEL

Para arrancar o agente da mediocridade estatística ("o normal"), o CDS fornece tokens físicos, arquétipos de estilo fechados e primitivas anatômicas com micro-craft.

### EIXO 1: Tokens Físicos Opinados (The Hairline & Surface Physics)

Cole este bloco `:root` como fundação inegociável em interfaces modernas:

```css
:root {
  /* 1. Superfícies de Profundidade Abissal (Sem #000000 puro) */
  --surface-canvas: #090b0e;
  --surface-base: #11141a;
  --surface-raised: #181d26;
  --surface-overlay: #202632;
  --surface-hover: #262e3d;

  /* 2. Micro-Física das Bordas (The Hairline System) */
  --border-hairline: 1px solid rgba(255, 255, 255, 0.07);
  --border-subtle: 1px solid rgba(255, 255, 255, 0.12);
  --border-active: 1px solid rgba(255, 255, 255, 0.24);
  --border-focus: 1px solid rgba(56, 189, 248, 0.5);

  /* 3. Luz Superior e Sombras Multi-Camadas (Sem Slop Shadows) */
  --shadow-card: inset 0 1px 0 0 rgba(255, 255, 255, 0.08), 0 1px 2px 0 rgba(0, 0, 0, 0.4), 0 12px 32px -4px rgba(0, 0, 0, 0.3);
  --shadow-btn: inset 0 1px 0 0 rgba(255, 255, 255, 0.2), 0 1px 2px 0 rgba(0, 0, 0, 0.4);
  --shadow-dropdown: inset 0 1px 0 0 rgba(255, 255, 255, 0.1), 0 8px 24px -2px rgba(0, 0, 0, 0.5);

  /* 4. Tipografia de Alta Densidade e Contraste */
  --text-primary: #f8fafc;
  --text-secondary: #94a3b8;
  --text-tertiary: #64748b;
  --text-inverse: #ffffff;

  /* 5. Acento Único e Estados Semânticos com Glow Suave */
  --accent: #0284c7;
  --accent-hover: #0369a1;
  --accent-glow: rgba(2, 132, 199, 0.25);
  --status-emerald-bg: rgba(16, 185, 129, 0.12);
  --status-emerald-text: #34d399;
  --status-emerald-ring: rgba(52, 211, 153, 0.25);

  /* 6. Geometria e Ritmo */
  --radius-outer: 12px;
  --radius-inner: 6px;
  --font-mono-tabular: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}
```

### EIXO 2: Sabores de Design (Design Flavors)

O agente deve escolher expressamente 1 sabor estético antes de desenhar:

1. **`flavor: linear-craft` (Engenharia de Precisão Dark):**
   - Micro-alturas estritas: botões compactos (`h-8` de 32px), tags de 20px.
   - Inset top-light de 1px em todos os cards e modais (`inset 0 1px 0 rgba(255,255,255,0.08)`).
   - Textos ultra-nítidos: tracking `-0.015em` em corpo, `-0.03em` em display.

2. **`flavor: stripe-tactile` (Fintech Tangível & Luz Volumétrica):**
   - Botões físicos táteis com gradiente 180deg e sensação de botão físico pressionável.
   - Linhas de divisória sutilmente destacadas e contrastes elegantes.
   - Sombras compostas difusas com raio de 24px e difusão limpa.

3. **`flavor: mercury-editorial` (Tipografia Imponente & Arquitetura Espacial):**
   - Títulos imponentes com proporções generosas e espaçamento escultural.
   - Grids com linhas de corte explícitas de 1px.
   - Números tabulares majestosos para grandes transações financeiras.

### EIXO 3: Primitivas Anatômicas com Micro-Craft

O agente nunca monta componentes com CSS cru e ingênuo. Ele usa a anatomia sênior do CDS:

#### 1. Botão Primário Tátil (O Botão "Stripe/Linear Tier"):
```css
.cds-btn-primary {
  height: 34px;
  padding: 0 14px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  border-radius: var(--radius-inner);
  border: 1px solid rgba(255, 255, 255, 0.15);
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.12) 0%, rgba(255, 255, 255, 0) 100%), var(--accent);
  color: var(--text-inverse);
  font-size: 13px;
  font-weight: 500;
  box-shadow: var(--shadow-btn);
  text-shadow: 0 1px 1px rgba(0, 0, 0, 0.35);
  cursor: pointer;
  transition: filter 0.12s ease, transform 0.08s ease;
  user-select: none;
}
.cds-btn-primary:hover {
  filter: brightness(1.08);
}
.cds-btn-primary:active {
  transform: translateY(0.5px);
  box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.4);
}
```

#### 2. Card com Luz Ambiente Superior:
```css
.cds-card {
  background-color: var(--surface-base);
  border: var(--border-hairline);
  border-radius: var(--radius-outer);
  padding: 20px;
  box-shadow: var(--shadow-card);
  position: relative;
}
.cds-card.is-featured {
  background-color: var(--surface-raised);
  border: var(--border-subtle);
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.16), 0 0 0 1px rgba(2, 132, 199, 0.4), 0 16px 40px -8px rgba(0, 0, 0, 0.5);
}
```

#### 3. Status Pill com Anel Volumétrico (Soft Ring):
```css
.cds-status-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3px 8px;
  border-radius: 9999px;
  background-color: var(--status-emerald-bg);
  color: var(--status-emerald-text);
  border: 1px solid var(--status-emerald-ring);
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.02em;
}
.cds-status-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background-color: var(--status-emerald-text);
  box-shadow: 0 0 8px var(--status-emerald-text);
}
```

---

## 3. FIM: Micro-Craft Enforcer & Self-Healing

Após gerar o código, audite se os 5 mandamentos invisíveis foram cumpridos:

1. **Inset Top Light Presente:** Todo card ou botão elevado tem sua linha de luz de 1px no topo?
2. **Text Smoothing Ativo:** `-webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale;` declarados no `body`?
3. **Tracking Calibrado:** Títulos têm tracking levemente negativo (`-0.02em` a `-0.03em`) para evitar letras esparsas de IA?
4. **Alinhamento Tabular Rígido:** Moedas, horas e métricas têm `font-variant-numeric: tabular-nums`?
5. **Radiação Concêntrica Perfeita:** Elemento interno tem raio $R_{int} = R_{ext} - Padding$?

Se faltar qualquer item, injete o patch corretivo e finalize.
