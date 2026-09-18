// eval_v02/run_tests.mjs - Automated test harness for DesignCourt v0.2.0
// Hard rule: no em-dash or en-dash in this file or output.

import { readFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { plan } from '../src/contract/plan.mjs';
import { judgeHtml } from '../src/judge/judge.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const TEST_CASES = [
  {
    name: 'Teste 1: SaaS Dashboard (Dead Empty State & Numeros sem Tabular)',
    file: 'test1_saas_dashboard_empty_state.html',
    expectedTells: ['dead-empty-state', 'non-tabular-numbers'],
    expectedVerdict: 'pass_with_notes'
  },
  {
    name: 'Teste 2: B2B Landing (CTAs Concorrentes - Violacao Lei de Hick)',
    file: 'test2_b2b_landing_competing_ctas.html',
    expectedTells: ['competing-ctas'],
    expectedVerdict: 'fail'
  },
  {
    name: 'Teste 3: Pricing Grid (Parede de 4 Cards sem Ancora)',
    file: 'test3_pricing_wall_of_cards.html',
    expectedTells: ['cognitive-overload-wall'],
    expectedVerdict: 'fail'
  },
  {
    name: 'Teste 4: Card Component (Raio Nao Concentrico)',
    file: 'test4_card_concentric_radii.html',
    expectedTells: ['concentric-radii'],
    expectedVerdict: 'pass_with_notes'
  },
  {
    name: 'Teste 5: Pipeline Completo v0.2 (Conformidade Comportamental e Estetica)',
    file: 'test5_complete_v02_pipeline.html',
    expectedTells: [],
    expectedVerdict: 'clean'
  },
  {
    name: 'Teste 6: Court Design System Masterpiece (Linear/Stripe Craft, Inset Lights, Hairlines)',
    file: 'test6_design_system_masterpiece.html',
    expectedTells: [],
    expectedVerdict: 'clean'
  }
];

console.log('================================================================');
console.log('DESIGNCOURT v0.2.0 - BATERIA DE TESTES COMPORTAMENTAIS E DE CRAFT');
console.log('================================================================\n');

// 1. Planejamento de Contrato 2.0 com intencionalidade psicologica
console.log('--- ETAPA 1: Geracao de Contrato v2.0 com Intencao Comportamental ---');
const contract = plan({
  goal: 'Reduzir churn no faturamento automatizando conciliacao bancaria',
  audience: 'Founders e operadores financeiros de SaaS',
  success_metric: 'Primeira conciliacao concluida em menos de 2 minutos'
}, { mode: 'operate', version: '2.0' });

console.log('Modo Inferido:', contract.mode);
console.log('Objetivo Psicologico:', contract.behavioral_intent.psychological_goal);
console.log('Caminho do Primeiro Valor (First Value):', contract.behavioral_intent.first_value_path);
console.log('Acao Primaria Unica:', contract.behavioral_intent.primary_action);
console.log('Orcamento Cognitivo:', contract.behavioral_intent.cognitive_budget, '/ 5\n');

// 2. Execucoes de Auditoria nos 5 Casos de Teste
console.log('--- ETAPA 2: Execucoes de Julgamento Deterministo-Comportamental ---');
let allPassed = true;

for (let i = 0; i < TEST_CASES.length; i++) {
  const tc = TEST_CASES[i];
  const fullPath = resolve(__dirname, tc.file);
  const html = readFileSync(fullPath, 'utf8');

  const verdict = judgeHtml({ html, file: tc.file });
  const detectedTells = verdict.findings.map(f => f.tell_id);

  console.log(`[EXECUCAO ${i + 1}/${TEST_CASES.length}] ${tc.name}`);
  console.log(`  Arquivo: ${tc.file}`);
  console.log(`  Veredito: ${verdict.verdict.toUpperCase()}`);
  console.log(`  Slop Index: ${verdict.score.slop_index} | Falhas Comportamentais: ${verdict.score.behavioral_flaws}`);
  
  if (verdict.findings.length > 0) {
    console.log('  Achados:');
    for (const f of verdict.findings) {
      console.log(`    - [${f.severity.toUpperCase()}] ${f.check_id} (${f.tell_id}): ${f.title}`);
      console.log(`      Por que: ${f.why}`);
      console.log(`      Fix: ${f.fix}`);
    }
  } else {
    console.log('  Achados: Nenhum! 100% limpo e alinhado aos principios de craft.');
  }

  // Validacao de expectativas
  let tcOk = true;
  for (const exp of tc.expectedTells) {
    if (!detectedTells.includes(exp)) {
      console.error(`  [ERRO] Tell esperado ausente: ${exp}`);
      tcOk = false;
    }
  }
  if (verdict.verdict !== tc.expectedVerdict) {
    console.error(`  [ERRO] Veredito divergente. Esperado: ${tc.expectedVerdict}, obtido: ${verdict.verdict}`);
    tcOk = false;
  }

  if (tcOk) {
    console.log('  Resultado: SUCESSO (Detectado conforme especificacao)\n');
  } else {
    console.log('  Resultado: FALHA DE AVALIACAO\n');
    allPassed = false;
  }
}

console.log('================================================================');
if (allPassed) {
  console.log(`STATUS GERAL: ${TEST_CASES.length}/${TEST_CASES.length} EXECUCOES VALIDADAS COM SUCESSO NO v0.3 / v0.4 (CDS)`);
} else {
  console.log('STATUS GERAL: HOUVE FALHAS NA BATERIA');
  process.exit(1);
}
console.log('================================================================');
