---
name: designcourt
description: "Universal design decision arbitrator and visual craft engine for AI coding agents. Operates at Start (Intent & Blueprints), Middle (Craft & Surface Physics), and End (Visual Gate & Self-Healing Patch). Replaces Refero, Mobbin, Impeccable, HeroUI Pro, and Rams.ai."
version: "0.3.0"
author: "DesignCourt Team"
metadata:
  framework: "agnostic"
  stage: "start-middle-end"
  replaces: ["refero", "mobbin", "impeccable", "heroui-pro-design-taste", "rams-ai"]
---

# DesignCourt v0.3.0 — The Universal Design Arbitrator

DesignCourt transforms AI coding agents from blind code generators into intentional design architects. It operates across the entire generation lifecycle: **Start (Intent & Blueprints)**, **Middle (Craft & Surface Physics)**, and **End (Visual Arbitration & Self-Healing)**.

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

### 1.2 Blueprints Canônicos (Zero Alucinação Estrutural)

| Blueprint | Estrutura Canônica | Quando Usar |
|---|---|---|
| `split-hero-proof` | 60% esquerda (Headline com tracking negativo, proposta única, CTA primário) + 40% direita (Terminal interativo, preview funcional de UI ou métrica real). | Homepages, DevTools, B2B SaaS. |
| `metrics-ledger-strip` | Grid de 3 ou 4 cards métricos: valor grande no topo, sparkline/gráfico oposto à label, 1 card destacado como âncora principal. Números sempre em `tabular-nums`. | Visão geral de dashboards, tesouraria, analytics. |
| `decision-ladder` | Tabela ou cards de precificação com quebra intencional de simetria: plano recomendado 10-15% mais alto, com borda sutil de destaque e badge de validação. | Planos, tiers, seletores de modo. |
| `master-detail-workspace` | Sidebar persistente à esquerda (240-280px) com navegação semântica + Header contextual + Área de trabalho com tabela/grid denso e painel lateral de inspeção. | Painéis operacionais, CRMs, consoles de infraestrutura. |

### 1.3 Física das Superfícies & Cores

* **Elevação por Camadas Neutras (Não use preto puro `#000000`):**
  - Fundo base: `#090d12` ou `#0b0f17` (profundidade ardósia).
  - Superfície primária (cards, sidebar): `#0f1520` ou `#121927`.
  - Superfície elevada (dropdowns, modais): `#172030`.
* **Micro-Bordas de 1px (Subtle Border Physics):**
  - Dark mode: `border: 1px solid rgba(255, 255, 255, 0.07)`.
  - Light mode: `border: 1px solid rgba(0, 0, 0, 0.08)`.
  - Destaque ativo: `border: 1px solid rgba(56, 189, 248, 0.4)`.
* **Uma Única Família de Destaque (Single Accent Rule):**
  - Escolha 1 cor de acento (ex: azul safira ou ciano).
  - Cores semânticas de status (verde sucesso, vermelho erro, âmbar alerta) são **indicadores de estado**, usados apenas em badges e pontos de status com opacidade suave (`bg-emerald-500/10 text-emerald-400`).

---

## 2. MEIO: O Construtor de Craft (Craft Execution)

Durante a escrita do código, o agente aplica regras de acabamento que eliminam a impressão de "gerado por IA".

### 2.1 Geometria Concêntrica dos Raios (Concentric Radii)

Em qualquer elemento filho aninhado dentro de um container com padding:
$$R_{exterior} = R_{interior} + Padding$$
* Exemplo correto: Card com `border-radius: 16px`, `padding: 12px` → Imagem/Badge interna deve ter `border-radius: 4px`.
* Erro fatal: Container externo com raio menor ou igual ao elemento interno (cria cantos deformados).

### 2.2 Hierarquia Estrita de Botões & Ações

* **1 Único CTA Primário por Seção:**
  - Botão preenchido sólido (`btn-primary`): Reservado para a ação de maior valor da página.
  - Ações secundárias: Sempre `variant="outline"`, `variant="ghost"` ou texto com ícone sutil.
  - Ações destrutivas: Fundo suave com texto vermelho (`bg-rose-500/10 text-rose-400`), nunca competindo com o botão primário.
  - Rota de fuga: Todo fluxo modal ou cartão de ação deve ter botão claro de Cancelar/Fechar.

### 2.3 Tipografia e Números Tabulares

* **Números e Finanças:**
  - Sempre aplique `font-variant-numeric: tabular-nums` em moedas, contadores, timestamps, tabelas e IDs. Evita que os dígitos tremam em atualizações ou desalinho em colunas.
* **Alinhamento Óptico:**
  - Números de destaque (hero numbers) devem alinhar visualmente com textos menores adjacentes usando `line-height: 1` e ajuste fino.
* **Hierarquia Textual:**
  - Títulos curtos em Title Case ou Sentence case. Nunca ALL CAPS gritante.
  - Textos de apoio limitados a 2-3 linhas no máximo.

### 2.4 Respiro e Gestão de Containers

* **Propriedade do Espaçamento:**
  - O container pai é quem detém o padding (`p-4`, `p-6`). Elementos filhos não adicionam padding externo redundante.
  - Grid de 4px / 8px uniforme: `gap-2` (8px), `gap-4` (16px), `gap-6` (24px), `gap-8` (32px).
* **Elementos Inline Contidos:**
  - Badges, chips e tags nunca devem ocupar 100% da largura do pai; devem abraçar seu conteúdo (`w-fit` ou `inline-flex`).

---

## 3. FIM: O Árbitro Visual & Motor de Self-Healing (Visual Gate & Patch Engine)

Após gerar o código, o agente não finaliza antes de executar o **Protocolo de Auto-Auditoria Visual**.

### 3.1 Protocolo de Percepção Humana (Os 3 Testes)

1. **O Teste do Borrão (Squint Test):**
   - Ao semicerrar os olhos ou desfocar a tela: A hierarquia sobrevive? O botão primário e o dado mais importante continuam evidentes, ou a página virou um mosaico homogêneo de caixas cinzas?
2. **O Teste da Lei de Hick (Zero Competição):**
   - Existem dois botões com cores saturadas gritando na mesma tela? Se sim, rebaixe um para secundário imediatamente.
3. **O Teste da Veracidade dos Dados:**
   - A interface tem nomes reais e verossímeis de contexto, ou foi preenchida com preguiça ("Acme Corp", "John Doe", gráficos de linha reta)?

### 3.2 Motor de Self-Healing (Patches Diretos)

Se uma falha for detectada, **aplique o patch prescritivo imediatamente** em vez de simplificar a interface para um esqueleto feio:

* **Falha: Competição de CTAs (DC-501)**
  * *Patch:* Mantenha o botão de maior valor como `btn-primary` (sólido). Altere o segundo para `btn-secondary` (`background: transparent; border: 1px solid var(--border)`).
* **Falha: Empty State Morto (DC-502)**
  * *Patch:* Adicione ao centro do container vazio um ícone ilustrativo suave de 32px, um título descritivo do benefício e um botão direto de ação: `<button class="btn btn-primary">Criar primeiro registro</button>`.
* **Falha: Raio Não-Concêntrico (DC-503)**
  * *Patch:* Calcule `inner_radius = Math.max(0, outer_radius - padding)`. Aplique `border-radius: inner_radius` no elemento interno.
* **Falha: Números sem Alinhamento Tabular (DC-504)**
  * *Patch:* Injete no seletor da métrica ou tabela: `font-variant-numeric: tabular-nums; font-feature-settings: "tnum";`.
* **Falha: Parede de Cards Monótona (DC-505)**
  * *Patch:* Destaque o card central/recomendado com `border-color: var(--accent)`, um badge de "Mais Popular" no topo e elevação ligeiramente superior (`translate-y: -4px`).

---

## 4. MCP Tools Integradas (Opcional quando operando como servidor)

* `designcourt_blueprint`: Fornece a estrutura semântica HTML/CSS para qualquer um dos 4 blueprints canônicos.
* `designcourt_arbitrate`: Avalia o código gerado frente aos 3 testes de percepção humana e devolve o patch de autocorreção.
* `designcourt_self_heal`: Recebe o código imperfeito e retorna o diff corrigido com acabamento de alto padrão.
