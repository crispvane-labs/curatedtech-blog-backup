---
title: "Keep to Blogger Drafts (v1.0.0): From Local Notes to Private Blogger Drafts"
published: "2026-12-14T16:48:40.980+11:00"
updated: "2026-12-14T16:48:40.980+11:00"
url: "https://www.curatedtech.au/2026/12/keep-to-blogger-drafts-v100-from-local.html"
labels: ["Blogger", "Developer Tools", "GitHub Enterprise", "Google Keep", "Product Features", "Productivity"]
---
<p><strong>Author:</strong> Jianfa Tsai | <strong>Version:</strong> 1.0.0 | <strong>License:</strong> MIT</p>
<hr/>
<h2>Bridge Local Files, Google Keep, and Blogger Safely</h2>
<p>Keep to Blogger Drafts (<code>keep-to-blogger</code> v1.0.0) is an independent, open-source community plugin for Google Antigravity created by Jianfa Tsai and hosted under the <code>crispvane-labs</code> GitHub Enterprise organization. It connects local notes and documents to Google Keep and turns Keep notes into private draft posts on any Blogger.com or custom-domain blog you own or author.</p>
<hr/>
<h2>Multi-Format Local File Ingestion into Google Keep</h2>
<p>The plugin parses Markdown, plain text, Word, OpenDocument, Rich Text, EPUB, PowerPoint, Excel, PDF, HTML, XML, email, and structured data files such as CSV, JSON, YAML, and TOML. Binary media files are intentionally rejected with clear guidance to host them externally, keeping your note imports clean and reliable.</p>
<hr/>
<h2>Smart Frontmatter, Checklists, and Automatic Chunking</h2>
<p>When importing Markdown notes, the plugin automatically extracts YAML frontmatter (<code>title</code>, <code>tags</code>, <code>labels</code>) and top-level headings, and converts Markdown task lists into native Google Keep checklists. Long documents are split into clean <code>(Part i/n)</code> chunks so they stay comfortably under Google Keep's 20,000-character limit.</p>
<hr/>
<h2>Three Pluggable Google Keep Backends</h2>
<p>You can choose the Google Keep backend that fits your account and risk tolerance: <code>gkeepapi</code> for personal account read/write via your OS credential store, <code>takeout_local</code> for official read-only Google Takeout exports, or <code>workspace_api</code> for Google Workspace Enterprise accounts using the official Google Keep API v1.</p>
<hr/>
<h2>Multi-Blog Discovery for Any Blogger Domain</h2>
<p>Built on the official Blogger API v3, the plugin automatically discovers all blogs linked to your Google account and resolves both standard Blogger subdomains and custom domains. It can also inspect existing post titles and labels on both public and private blogs so new drafts match your site's taxonomy.</p>
<hr/>
<h2>Strictly Draft-Only Publishing Guardrails</h2>
<p>Every post created by the plugin is saved strictly as a private draft (<code>isDraft=True</code>), and the update tool refuses to modify any live or scheduled post. No public-publishing tool is exposed, ensuring a human always reviews and clicks Publish manually inside the Blogger dashboard.</p>
<hr/>
<h2>Theme-Neutral Semantic HTML Output</h2>
<p>By default, drafts are generated using clean, theme-neutral semantic HTML so your existing Blogger theme controls fonts, colours, and spacing. An optional responsive preset is also available if you prefer inline mobile-first typography styling.</p>
<hr/>
<h2>Local-First Security and Directory Allowlisting</h2>
<p>All OAuth 2.0 tokens, service account files, and Keep credentials stay strictly on your local machine inside your OS keyring or protected plugin data directory—never in chat. Local file imports are further protected by directory allowlisting (<code>KEEP_ALLOWED_DIRS</code>) and symlink-escape checks.</p>
<hr/>
<h2>GitHub Enterprise Distribution (<code>crispvane-labs</code>)</h2>
<p>The <code>keep-to-blogger</code> plugin is maintained under the <code>crispvane-labs</code> GitHub Enterprise organization (<code>github.com/crispvane-labs/keep-to-blogger</code>) as an MIT-licensed Antigravity plugin. Authorized users can install it via the Antigravity CLI (<code>agy plugin install</code>) or from a local clone.</p>
