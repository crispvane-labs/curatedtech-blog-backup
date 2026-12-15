---
title: "Diemleaf (v0.1.0): Zero-PII, Local-First Integrated Android Calendar and Reminders"
published: "2026-12-15T05:29:27.801+11:00"
updated: "2026-12-15T05:29:27.801+11:00"
url: "https://www.curatedtech.au/2026/12/diemleaf-v010-zero-pii-local-first.html"
labels: ["Android", "Developer Tools", "GitHub Enterprise", "Open Source", "Privacy", "Productivity"]
---
<p><strong>Author:</strong> Jianfa Tsai | <strong>Version:</strong> 0.1.0 | <strong>License:</strong> Apache-2.0</p>
<hr/>
<h2>Unifying Calendar Events and Reminders Without the Cloud</h2>
<p>Diemleaf is a zero-PII, local-first, offline-first Android application created under the <code>crispvane-labs</code> GitHub Enterprise organization. It brings calendar events and reminders together into a single cohesive timeline without requiring an account, cloud sync, or internet connection.</p>
<hr/>
<h2>Single Unified Temporal Engine</h2>
<p>Calendar events, floating reminders, time-pinned reminders, and time-blocked tasks all live inside one local Room and FTS4 database. Converting a reminder into a calendar time-block updates the unified record in place rather than creating duplicate entries.</p>
<hr/>
<h2>Zero-INTERNET Privacy by Design</h2>
<p>Diemleaf omits <code>android.permission.INTERNET</code> from its application manifest entirely. There are no user accounts, no remote servers, no analytics SDKs, and no ad trackers, ensuring personal schedules stay strictly on your device.</p>
<hr/>
<h2>Offline Natural-Language Quick-Add</h2>
<p>A pure-Kotlin deterministic parser turns everyday phrases such as <code>"Dentist next Thu 2:30pm for 45m, remind me 2h before"</code> into structured schedule items instantly offline. Editable confirmation chips let you review and adjust every parsed field before saving.</p>
<hr/>
<h2>DST-Safe RFC 5545 Recurrence and Reliable Alarms</h2>
<p>The recurrence engine preserves local wall-clock time across Daylight Saving Time transitions using RFC 5545 rules. Dual-mode exact and inexact alarm scheduling, reboot and timezone recovery receivers, and lockscreen-private notifications with <code>Complete</code>, <code>Snooze 15m</code>, and <code>Snooze 1h</code> actions keep reminders dependable.</p>
<hr/>
<h2>Security-Hardened Offline Data Portability</h2>
<p>Users can import and export standard RFC 5545 <code>.ics</code> files containing both <code>VEVENT</code> and <code>VTODO</code> records through Android's Storage Access Framework. Built-in safeguards enforce a 10 MB file cap and strip HTML or script payloads during import.</p>
<hr/>
<h2>Android 16 Native and WCAG 2.2 AA Accessible</h2>
<p>Built with Kotlin, Jetpack Compose, and Material 3 Adaptive navigation, Diemleaf targets Android 16 (SDK 36, minSdk 26) with Edge-to-Edge layouts, Predictive Back, a Jetpack Glance Today widget, and 16 KB ELF page-size alignment. Its design system targets WCAG 2.2 AA accessibility throughout.</p>
<hr/>
<h2>Modular Architecture for Clean Engineering</h2>
<p>The codebase separates concerns across dedicated Gradle modules including <code>:app</code>, <code>:core:model</code>, <code>:core:database</code>, <code>:core:datastore</code>, <code>:core:scheduling</code>, <code>:core:nlp</code>, <code>:core:interop</code>, <code>:core:designsystem</code>, and six focused <code>:feature:*</code> modules. Each core engine can be tested independently with fast unit tests.</p>
<hr/>
<h2>Key Benefits for Everyday Users and Teams</h2>
<p>Readers gain a fast, distraction-free planner that works reliably on flights, commutes, and offline environments with zero subscription fees or data harvesting. Developers and privacy-conscious teams gain a clean, Apache-2.0 licensed reference architecture for local-first Android apps.</p>
<hr/>
<h2>Explore Diemleaf on GitHub Enterprise</h2>
<p>You can inspect the source code, architectural blueprint, security and privacy policies, and build instructions directly in the public <code>crispvane-labs</code> GitHub Enterprise repository at <a href="https://github.com/crispvane-labs/diemleaf" rel="noopener noreferrer" target="_blank">https://github.com/crispvane-labs/diemleaf</a>.</p>
