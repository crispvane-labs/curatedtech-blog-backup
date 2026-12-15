---
title: "Lexiweft Universal (v0.1.0): Local-First Adaptive Web Reader and Offline Snippet Studio"
published: "2026-12-15T05:11:07.612+11:00"
updated: "2026-12-15T05:11:07.612+11:00"
url: "https://www.curatedtech.au/2026/12/lexiweft-universal-v010-local-first.html"
labels: ["AI Workflows", "Browser Extensions", "Developer Tools", "GitHub Enterprise", "Product Features", "Productivity"]
---
<p><strong>Author:</strong> Jianfa Tsai | <strong>Version:</strong> 0.1.0 | <strong>License:</strong> MIT</p>
<hr/>
<h2>Adapt Dense Web Pages to Your Reading Profile</h2>
<p>Lexiweft Universal (<code>lexiweft-universal</code> v0.1.0) is an independent, local-first cross-platform browser extension and offline-first Progressive Web App (<strong>Lexiweft Studio</strong>) hosted under the <code>crispvane-labs</code> GitHub Enterprise organization. It adapts dense academic, technical, or multi-language webpage text in place to match your natural-language <strong>Reader Profile</strong>—covering reading level, language, profession, academic qualifications, and background—along with Gemini-style <strong>Custom Instructions</strong>.</p>
<hr/>
<h2>1-Click Page Adaptation and Instant RAM Restore</h2>
<p>With a single click or keyboard shortcut (<code>Alt+Shift+L</code> to adapt, <code>Alt+Shift+O</code> to restore), Lexiweft Universal converts readable article prose directly on the page while keeping links, inline citations, mathematical equations, code blocks, AdSense/Google Ads, and YouTube players untouched. Because original DOM nodes are held in transient RAM, you can toggle back to the original page instantaneously without reloading.</p>
<hr/>
<h2>Convenient Power Controls and Least-Privilege Site Rules</h2>
<p>A clean Shadow DOM floating bar provides quick access to <code>Show Original</code>, <code>Save Snippet</code>, <code>Pause Site</code>, and <code>Turn Off</code>, paired with a 1-click Master Switch in the extension popup. Site execution follows a strict precedence hierarchy (<code>Hard Safety Block &gt; Master Off &gt; User Blacklist &gt; User Whitelist &gt; Manual Click</code>), and optional auto-run on whitelisted origins uses least-privilege per-origin permissions.</p>
<hr/>
<h2>Hybrid Free-First AI Engine (On-Device First)</h2>
<p>Lexiweft Universal prioritises <strong>On-Device Gemini Nano</strong> (<code>LanguageModel</code> / <code>Rewriter</code>) whenever available in the browser so text adaptation stays completely local. When on-device models are unavailable, it falls back—only after explicit Prominent Disclosure consent—to your own free Google AI Studio key across an ordered free Gemini and Gemma fallback chain, ensuring paid-only models are never silently called.</p>
<hr/>
<h2>Non-Overridable 4-Layer Hard Safety Guard</h2>
<p>Safety is enforced locally with zero telemetry through a 4-layer non-overridable guard. It automatically blocks Australian and global banking portals, <code>.onion</code>/<code>.i2p</code> dark web domains, offline SHA-256 threat matches, high-risk identity/health/password/cloud/creator/publisher portals (including YouTube Studio, AdSense, AdMob, Google Ads, Blogger dashboard, Google AI Studio, and Google Play), and active credential or payment card DOM forms.</p>
<hr/>
<h2>Offline-First Lexiweft Studio Snippet Library</h2>
<p>Beyond live page adaptation, <strong>Lexiweft Studio</strong> operates as an offline-first Progressive Web App where you can save, organise, and revisit adapted snippets locally. Your profile, custom instructions, and saved snippets remain under your local control without requiring external cloud accounts.</p>
<hr/>
<h2>Legal, Accessibility, and Alphabet Ecosystem Compliance</h2>
<p>Designed as an independent utility (not affiliated with Alphabet Inc. or Google LLC), Lexiweft Universal preserves Google AdSense, Google Ads/GPT, Google Funding Choices CMP, Blogger AdSense widgets, and YouTube players untouched. It is engineered for WCAG 2.2 AA accessibility and aligns with Australian law (<em>Privacy Act 1988 (Cth)</em>, <em>Australian Consumer Law</em>, <em>Copyright Act 1968 (Cth)</em>, <em>Spam Act 2003 (Cth)</em>, <em>Online Safety Act 2021 (Cth)</em>) as well as GDPR/UK GDPR, EU AI Act Art. 50 transparency, EU DSA, CCPA/CPRA, Singapore PDPA, and COPPA.</p>
<hr/>
<h2>GitHub Enterprise Repository (<code>crispvane-labs</code>)</h2>
<p>Lexiweft Universal is maintained under the <code>crispvane-labs</code> GitHub Enterprise organization as an MIT-licensed project with automated Zero-PII, XSS, PNG metadata, SBOM (<code>compliance/sbom.cdx.json</code>), and multi-store release-candidate audits (<code>npm run audit:rc</code>). You can access the repository at <a href="https://github.com/crispvane-labs/lexiweft-universal">https://github.com/crispvane-labs/lexiweft-universal</a> (currently configured as a private GitHub Enterprise repository for authorized <code>crispvane-labs</code> members).</p>
