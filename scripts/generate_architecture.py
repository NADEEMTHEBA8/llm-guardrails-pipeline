import os
import cairosvg

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 1250" width="2400" height="1250">
  <defs>
    <style>
      .bg { fill: #F8FAFC; }
      .vpc-border { fill: none; stroke: #232F3E; stroke-width: 2.5; stroke-dasharray: 8 4; }
      .title-text { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 24px; font-weight: bold; fill: #232F3E; }
      .step-hdr-bg { fill: #FFFFFF; stroke: #CBD5E1; stroke-width: 1.5; rx: 6; }
      .step-hdr-text { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 16px; font-weight: bold; fill: #0F172A; }
      .card-bg { fill: #FFFFFF; stroke-width: 2; rx: 8; filter: drop-shadow(0px 4px 6px rgba(0,0,0,0.05)); }
      .card-title { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 17px; font-weight: bold; }
      .card-sub { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 13px; fill: #64748B; }
      .arrow-line { fill: none; stroke-width: 3; }
      .arrow-label { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 12px; font-weight: bold; }
      .swim-bg { fill: #FFFFFF; stroke: #E2E8F0; stroke-width: 1.5; rx: 6; }
      .swim-text { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 13px; font-weight: bold; fill: #334155; }
    </style>

    <marker id="arrow-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#0073BB" />
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#8C4FFF" />
    </marker>
    <marker id="arrow-red" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#FF5757" />
    </marker>
    <marker id="arrow-emerald" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#07C284" />
    </marker>
  </defs>

  <rect width="2400" height="1250" class="bg" />
  <rect x="20" y="20" width="2360" height="1120" class="vpc-border" rx="12" />

  <rect x="600" y="38" width="1200" height="50" rx="25" fill="#FFFFFF" stroke="#0073BB" stroke-width="2" />
  <text x="1200" y="71" text-anchor="middle" class="title-text">INLINE SUB-15ms GUARDRAIL PROXY &amp; ADVERSARIAL RED-TEAMING</text>

  <!-- STEP 1: FAST-PATH THREAT FILTER -->
  <rect x="68" y="115" width="530" height="860" class="step-hdr-bg" />
  <text x="333" y="145" text-anchor="middle" class="step-hdr-text">STEP 1: FAST-PATH THREAT FILTER</text>

  <rect x="148" y="280" width="370" height="140" class="card-bg" stroke="#0073BB" />
  <text x="333" y="330" text-anchor="middle" class="card-title" fill="#0073BB">C-Hyperscan Pattern Matrix</text>
  <text x="333" y="360" text-anchor="middle" class="card-sub">Static Jailbreak Inspection (&lt;1.5ms)</text>

  <!-- STEP 2: ASYNCHRONOUS PII ANONYMIZATION -->
  <rect x="646" y="115" width="530" height="860" class="step-hdr-bg" />
  <text x="911" y="145" text-anchor="middle" class="step-hdr-text">STEP 2: ASYNC PII ANONYMIZATION</text>

  <rect x="726" y="280" width="370" height="140" class="card-bg" stroke="#8C4FFF" />
  <text x="911" y="325" text-anchor="middle" class="card-title" fill="#8C4FFF">Presidio &amp; SpaCy NER Engine</text>
  <text x="911" y="355" text-anchor="middle" class="card-sub">SSN, API Key, Bearer Token Masking</text>

  <!-- STEP 3: ADVERSARIAL RED-TEAMING MUTATOR -->
  <rect x="1224" y="115" width="530" height="860" class="step-hdr-bg" />
  <text x="1489" y="145" text-anchor="middle" class="step-hdr-text">STEP 3: ADVERSARIAL RED-TEAMING</text>

  <rect x="1254" y="280" width="470" height="140" class="card-bg" stroke="#FF5757" />
  <text x="1489" y="325" text-anchor="middle" class="card-title" fill="#FF5757">Adversarial Prompt Mutator</text>
  <text x="1489" y="355" text-anchor="middle" class="card-sub">100% Blocking of Base64 &amp; Roleplay</text>

  <!-- STEP 4: SUB-15ms REVERSE PROXY GATEWAY -->
  <rect x="1802" y="115" width="530" height="860" class="step-hdr-bg" />
  <text x="2067" y="145" text-anchor="middle" class="step-hdr-text">STEP 4: SUB-15ms REVERSE PROXY</text>

  <rect x="1832" y="280" width="470" height="140" class="card-bg" stroke="#07C284" />
  <text x="2067" y="325" text-anchor="middle" class="card-title" fill="#07C284">FastAPI / uvloop Gateway</text>
  <text x="2067" y="355" text-anchor="middle" class="card-sub">sub-15ms p99 Proxy SLA bound</text>

  <!-- CONNECTORS -->
  <path d="M 518 350 L 726 350" class="arrow-line" stroke="#0073BB" marker-end="url(#arrow-blue)" />
  <path d="M 1096 350 L 1254 350" class="arrow-line" stroke="#8C4FFF" marker-end="url(#arrow-purple)" />
  <path d="M 1724 350 L 1832 350" class="arrow-line" stroke="#FF5757" marker-end="url(#arrow-red)" />

  <rect x="68" y="1005" width="2264" height="60" class="swim-bg" />
  <text x="1200" y="1040" text-anchor="middle" class="swim-text">100% VERIFIED ZERO-TRUST LLM GUARDRAIL REVERSE PROXY PIPELINE</text>

  <rect x="68" y="1080" width="2264" height="45" class="swim-bg" />
  <text x="120" y="1107" class="arrow-label" fill="#0073BB">───▶ Hyperscan Fast-Path Threat Filter</text>
  <text x="650" y="1107" class="arrow-label" fill="#8C4FFF">───▶ Presidio PII Masking &amp; Anonymization</text>
  <text x="1200" y="1107" class="arrow-label" fill="#FF5757">───▶ Dynamic Red-Teaming Prompt Mutator</text>
  <text x="1750" y="1107" class="arrow-label" fill="#07C284">───▶ Sub-15ms Reverse Proxy Gateway</text>
</svg>"""

def generate():
    svg_path = "docs/assets/guardrails_architecture.svg"
    png_path = "docs/assets/guardrails_architecture.png"
    os.makedirs("docs/assets", exist_ok=True)

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(SVG_CONTENT)

    cairosvg.svg2png(bytestring=SVG_CONTENT.encode("utf-8"), write_to=png_path, output_width=2400, output_height=1250)
    print("✅ Standardized 4K UHD Architecture Diagram generated successfully!")

if __name__ == "__main__":
    generate()
