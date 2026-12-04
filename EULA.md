# Cantor Labs End-User License Agreement (EULA) — CDX Code Booster v1.5

**Effective Date:** November 28, 2026  
**Licensor:** Cantor Labs (`https://cdxengine.com` | `support@cdxengine.com`)  
**Software:** CDX Code Booster (`cdx-code-booster` v1.5.x — Native `.pyd` / `.so` Binaries, MCP Server, CLI & IDE Plugins)

By installing, importing, activating, or using **CDX Code Booster** (the "Software"), you ("Licensee" or "Customer") agree to be bound by this End-User License Agreement ("EULA") and the Cantor Labs Terms of Service (`https://cdxengine.com/terms_en.html`).

---

## 1. License Grant & Subscription Tiers
Cantor Labs grants Licensee a revocable, non-exclusive, non-transferable, non-sublicensable license to install and execute the Software solely for internal software engineering workflows in accordance with Licensee's active entitlement tier:
- **30-Day Full Trial (`$0` / Zero-Key Instant Start):** Full access to AST smart code slicing, Intra/Cross-File CoT Anchors, polyglot error log slimming, and Auto-Compacting 5-IDE Shared Memory (`Claude Code`, `Cursor`, `VS Code`, `OpenAI Codex CLI`, `Google Antigravity`) for thirty (30) calendar days from initial local installation.
- **Post-Trial Safe Pass-Through (`$0`):** Automatic, zero-downtime fallback starting Day 31 that never crashes or halts active coding sessions, retaining safe preview reads and up to 25 local shared memory notes.
- **Pro (`$5 / month` for the first 3 billing months Launch Promo, then `$9 / month` standard rate; or `$59` for the first year, then `$79 / year`):** Single-developer license strictly limited to **at most two (2) personal machines (`1 + 1`: 1 desktop + 1 laptop) owned and operated solely by the same individual Licensee**, enforced via anonymous SHA-256 machine-slot binding (`--activate` / `--deactivate`). Sharing, pooling, or transferring a Pro license key or activated vault across multiple individuals or team members is strictly prohibited and automatically blocked upon exceeding the 2-device slot limit. Server-side multi-agent enterprise deployments require **CDX Agent Dock** (`https://cdxengine.com/dock_en.html`).

## 2. Introductory Promotional Billing, Renewal & Cancellation
1. **Automatic Renewal & Promotional Transition:** Online subscriptions renew automatically at the end of each monthly or annual billing cycle via authorized global payment processors / Merchants of Record (e.g., Polar.sh, Stripe) unless cancelled prior to the renewal date. Where Licensee subscribes under the Pro Launch Promotion (`$5/month` for the first 3 billing months or `$59` for the first annual term), billing automatically transitions to the standard rate (`$9/month` starting Month 4, or `$79/year` starting Year 2) unless cancelled before the applicable renewal date.
2. **Digital License Refund Policy:** Because performance commences immediately upon license key issuance or software activation, statutory withdrawal rights are waived upon first activation or usage in accordance with applicable digital commerce laws. Completely unused, unactivated licenses may be cancelled for a full refund within seven (7) calendar days of purchase.

## 3. Local-First Execution & Zero Source-Code Custody (ZDR)
1. **100% Customer Ownership:** Licensee retains 100% exclusive ownership of all source code, terminal logs, prompts, and project memory notes ("Customer Data").
2. **0-Byte External Code Exfiltration:** All AST parsing, call-graph resolution, log deduplication, and SQLite WAL memory consolidation execute 100% locally on Licensee's machine (`~/.cdx_code_booster/`). The Software transmits **zero bytes (`0.0%`)** of Customer Data to Cantor Labs servers and never uses Customer Data to train AI models. Offline Ed25519 license verification executes locally without external network calls.

## 4. Proprietary Trade Secrets, Anti-Reverse Engineering & DeWitt Clause
1. **Trade Secret Protection:** Compiled native binary cores (`.pyd`, `.so`, `.dll`) and internal pruning/anchoring algorithms constitute confidential trade secrets and exclusive intellectual property of Cantor Labs.
2. **Strict Prohibitions:** Licensee shall NOT (a) decompile, disassemble, reverse engineer, symbol-scrape, or use automated AI reverse-engineering agents against the Software; (b) bypass, spoof, tamper with, or reset local 30-day trial anchors, system clock checks, or Ed25519 cryptographic entitlement guards; (c) publish competitive benchmarks without prior written consent (DeWitt Clause); or (d) use the Software's outputs or schemas to train or build a competing token-optimization or MCP product.

## 5. Export Controls & High-Risk Prohibition
Licensee shall comply with U.S. EAR, U.S. OFAC, and Republic of Korea export control regulations and shall not use or distribute the Software in embargoed jurisdictions or in life-critical / fail-safe environments (nuclear, aviation, life-support medical, or weapons systems). Licensee remains solely responsible for reviewing and approving all code changes or commands executed by Licensee's AI coding agents.

## 6. Disclaimer of Warranties & Limitation of Liability
1. **AS-IS Provision & Performance Estimate Notice:** THE SOFTWARE IS PROVIDED STRICTLY "AS IS" WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED (INCLUDING MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NON-INFRINGEMENT). Token and quota savings (~40%–50% full-session average; higher on individual large files/logs) are workload-dependent empirical estimates, not guaranteed legal warranties.
2. **Liability Super-Cap:** TO THE MAXIMUM EXTENT PERMITTED BY LAW, CANTOR LABS SHALL NOT BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, OR CONSEQUENTIAL DAMAGES. CANTOR LABS' TOTAL AGGREGATE LIABILITY ARISING OUT OF THIS EULA SHALL NOT EXCEED FIFTY PERCENT (50%) OF THE FEES ACTUALLY PAID BY LICENSEE FOR THE SOFTWARE IN THE SINGLE MONTH IMMEDIATELY PRECEDING THE CLAIM (OR USD `$0` FOR TRIAL / FREE TIERS).

## 7. Governing Law
For international licensees, this EULA is governed by the laws of the State of Delaware, USA (or Republic of Korea law where required for domestic Korean entities), excluding conflict-of-law rules, as further detailed in Section 14 of the Cantor Labs Terms of Service (`https://cdxengine.com/terms_en.html`).

Copyright (c) 2026 Cantor Labs. All rights reserved.
