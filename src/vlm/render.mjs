import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const CHROME_PATHS = [
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Microsoft/Edge/Application/msedge.exe'
];

export function findBrowserBinary() {
  for (const p of CHROME_PATHS) {
    if (existsSync(p)) return p;
  }
  return null;
}

export function captureArtifactScreenshot(htmlPath, outPngPath, options = {}) {
  const browser = findBrowserBinary();
  if (!browser) {
    throw new Error('No headless browser found (Chrome or Edge required)');
  }

  const width = options.width || 1440;
  const height = options.height || 900;
  const absHtml = resolve(htmlPath);
  const absOut = resolve(outPngPath);

  mkdirSync(dirname(absOut), { recursive: true });

  const fileUrl = 'file:///' + absHtml.replace(/\\/g, '/');

  execFileSync(browser, [
    '--headless',
    '--disable-gpu',
    '--hide-scrollbars',
    `--window-size=${width},${height}`,
    `--screenshot=${absOut}`,
    fileUrl
  ], { stdio: 'pipe' });

  return absOut;
}

export const VLM_EVAL_PROMPT = `
You are a Staff Product Designer and Design Critic.
Analyze this rendered web interface screenshot with extreme scrutiny.

Score the artifact from 1 to 10 on each criterion:
1. surface_hierarchy: (Are layers defined by subtle tonal shifts rather than harsh borders or flat soup?)
2. typography_polish: (Is there purposeful type scale, optical alignment, no truncated labels, no glued text?)
3. spatial_rhythm: (Balanced margins/padding, no wireframe labels exposed, no cramped data?)
4. component_maturity: (Do inputs, buttons, tables look like a shipping professional product, or a raw prototype?)
5. color_restraint: (Semantic, calm, high-contrast, accessible dark/light mode, no gratuitous accents?)

Output strict JSON:
{
  "scores": {
    "surface_hierarchy": 8,
    "typography_polish": 7,
    "spatial_rhythm": 8,
    "component_maturity": 7,
    "color_restraint": 9
  },
  "overall_taste_score": 7.8,
  "verdict": "SHIP" | "REVISE" | "REJECT",
  "critical_flaws": ["specific flaw 1", "specific flaw 2"],
  "concrete_fixes": ["exact CSS/HTML fix 1", "exact CSS/HTML fix 2"]
}
`;
