<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>FA for 10 + (0 + 11)0*1</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Source+Code+Pro:wght@400;600;700&family=Bebas+Neue&display=swap');

  :root {
    --bg: #0a0c10;
    --panel: #10131a;
    --border: #1e2535;
    --gold: #f5c842;
    --cyan: #3dd6f5;
    --green: #4ade80;
    --red: #f87171;
    --muted: #4a5268;
    --text: #d4dae8;
    --state-bg: #151b28;
    --state-border: #2a3450;
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background: var(--bg);
    color: var(--text);
    font-family: 'Source Code Pro', monospace;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 36px 20px 60px;
  }

  /* ── Header ── */
  header {
    text-align: center;
    margin-bottom: 32px;
  }
  header .label {
    font-size: 0.7rem;
    letter-spacing: 4px;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 6px;
  }
  header h1 {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 2.4rem;
    letter-spacing: 3px;
    color: var(--gold);
    line-height: 1;
  }
  header .re {
    margin-top: 10px;
    font-size: 1.05rem;
    color: var(--cyan);
    letter-spacing: 2px;
    background: #0d1520;
    display: inline-block;
    padding: 5px 18px;
    border-radius: 4px;
    border: 1px solid #1e3048;
  }

  /* ── Card ── */
  .card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 32px 28px 28px;
    width: 100%;
    max-width: 900px;
    box-shadow: 0 0 80px rgba(61,214,245,0.04), 0 8px 40px rgba(0,0,0,0.7);
  }

  .section-title {
    font-size: 0.65rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 14px;
  }

  /* ── SVG Diagram ── */
  svg {
    width: 100%;
    height: auto;
    display: block;
    overflow: visible;
  }

  /* ── Transition Table ── */
  .table-wrap {
    margin-top: 32px;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.82rem;
  }
  th {
    background: #0d1520;
    color: var(--cyan);
    padding: 10px 16px;
    text-align: center;
    border: 1px solid #1e2d40;
    letter-spacing: 1px;
    font-weight: 600;
  }
  td {
    padding: 9px 16px;
    text-align: center;
    border: 1px solid #1a2030;
    color: var(--text);
  }
  tr:nth-child(even) td { background: #0e1118; }
  tr:nth-child(odd) td  { background: #111520; }
  td.state-col { color: var(--gold); font-weight: 600; }
  td.accept { color: var(--green); font-weight: 700; }
  td.dead   { color: var(--muted); }

  /* ── Legend ── */
  .legend {
    margin-top: 24px;
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    justify-content: center;
  }
  .leg {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.76rem;
    color: #6a7590;
  }
  .leg-circle {
    width: 20px; height: 20px; border-radius: 50%;
    border: 2px solid var(--cyan);
    background: var(--state-bg);
    flex-shrink: 0;
  }
  .leg-circle.accept-leg {
    border: 3px double var(--green);
    box-shadow: 0 0 8px rgba(74,222,128,0.3);
  }
  .leg-circle.start-leg {
    border-color: var(--gold);
    box-shadow: 0 0 8px rgba(245,200,66,0.25);
  }
  .leg-circle.dead-leg {
    border-color: var(--muted);
    background: #0a0c10;
  }

  /* ── Strings section ── */
  .strings {
    margin-top: 28px;
    padding: 16px 20px;
    background: #0c0f16;
    border: 1px solid #1a2030;
    border-radius: 8px;
    font-size: 0.8rem;
  }
  .strings .st-title { color: var(--cyan); margin-bottom: 10px; letter-spacing: 1px; }
  .strings .row { display: flex; gap: 10px; flex-wrap: wrap; }
  .chip {
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 1px;
  }
  .chip.yes { background: rgba(74,222,128,0.12); color: var(--green); border: 1px solid rgba(74,222,128,0.3); }
  .chip.no  { background: rgba(248,113,113,0.1);  color: var(--red);   border: 1px solid rgba(248,113,113,0.25); }
</style>
</head>
<body>

<header>
  <div class="label">Theory of Computation — Q7</div>
  <h1>Finite Automaton</h1>
  <div class="re">RE : 10 + (0 + 11) 0* 1</div>
</header>

<div class="card">

  <!-- ── DIAGRAM ── -->
  <div class="section-title">▸ State Transition Diagram</div>

  <!--
    States:
      q0  — start
      q1  — seen "1"  (on path for both "10" and "11...")
      q2  — seen "10" → ACCEPT (for branch "10")
      q3  — seen "11" (leading into (0+11)0*1 via "11" prefix)
      q4  — seen "0"  (leading into (0+11)0*1 via "0"  prefix)  also q3→read 1→q4
      q5  — ACCEPT: q4 read more 0*1  (final for (0+11)0*1 branch)
      qd  — dead state

    Transition table
    ─────────────────────────────────────────
    State │  0   │  1
    ──────┼───────┼──────
     q0   │  q4  │  q1
     q1   │  q2* │  q3
     q2*  │  qd  │  qd   (accept)
     q3   │  q4  │  qd
     q4   │  q4  │  q5*
     q5*  │  qd  │  qd   (accept)
     qd   │  qd  │  qd   (dead)
    ─────────────────────────────────────────

    Layout (approximate x,y centres):
      q0 = (80, 220)
      q1 = (230,120)
      q2 = (390,120)   accept
      q3 = (390, 50)
      q4 = (230,320)
      q5 = (390,320)   accept
      qd = (560,220)
  -->

  <svg viewBox="0 0 680 430" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <!-- Arrow marker — cyan -->
      <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
        <path d="M0,0 L0,6 L8,3 Z" fill="#3dd6f5"/>
      </marker>
      <!-- Arrow marker — gold (for start arrow) -->
      <marker id="arr-gold" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
        <path d="M0,0 L0,6 L8,3 Z" fill="#f5c842"/>
      </marker>
      <!-- Arrow marker — muted (dead) -->
      <marker id="arr-muted" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
        <path d="M0,0 L0,6 L8,3 Z" fill="#4a5268"/>
      </marker>
      <!-- glow filter -->
      <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
        <feGaussianBlur stdDeviation="3" result="blur"/>
        <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
      </filter>
      <filter id="glow-green" x="-40%" y="-40%" width="180%" height="180%">
        <feGaussianBlur stdDeviation="4" result="blur"/>
        <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
      </filter>
    </defs>

    <!-- ═══════════════════════════════════════
         EDGES  (drawn before nodes so nodes sit on top)
    ═══════════════════════════════════════ -->

    <!-- Start arrow → q0 -->
    <line x1="18" y1="220" x2="52" y2="220" stroke="#f5c842" stroke-width="1.8" marker-end="url(#arr-gold)"/>

    <!-- q0 --1--> q1  (up-right) -->
    <line x1="100" y1="210" x2="210" y2="135" stroke="#3dd6f5" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="140" y="163" fill="#f5c842" font-size="13" font-family="Source Code Pro" font-weight="700" text-anchor="middle">1</text>

    <!-- q0 --0--> q4  (down-right) -->
    <line x1="100" y1="230" x2="210" y2="312" stroke="#3dd6f5" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="140" y="285" fill="#f5c842" font-size="13" font-family="Source Code Pro" font-weight="700" text-anchor="middle">0</text>

    <!-- q1 --0--> q2 -->
    <line x1="258" y1="120" x2="358" y2="120" stroke="#3dd6f5" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="308" y="112" fill="#f5c842" font-size="13" font-family="Source Code Pro" font-weight="700" text-anchor="middle">0</text>

    <!-- q1 --1--> q3  (up) -->
    <line x1="244" y1="103" x2="368" y2="65" stroke="#3dd6f5" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="312" y="72" fill="#f5c842" font-size="13" font-family="Source Code Pro" font-weight="700" text-anchor="middle">1</text>

    <!-- q3 --0--> q4  (down-left curve) -->
    <path d="M375,70 Q330,170 250,305" fill="none" stroke="#3dd6f5" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="292" y="195" fill="#f5c842" font-size="13" font-family="Source Code Pro" font-weight="700" text-anchor="middle">0</text>

    <!-- q3 --1--> qd -->
    <path d="M408,52 Q520,52 548,200" fill="none" stroke="#4a5268" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arr-muted)"/>
    <text x="510" y="112" fill="#4a5268" font-size="12" font-family="Source Code Pro" text-anchor="middle">1</text>

    <!-- q4 --0--> q4  (self-loop) -->
    <path d="M222,295 C180,255 180,295 215,308" fill="none" stroke="#3dd6f5" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="175" y="278" fill="#f5c842" font-size="13" font-family="Source Code Pro" font-weight="700" text-anchor="middle">0</text>

    <!-- q4 --1--> q5 -->
    <line x1="258" y1="320" x2="358" y2="320" stroke="#3dd6f5" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="308" y="312" fill="#f5c842" font-size="13" font-family="Source Code Pro" font-weight="700" text-anchor="middle">1</text>

    <!-- q2 --0,1--> qd -->
    <line x1="418" y1="120" x2="542" y2="208" stroke="#4a5268" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arr-muted)"/>
    <text x="492" y="155" fill="#4a5268" font-size="11" font-family="Source Code Pro" text-anchor="middle">0,1</text>

    <!-- q5 --0,1--> qd -->
    <line x1="418" y1="320" x2="542" y2="232" stroke="#4a5268" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arr-muted)"/>
    <text x="497" y="295" fill="#4a5268" font-size="11" font-family="Source Code Pro" text-anchor="middle">0,1</text>

    <!-- qd self-loop -->
    <path d="M578,200 C630,180 640,240 580,240" fill="none" stroke="#4a5268" stroke-width="1.4" stroke-dasharray="5,3" marker-end="url(#arr-muted)"/>
    <text x="638" y="222" fill="#4a5268" font-size="11" font-family="Source Code Pro" text-anchor="middle">0,1</text>

    <!-- ═══════════════════════════════════════
         NODES
    ═══════════════════════════════════════ -->

    <!-- q0  start -->
    <circle cx="80" cy="220" r="28" fill="#131a28" stroke="#f5c842" stroke-width="2" filter="url(#glow)"/>
    <text x="80" y="225" fill="#f5c842" font-size="14" font-family="Source Code Pro" font-weight="700" text-anchor="middle">q₀</text>

    <!-- q1 -->
    <circle cx="234" cy="120" r="28" fill="#131a28" stroke="#3dd6f5" stroke-width="2"/>
    <text x="234" y="125" fill="#3dd6f5" font-size="14" font-family="Source Code Pro" font-weight="700" text-anchor="middle">q₁</text>

    <!-- q2  ACCEPT -->
    <circle cx="388" cy="120" r="28" fill="#0d1f18" stroke="#4ade80" stroke-width="2.5" filter="url(#glow-green)"/>
    <circle cx="388" cy="120" r="22" fill="none" stroke="#4ade80" stroke-width="1.2"/>
    <text x="388" y="125" fill="#4ade80" font-size="14" font-family="Source Code Pro" font-weight="700" text-anchor="middle">q₂</text>

    <!-- q3 -->
    <circle cx="388" cy="48" r="24" fill="#131a28" stroke="#3dd6f5" stroke-width="2"/>
    <text x="388" y="53" fill="#3dd6f5" font-size="14" font-family="Source Code Pro" font-weight="700" text-anchor="middle">q₃</text>

    <!-- q4 -->
    <circle cx="234" cy="320" r="28" fill="#131a28" stroke="#3dd6f5" stroke-width="2"/>
    <text x="234" y="325" fill="#3dd6f5" font-size="14" font-family="Source Code Pro" font-weight="700" text-anchor="middle">q₄</text>

    <!-- q5  ACCEPT -->
    <circle cx="388" cy="320" r="28" fill="#0d1f18" stroke="#4ade80" stroke-width="2.5" filter="url(#glow-green)"/>
    <circle cx="388" cy="320" r="22" fill="none" stroke="#4ade80" stroke-width="1.2"/>
    <text x="388" y="325" fill="#4ade80" font-size="14" font-family="Source Code Pro" font-weight="700" text-anchor="middle">q₅</text>

    <!-- qd  dead -->
    <circle cx="568" cy="220" r="26" fill="#0c0d10" stroke="#4a5268" stroke-width="1.8" stroke-dasharray="5,3"/>
    <text x="568" y="225" fill="#4a5268" font-size="14" font-family="Source Code Pro" font-weight="700" text-anchor="middle">qd</text>

    <!-- ACCEPT badges -->
    <text x="388" y="96" fill="#4ade80" font-size="9" font-family="Source Code Pro" text-anchor="middle" letter-spacing="1">ACCEPT</text>
    <text x="388" y="296" fill="#4ade80" font-size="9" font-family="Source Code Pro" text-anchor="middle" letter-spacing="1">ACCEPT</text>

    <!-- START badge -->
    <text x="80" y="196" fill="#f5c842" font-size="9" font-family="Source Code Pro" text-anchor="middle" letter-spacing="1">START</text>

  </svg>

  <!-- ── TRANSITION TABLE ── -->
  <div class="table-wrap">
    <div class="section-title">▸ Transition Table  δ(q, a)</div>
    <table>
      <thead>
        <tr>
          <th>State</th>
          <th>Input: 0</th>
          <th>Input: 1</th>
          <th>Role</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="state-col">→ q₀</td>
          <td>q₄</td>
          <td>q₁</td>
          <td>Start state</td>
        </tr>
        <tr>
          <td class="state-col">q₁</td>
          <td>q₂</td>
          <td>q₃</td>
          <td>Seen "1"</td>
        </tr>
        <tr>
          <td class="state-col">q₂</td>
          <td class="dead">qd</td>
          <td class="dead">qd</td>
          <td class="accept">★ Accept — "10"</td>
        </tr>
        <tr>
          <td class="state-col">q₃</td>
          <td>q₄</td>
          <td class="dead">qd</td>
          <td>Seen "11"</td>
        </tr>
        <tr>
          <td class="state-col">q₄</td>
          <td>q₄</td>
          <td>q₅</td>
          <td>Seen "0" or "11·0*" — loop on 0</td>
        </tr>
        <tr>
          <td class="state-col">q₅</td>
          <td class="dead">qd</td>
          <td class="dead">qd</td>
          <td class="accept">★ Accept — "(0+11)0*1"</td>
        </tr>
        <tr>
          <td class="dead">qd</td>
          <td class="dead">qd</td>
          <td class="dead">qd</td>
          <td class="dead">Dead / trap state</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- ── LEGEND ── -->
  <div class="legend">
    <div class="leg"><div class="leg-circle start-leg"></div> Start State (q₀)</div>
    <div class="leg"><div class="leg-circle accept-leg"></div> Accept State (q₂, q₅)</div>
    <div class="leg"><div class="leg-circle"></div> Non-accepting State</div>
    <div class="leg"><div class="leg-circle dead-leg"></div> Dead / Trap State (qd)</div>
  </div>

  <!-- ── ACCEPTED STRINGS ── -->
  <div class="strings">
    <div class="st-title">▸ Sample Strings</div>
    <div class="row">
      <span class="chip yes">10 ✓</span>
      <span class="chip yes">01 ✓</span>
      <span class="chip yes">001 ✓</span>
      <span class="chip yes">0001 ✓</span>
      <span class="chip yes">111 ✓</span>
      <span class="chip yes">1101 ✓</span>
      <span class="chip yes">11001 ✓</span>
      <span class="chip no">11 ✗</span>
      <span class="chip no">100 ✗</span>
      <span class="chip no">0 ✗</span>
      <span class="chip no">110 ✗</span>
    </div>
  </div>

</div>

</body>
</html>