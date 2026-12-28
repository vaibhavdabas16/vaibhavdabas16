<h1 align="center">Hi! I'm Vaibhav 🤖</h1>

<p align="center">
  I build LLM agent systems and contribute to the open-source tooling AI agents run on.<br/>
  <sub>Final-year CS &amp; AI at Plaksha University · Emergent Ventures grantee · ex-Barclays</sub>
</p>

<p align="center">
  <a href="https://github.com/search?q=author%3Avaibhavdabas16+is%3Apr+is%3Amerged+-user%3Avaibhavdabas16&type=pullrequests"><img alt="Merged open-source PRs" src="https://img.shields.io/github/issues-search?query=author%3Avaibhavdabas16%20is%3Apr%20is%3Amerged%20-user%3Avaibhavdabas16&label=merged%20open-source%20PRs&color=2ea44f&style=for-the-badge&logo=github"/></a>
  <a href="https://vaibhavdabas.vercel.app"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-vaibhavdabas-111111?style=for-the-badge&logo=vercel&logoColor=white"/></a>
  <a href="https://www.linkedin.com/in/vaibhav-dabas-5a5572275/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Vaibhav%20Dabas-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
  <a href="mailto:vaibhav16dabas@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-vaibhav16dabas-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
</p>

## Things I've built

| Project | What it is |
|---|---|
| **[payment-incident-commander](https://github.com/vaibhavdabas16/payment-incident-commander)**<br/>[live system](https://payment-incident-commander.onrender.com) | An autonomous payment-reliability agent. When payments start failing it finds the cause, prices the damage, picks the safest fix, asks for approval where policy requires it, then checks the fix against an untouched control group and rolls back if it didn't work.<br/><sub>Python · Docker · JavaScript</sub> |
| **[Groundwork](https://github.com/vaibhavdabas16/Groundwork)** | A governed context layer and MCP server in front of a real DuckDB warehouse, so LLM data agents answer business questions with the right definitions. Every answer shows its SQL; ambiguous questions get a clarifying question and unsupported ones a refusal. Failed answers become fix proposals that ship only after evaluation and human approval.<br/><sub>Python · MCP · DuckDB · SQLGlot</sub> |
| **[TravelAgent](https://github.com/vaibhavdabas16/TravelAgent)**<br/>[try it](https://travel-agent-six-theta.vercel.app/) | Turns a plain-English trip request into a day-by-day itinerary. LLM agents handle the judgement, real APIs supply places, hours and flights, and a Google OR-Tools solver fits each day around opening hours and travel time.<br/><sub>Python · FastAPI · LangGraph · React · OR-Tools</sub> |
| **[minimi](https://github.com/vaibhavdabas16/minimi)** | A chat agent with one tool, web search. It answers fast, cites its sources, and remembers what you asked and when, so days later you can ask "is what you told me on 3 November still correct?"<br/><sub>TypeScript · Claude API</sub> |
| **[invoice-intelligence](https://github.com/vaibhavdabas16/invoice-intelligence)** | Reads a vendor document (PDF, scan or phone photo), decides whether it is an invoice and returns validated JSON, with an eval harness, failure analysis and per-document cost (under $0.001 an invoice).<br/><sub>Python · OpenAI API</sub> |
| **[sec-risk-delta-agent](https://github.com/vaibhavdabas16/sec-risk-delta-agent)** | Reads two consecutive SEC 10-K filings for any US-listed company, diffs the Risk Factors section, and backs each change with recent news in an investor-ready memo. Built from scratch with no agent frameworks.<br/><sub>Python · OpenAI API</sub> |
| **[Project CLARUS](https://github.com/vaibhavdabas16/Project-CLARUS)** | A multi-agent RAG system for financial Q&amp;A and report generation: a supervisor, adaptive retrieval over tables, an analyst agent group and a code executor, with human-in-the-loop guardrails.<br/><sub>Python · LangGraph · RAG</sub> |

## Open source

I fix bugs and build features in open-source infrastructure, mostly tooling for AI agents and data. Pull requests, updated daily:

<!-- OSS-TABLE:START -->
| Project | What it is | Merged | Open |
|---|---|---|---|
| [RunanywhereAI/runanywhere-sdks](https://github.com/RunanywhereAI/runanywhere-sdks/pulls?q=is%3Apr+author%3Avaibhavdabas16) | SDKs for running AI models on-device | [9](https://github.com/RunanywhereAI/runanywhere-sdks/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Amerged) | [1](https://github.com/RunanywhereAI/runanywhere-sdks/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Aopen) |
| [stablyai/orca](https://github.com/stablyai/orca/pulls?q=is%3Apr+author%3Avaibhavdabas16) | Desktop and mobile app for running a fleet of AI coding agents | [8](https://github.com/stablyai/orca/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Amerged) | 0 |
| [TIGER-AI-Lab/ClawBench](https://github.com/TIGER-AI-Lab/ClawBench/pulls?q=is%3Apr+author%3Avaibhavdabas16) | Benchmark for browser AI agents, from Waterloo | [7](https://github.com/TIGER-AI-Lab/ClawBench/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Amerged) | [10](https://github.com/TIGER-AI-Lab/ClawBench/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Aopen) |
| [lance-format/lance](https://github.com/lance-format/lance/pulls?q=is%3Apr+author%3Avaibhavdabas16) | Open lakehouse format for multimodal AI | [7](https://github.com/lance-format/lance/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Amerged) | 0 |
| [fosrl/pangolin](https://github.com/fosrl/pangolin/pulls?q=is%3Apr+author%3Avaibhavdabas16) | Self-hosted secure access to apps and infrastructure | [5](https://github.com/fosrl/pangolin/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Amerged) | [1](https://github.com/fosrl/pangolin/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Aopen) |
| [ksedgwic/clboss](https://github.com/ksedgwic/clboss/pulls?q=is%3Apr+author%3Avaibhavdabas16) | Automated manager for Core Lightning nodes | [4](https://github.com/ksedgwic/clboss/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Amerged) | [1](https://github.com/ksedgwic/clboss/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Aopen) |
| [BerriAI/litellm](https://github.com/BerriAI/litellm/pulls?q=is%3Apr+author%3Avaibhavdabas16) | AI gateway and SDK that calls 100+ LLM APIs in one format | 0 | [2](https://github.com/BerriAI/litellm/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Aopen) |
| [firecrawl/anydoc](https://github.com/firecrawl/anydoc/pulls?q=is%3Apr+author%3Avaibhavdabas16) | Converts Office, PDF and EPUB documents to clean Markdown | 0 | [1](https://github.com/firecrawl/anydoc/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Aopen) |
| [mozarkai/optics-framework](https://github.com/mozarkai/optics-framework/pulls?q=is%3Apr+author%3Avaibhavdabas16) | Test automation for mobile, web, smart TV and Bluetooth devices | 0 | [1](https://github.com/mozarkai/optics-framework/pulls?q=is%3Apr+author%3Avaibhavdabas16+is%3Aopen) |
<!-- OSS-TABLE:END -->

Some merged work:

<!-- MERGED-LIST:START -->
- [runanywhere-sdks#1332](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1332): check NewGlobalRef and clear pending exceptions in nativeRegisterCallback (#1108)
- [runanywhere-sdks#1340](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1340): fail CppDesktopKit when RAC_PLUGIN_API_VERSION cannot be parsed (#878)
- [runanywhere-sdks#1339](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1339): fail on a missing scan root and scan Kotlin modules + Electron (#861, #860)
- [runanywhere-sdks#1337](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1337): report secure-set close failures (#903)
- [runanywhere-sdks#1336](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1336): count separators toward the RAG chunk budget (#1130)
- [runanywhere-sdks#1338](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1338): roll back posixListDirectory on strdup failure (#866)
- [runanywhere-sdks#1335](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1335): report options-adapter allocation failures as out-of-memory (#1207)
- [runanywhere-sdks#1334](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1334): extract every call from a multi-element tool_calls array (#1116)
- [runanywhere-sdks#1333](https://github.com/RunanywhereAI/runanywhere-sdks/pull/1333): break the JNI device-state / device-manager lock-order inversion (#1080)
- [orca#75792](https://github.com/stablyai/orca/pull/75792): open typed one-word host:port addresses like devbox:3000
- [orca#75798](https://github.com/stablyai/orca/pull/75798): link Windows verbatim paths (\\?\C:\...) that Rust tools print
- [orca#75304](https://github.com/stablyai/orca/pull/75304): read backslash-escaped quotes in orca exec commands
- [orca#75196](https://github.com/stablyai/orca/pull/75196): open Python tracemalloc lineno frames at their line
- [orca#74995](https://github.com/stablyai/orca/pull/74995): open Nim stack trace and instantiation locations at their line
- [orca#74481](https://github.com/stablyai/orca/pull/74481): link cscript errors printed as path(line, column) Source: message
- [orca#74330](https://github.com/stablyai/orca/pull/74330): open Qt Test failure locations printed as Loc: [path(line)]
- [orca#73978](https://github.com/stablyai/orca/pull/73978): Catch2 test locations such as `math.cpp(9)` are now clickable in the terminal on Windows and open at the right line
- [clboss#397](https://github.com/ksedgwic/clboss/pull/397): waiting channel candidates are investigated concurrently, so one slow case no longer delays the others and an error in one no longer drops the rest
- [clboss#396](https://github.com/ksedgwic/clboss/pull/396): a channel listing taken before a close no longer reports a false channel creation
- [clboss#395](https://github.com/ksedgwic/clboss/pull/395): answers from a swap provider are matched to the request they belong to, so a late one is dropped instead of misapplied
- [clboss#394](https://github.com/ksedgwic/clboss/pull/394): the channel sizing tool works out figures for each channel when a peer has several, instead of repeating the peer's totals
- [pangolin#4185](https://github.com/fosrl/pangolin/pull/4185): opening an invite link reports normal steps, such as needing to log in first, as statuses instead of errors
- [pangolin#4178](https://github.com/fosrl/pangolin/pull/4178): the share link form no longer shows the previous resource when reopened, and leaves out disabled resources
- [lance#11628](https://github.com/lance-format/lance/pull/11628): new datasets can be created so that a dropped column's field ID is never reused
- [lance#11472](https://github.com/lance-format/lance/pull/11472): Python and Java can migrate a dataset so that field IDs are never reused, which only Rust could do before
- [pangolin#4177](https://github.com/fosrl/pangolin/pull/4177): adding CrowdSec to an existing install keeps your certificate settings, such as a DNS challenge or custom email
- [pangolin#4184](https://github.com/fosrl/pangolin/pull/4184): log streaming templates can insert a single field, which Discord webhooks need
- [pangolin#4173](https://github.com/fosrl/pangolin/pull/4173): log streaming no longer resends events that were already delivered when part of a batch fails
- [lance#11469](https://github.com/lance-format/lance/pull/11469): table version history can be paged newest first
- [lance#11466](https://github.com/lance-format/lance/pull/11466): the compatibility test runner closes its log file, so cleanup no longer fails on Windows
- [lance#11232](https://github.com/lance-format/lance/pull/11232): a public `disable_transaction_file` write option that saves one object write per commit, without losing large transactions
- [lance#11250](https://github.com/lance-format/lance/pull/11250): segment-scoped vector search keeps the cached no-filter fast path, and checks partition coverage without copying row sets
- [lance#11379](https://github.com/lance-format/lance/pull/11379): a commit that has already started is no longer cancelled when `retry_timeout` expires
- [ClawBench#347](https://github.com/TIGER-AI-Lab/ClawBench/pull/347): each run records the code, corpus and agent revisions it used, so results can be reproduced
- [ClawBench#339](https://github.com/TIGER-AI-Lab/ClawBench/pull/339): importing the runner no longer exits the interpreter on a host without Docker or Podman; the engine is resolved when a container is actually needed
- [ClawBench#316](https://github.com/TIGER-AI-Lab/ClawBench/pull/316): a host-side deadline on container waits, so one stuck run can't stall an overnight batch
- [ClawBench#341](https://github.com/TIGER-AI-Lab/ClawBench/pull/341): the Harbor docs pin the current `harbor==0.22.0` instead of a release six versions old, and the pin is checkable
- [ClawBench#334](https://github.com/TIGER-AI-Lab/ClawBench/pull/334): claw-eval tasks use the standard `<task>/task.json` layout
- [ClawBench#328](https://github.com/TIGER-AI-Lab/ClawBench/pull/328): `eval/scoring.md` is the single source for how runs are scored
- [ClawBench#314](https://github.com/TIGER-AI-Lab/ClawBench/pull/314): a bad `--judge` model no longer throws away a completed run
<!-- MERGED-LIST:END -->

## Achievements

- **Top 50 of 32,000+**, Amazon ML Challenge '26
- **National Semi-Finalist**, Flipkart GRiD 8.0 (Sep 2026)
- **Emergent Ventures grant**, Mercatus Center: $15,000 for project ideation and development (Jul 2025)
- **#14 of 143+ teams**, Solafune Tree Canopy Instance Segmentation Challenge, 0.42 weighted mAP (Dec 2025)
- **3rd place**, Entrepreneurial Challenge Cup, Plaksha University (2026)
- **2nd of 100+**, Plaksha University hackathon

## Experience

- **Technology Developer Intern, Barclays** (Pune, Jun to Jul 2026). Shipped a feature-toggle framework and a .NET API to a platform serving ~5M clients, built a synthetic test-data pipeline to remove the dependency on production data, and fixed a route-guard vulnerability in a live production app.

## Tools I reach for

<p align="left">
  <img alt="Python, TypeScript, JavaScript, React, Next.js, Node.js, FastAPI, .NET, Tailwind, PyTorch, Docker, Postgres, Vercel, Git" src="https://skillicons.dev/icons?i=py,ts,js,react,nextjs,nodejs,fastapi,dotnet,tailwind,pytorch,docker,postgres,vercel,git&perline=7"/>
</p>

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/vaibhavdabas16/vaibhavdabas16/output/github-snake-dark.svg"/>
  <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/vaibhavdabas16/vaibhavdabas16/output/github-snake.svg"/>
</picture>
