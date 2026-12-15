---
title: "LemmaGauge (v0.1.0): Local-First macOS Menu Bar Word & Character Counter with Linguistic Analysis"
published: "2026-12-15T05:32:25.237+11:00"
updated: "2026-12-15T05:32:25.237+11:00"
url: "https://www.curatedtech.au/2026/12/lemmagauge-v010-local-first-macos-menu.html"
labels: ["AI Workflows", "Apple Ecosystem", "Developer Tools", "GitHub Enterprise", "macOS", "Product Features", "Productivity"]
---
<p><strong>Author:</strong> Jianfa Tsai | <strong>Version:</strong> 0.1.0 | <strong>License:</strong> MIT | <strong>Platform:</strong> macOS 15+ (Apple Silicon <code>arm64</code>, Swift 6.2+)</p>
<hr/>
<h2>What Is LemmaGauge?</h2>
<p>LemmaGauge is a local-first, zero-PII macOS writer's assistive utility built with Swift 6.2+ and hosted under the <code>crispvane-labs</code> GitHub Enterprise organization. It displays live Word Count and Character Count of highlighted text as two independent widgets in the macOS menu bar, paired with a single main report window.</p>
<p>Writers, editors, students, and developers often need instant length feedback without switching tabs or pasting sensitive drafts into web tools. LemmaGauge keeps core counting and part-of-speech tagging 100% offline on your Mac while offering optional, opt-in deep linguistic analysis.</p>
<hr/>
<h2>Two Independent Menu Bar Widgets</h2>
<p>LemmaGauge places two live counters directly in the macOS menu bar: a Word Count widget (<code>W</code>) and a Character Count widget (<code>C</code>). Each widget can be toggled independently in Settings (<code>⌘,</code>) so your menu bar stays uncluttered.</p>
<p>Both menu bar widgets update as you highlight text across supported apps, giving you immediate feedback on word and character budgets without interrupting your writing flow.</p>
<hr/>
<h2>Single Main Linguistic &amp; Rhetorical Report Window</h2>
<p>Clicking either menu bar widget—or pressing <code>⌘0</code>—opens a single main report window with two fixed top rows: Word Count and Character Count (with a toggle to include or exclude spaces). Both top rows run instantaneously offline on your device.</p>
<p>Below those fixed rows, LemmaGauge renders an alphabetically sorted, relevance-filtered body across 11 English linguistic and rhetorical domains. Only categories and items relevant to your highlighted text appear as clean numbered lists, avoiding visual noise.</p>
<hr/>
<h2>Hybrid Local + Optional BYOK Gemini Engine</h2>
<p>Core metrics—word count, character count, graphemes, punctuation, whitespace, and <strong>The Nine Parts of Speech</strong>—run 100% offline using Apple's <code>NaturalLanguage</code> framework (<code>NLTagger</code>). Even in Airplane Mode, core counting and part-of-speech analysis remain fast and reliable.</p>
<p>For deeper syntactic, structural, discourse, and rhetorical categories, you can optionally supply your own Gemini Free API key (Bring Your Own Key). Your key is stored strictly in the macOS Keychain, gated behind explicit opt-in consent (Apple Guideline <code>5.1.2(i)</code>), with a 700 ms debounce, prompt-injection fencing, and a 20-entry SHA-256 LRU cache.</p>
<hr/>
<h2>Dual-Channel macOS Privacy &amp; Security Architecture</h2>
<p>LemmaGauge is engineered for both direct notarized distribution (<code>Developer ID CA G2</code> with Hardened Runtime) and Mac App Store distribution (<code>App Sandbox = Yes</code>). The direct notarized edition supports live cross-app Accessibility highlight tracking (<code>kAXSelectedTextAttribute</code>), while automatically excluding password managers, Terminal, and macOS Secure Input fields.</p>
<p>The Mac App Store sandboxed edition uses <code>NSServices</code> ("Analyze with LemmaGauge") and an opt-in Clipboard Watch that ignores concealed pasteboard items. Across both channels, LemmaGauge requires no account login, collects zero telemetry or PII, and holds captured text strictly in memory.</p>
<hr/>
<h2>Key Benefits for Writers and Teams</h2>
<ul>
<li><strong>Instant Glanceable Feedback:</strong> Track word and character limits live from the menu bar without breaking concentration.</li>
<li><strong>Zero-PII Local-First Design:</strong> Core analysis never leaves your Mac, and optional AI analysis is strictly opt-in with transparent EU AI Act Article 50 labeling.</li>
<li><strong>Noise-Free Reporting:</strong> Relevance filtering hides inapplicable linguistic categories so you only see actionable writing insights.</li>
<li><strong>Open-Source Governance:</strong> Includes a CycloneDX 1.5 Software Bill of Materials (<code>sbom.cdx.json</code>), EU Cyber Resilience Act security policy (<code>SECURITY.md</code>), and a structured tester checklist.</li>
</ul>
<hr/>
<h2>GitHub Enterprise Repository &amp; Release (<code>crispvane-labs</code>)</h2>
<p>LemmaGauge (<code>v0.1.0</code>) is maintained under the <code>crispvane-labs</code> GitHub Enterprise organization under the MIT License (with <code>LemmaGauge</code> name, icons, and store listing assets reserved per <code>TRADEMARK_NOTICE.md</code>). You can explore the source code, build instructions (<code>swift build</code>, <code>swift test</code>, <code>swift run LemmaGaugeApp</code>), and the Apple-notarized macOS <code>arm64</code> <code>v0.1.0</code> release on GitHub Enterprise:</p>
<ul>
<li><strong>GitHub Enterprise Repository:</strong> <a href="https://github.com/crispvane-labs/lemmagauge">https://github.com/crispvane-labs/lemmagauge</a></li>
<li><strong>Latest Release (<code>v0.1.0</code>):</strong> <a href="https://github.com/crispvane-labs/lemmagauge/releases/tag/v0.1.0">https://github.com/crispvane-labs/lemmagauge/releases/tag/v0.1.0</a></li>
</ul>
