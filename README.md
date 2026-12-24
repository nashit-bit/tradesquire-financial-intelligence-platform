# TradeSquire — Financial intelligence platform

**An integrated AI-assisted financial analysis, trade discovery and decision-support prototype.**

Nashit Javed · TradeSquire Labs  
**Functional prototype · Development paused**

TradeSquire was built to bring a discretionary trader's research workflow into one system: technical context, asset-aware fundamentals, AI-assisted synthesis, conditional trade discovery and structured intelligence delivery. The platform combines deterministic Python engines with LLM workflows and multiple external API integrations.

Development is currently paused due to funding and resource constraints. The project remains open to strategic collaboration and further development.

[Watch the original product walkthrough](https://tradesquire-labs.royal-seal-7570.chatgpt.site/tradesquire/#walkthrough) · [Explore the portfolio case study](https://tradesquire-labs.royal-seal-7570.chatgpt.site/tradesquire/) · [Run the public legacy module](#run-the-public-legacy-module)

![TradeSquire platform architecture](docs/platform.png)

## Product in action

The original recorded walkthrough demonstrates all three analysis modes through the Telegram interface. These screenshots are from the supplied prototype recording, not recreated marketing images.

| Technical analysis | Fundamental analysis | Smart Insight |
|---|---|---|
| ![Original generated technical chart](docs/evidence/chart-preview.webp) | ![Original fundamental market context](docs/evidence/fa-preview.webp) | ![Original integrated Smart Insight](docs/evidence/smart-preview.webp) |
| Structured market facts and annotated chart | Asset-specific drivers and macro context | Combined interpretation and conditional scenarios |

**Supported product scope:** FX, crypto, metals and oil. Market coverage and data availability depended on the relevant external integrations.

## Engineering architecture

![Technical, fundamental and integrated analysis paths](docs/analysis.png)

| Engine / responsibility | Implementation approach |
|---|---|
| Technical analysis | Multi-timeframe OHLCV, trend, structure, volatility, volume references, supply/demand and liquidity evidence; chart generation |
| Fundamental analysis | Asset-specific context from rates, macro, cross-market measures, flows, positioning and news where available |
| Smart Insight | Structured technical and fundamental facts → LLM-assisted explanation, scenarios and invalidation context |
| Trade discovery | Candidate screening, structural setup construction, target and stop geometry, contextual review, watch/reassess/reject states |
| Daily intelligence | Session-aware briefs and economic-event reminders / releases |
| Delivery | Telegram presentation, user interaction and integration boundaries for approval and execution infrastructure |

The recovered five core analysis/trade-engine files contain **46,808 source lines** (including comments and blank lines). This is an inventory of the reviewed files, not a claim that all code was active, independently validated or a measure of performance.

### Multiple API integrations

| Integration category | Purpose |
|---|---|
| Market-price / OHLCV APIs | Instrument data, candle history and current context |
| Fundamental and macro APIs | Rates, cross-market indicators and asset-specific observations |
| Economic calendar and news APIs | Scheduled and reported releases, news context |
| LLM APIs | Structured analysis, screening, synthesis and review |
| Telegram Bot API | Interactive analysis, alerts and notifications |
| Persistence / execution interfaces | State and integration contracts for conditional approval and downstream execution |

Commercial data-provider names, private endpoints, model configuration and account information are not published. See [engineering architecture](docs/ARCHITECTURE.md) for the distinction between historical and later experimental workflows.

## Trade discovery and conditional evaluation

![Trade discovery, review and approval architecture](docs/scanner.png)

The recovered implementation contains a historical trade engine and a later staged scanner/review architecture. The legacy engine assembles technical facts, evaluates candidate geometry, integrates fundamental context and produces structured setup output. The later experimental workflow separates compact market screening, full-context analysis, strategist/reviewer decisions and watch-state reassessment.

A candidate is **not** an executed order. Data unavailability, an invalid setup, insufficient evidence or review outcomes can prevent progression. Shadow certification, approval and execution integration were separate concerns; this repository does not assert that the later stages were continuously deployed or profitable.

| Original auto-scan notification | Historical case notes |
|---|---|
| ![Historical USDCAD conditional setup and approval format](docs/evidence/scanner-alert.webp) | **USDCAD · 30-minute · historical conditional short** Bearish breakout retest; three of six reported confluences. Higher-timeframe bearish trend and bullish local momentum were reported together. The notification and detailed breakdown disagree on reward-to-risk values; neither is evidence of a verified fill or return. [Read the archived breakdown and limitations](docs/EVIDENCE.md#historical-usdcad-trade-breakdown) |

## Daily intelligence and AI integration

![Structured facts, specialised LLM stages, report and alert delivery](docs/intelligence.png)

Scheduled briefings collect session context, market-specific observations, macro drivers and economic event risk. The LLM assists with interpretation and structured explanations; it is not treated as the source of price or release facts. The separate economic event workflow supports pre-release and post-release notifications.

[View original Daily Market Brief — 15 December 2026](https://tradesquire-labs.royal-seal-7570.chatgpt.site/tradesquire/daily-brief.html). Historical generated output; not a live report or a recommendation.

The MarketSquire project explores a related intelligence problem in a separate ongoing prototype. TradeSquire presents the broader integrated product and its earlier intelligence features; the two projects are not claimed to be independent production services.

## Run the public legacy module

A **standalone, runnable adaptation of genuine historical trade-engine routines** is included. It isolates generic entry-zone references, directional stop/target geometry, target spacing, structural path obstacles and structured evaluation. The production candidate ranking, private thresholds, scoring, API orchestration and execution functions are excluded.

Python 3.10+; standard library only. No network, broker, datasets, API keys or paid CI.

```bash
python demo.py
python -m unittest discover -s tests -v
```

| Fictional case | Geometry result |
|---|---|
| Upward zone approach | Reference edge, directional targets and intervening obstacle |
| Downward zone, quote inside | Quote reference and two supplied targets |
| Wrong-side stop | Invalid geometry |
| No suitable target | No directional target; no invented fallback |

**33 local tests passed**, including malformed prices, non-finite inputs, wrong-side stops, invalid zones, duplicate targets, missing quotes, path obstacles and fixture reproducibility. A geometry result is not a signal, fill estimate or backtest. Input spacing is a synthetic demonstration parameter rather than a disclosed production rule.

- [Public legacy module](legacy_geometry.py)
- [Synthetic cases](examples/synthetic_cases.json) · [Expected output](examples/expected_output.json)
- [Tests](tests/test_legacy_geometry.py)
- [Provenance and public-module design](docs/LEGACY_MODULE.md)

## Technical documentation

- [Architecture, integration contracts and project history](docs/ARCHITECTURE.md)
- [Historical product evidence and USDCAD breakdown](docs/EVIDENCE.md)
- Diagram sources: [platform](docs/platform.dot) · [analysis](docs/analysis.dot) · [scanner](docs/scanner.dot) · [intelligence](docs/intelligence.dot)

**Stack:** Python, pandas, NumPy, REST APIs, JSON, financial feature engineering, structured LLM integration, PostgreSQL-backed state through a managed database interface, Telegram and downstream broker interfaces.

TradeSquire reached a functional prototype stage. The underlying historical system is not being restarted or deployed by this public case study; continuous operation, signal quality, execution reliability and commercial readiness require further validation. The public code is a narrow adapted module, not the TradeSquire product or an open-source release of its proprietary implementation.

Research and engineering portfolio — not investment advice or an offer of a trading service.
