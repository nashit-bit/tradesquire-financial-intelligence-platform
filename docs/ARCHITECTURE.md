# Engineering architecture and development history

The diagrams are conceptual maps of recovered source responsibilities. Different historical builds coexist in the supplied files; the diagrams do not imply all paths were active simultaneously or that the entire project has a single verified deployment state.

## Platform

![Platform architecture](platform.png)

TradeSquire combines multiple external API integrations (market data, macro/fundamentals, calendar, news and model services) with structured financial analysis, a Telegram interface, persisted workflow state and boundaries to execution infrastructure. The private integrations handle provider-specific details; public documentation describes contracts rather than vendor identities.

## Analysis responsibilities

![Analysis engine paths](analysis.png)

| Module group | Reviewed responsibility |
|---|---|
| Historical TA engine and presentation | Fetch/normalise market data, assemble multi-timeframe technical facts, structure, liquidity, zones, indicators and chart presentation. |
| Historical FA engine and presentation | Gather asset-appropriate evidence, score and present contextual assessments. FX, metal, oil and crypto require different facts; missing/stale information should limit confidence. |
| Integrated analysis / Smart Insight | Synthesis of technical/fundamental context, structured explanations, conditional scenarios and invalidation references. |
| Historical trade engine | Consume TA facts, build trade setup, merge FA context, package conditional result and optionally generate signal chart. |

The source indicates data collection, caching, asset-specific analysis and structured presentation. LLM integration assists selected tasks rather than replacing numerical market calculations. Neither a chart nor model narrative independently validates an opportunity.

## Two trade-discovery generations

![Scanner workflow](scanner.png)

**Legacy engine:** The supplied historical entry point calls the technical engine, assembles a technical setup, retrieves fundamental context, merges the result and optionally attaches an annotated signal chart. The file includes candidate selection, setup classification, zone geometry, stop/target selection and context-dependent checks. The public module adapts a narrow subset of those generic geometry functions.

**Later experimental scanner and review workflow:** The recovered radar builds compact evidence packets before structured Stage-1 screening. Qualified candidates may receive detailed market context, strategist decisions and independent reviewer validation. Watch/reassessment state can return to analysis or be rejected. Later entry/risk, signal-bridge and shadow-state modules document separate responsibilities before the execution boundary. This workflow is not claimed to be the same implementation as the historical auto-scan screenshot.

Recorded development notes describe provider quota failures and a retry/backoff issue under real operation. These issues were not independently retested here; the public demo has no production scheduling, API calls, AI output or order submission. Continuous-operation validation remains necessary.

## Intelligence and model use

![AI and intelligence flow](intelligence.png)

LLM-assisted tasks in the recovered project include screening compact packets, discussing detailed evidence, synthesising analyses, contextual trade review and answering user queries. Model output is structured and interpreted within a broader workflow rather than entrusted with raw broker authority. The public case study retains no proprietary prompts or commercial provider identities.

Daily brief modules assemble session context, market reads, event risks and availability information, with separate rendering/delivery responsibilities. Event-notification modules distinguish upcoming and released events and support related-event grouping and repeat controls. The product scope includes fundamentals as well as news and events; available data differs across asset classes.

## Integration contracts and failure boundaries

| Boundary | Engineering concern |
|---|---|
| API ingestion → evidence | Normalisation, timestamps, availability, completed data and repeated requests |
| Evidence → model | Compact context, schema constraints, explicit missing evidence and separate interpretation |
| Model → candidate | Structured state and review; do not treat model output as execution authority |
| Candidate → risk plan | Side-aware geometry, invalidation, supplied targets, risk checks |
| Workflow → delivery | State transitions, notification identity and handling uncertain outcomes |
| Approval → execution | Separate broker/account infrastructure. No part of the public demonstration connects to it. |

## Status and next development work

Development is paused due to funding and resource constraints. The demonstrated prototype is not a validated commercial release. Further work would include representative end-to-end replay, reliability under data outages, corrected retry handling, measured LLM costs, broader fundamental evidence, and approval/execution reconciliation before production rollout. No return, uptime, profitability or automated-trading readiness claim is made.

See [public module provenance and limitations](LEGACY_MODULE.md).
