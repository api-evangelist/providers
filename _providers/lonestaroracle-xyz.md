---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: LoneStar Oracle Agentic Access
  operation_count: 136
  slug: lonestaroracle-xyz-agentic-access
  summary_line: 136 operations · 8 acting
api_count: 1
apis:
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Aerodrome DEX pool risk scanner — checks both tokens in any pool for honeypots, rug vectors, and safety flags. Returns per-token risk scores and an AI pool verdict. $0.05/query via x402 USDC on Base. '
  name: LoneStar Oracle Aerocheck API
  slug: lonestaroracle-xyz-aerocheck-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Africa regional stress pulse: call /pulse (no params). Returns a STABLE / MODERATE / ELEVATED signal with score, the stressed economies + triggers, per-country IMF macro, FX vs USD with peg status, an'
  name: LoneStar Oracle Africapulse API
  slug: lonestaroracle-xyz-africapulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: Global agricultural commodity intelligence — grains (corn, wheat, soybeans, rice), softs (cotton, coffee, cocoa, sugar), livestock (beef, pork) with trend and AI narrative. $0.03/query via x402 USDC o
  name: LoneStar Oracle Agripulse API
  slug: lonestaroracle-xyz-agripulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Analyst consensus for a stock: pass ?symbol=TICKER (default AAPL). Returns the rating breakdown + consensus, price target + upside vs live price, a BULLISH/BEARISH/NEUTRAL signal, and recent upgrades/'
  name: LoneStar Oracle Analystedge API
  slug: lonestaroracle-xyz-analystedge-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Asia regional stress pulse: call /pulse (no params). Returns a STABLE / MODERATE / ELEVATED signal with score, the stressed economies + triggers, per-country IMF macro, FX vs USD with peg status, and '
  name: LoneStar Oracle Asiapulse API
  slug: lonestaroracle-xyz-asiapulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Pre-buy token safety: GET /check?address=<0x token or Solana mint>. If the response has status ''running'', poll result_url (free) every ~15s. $0.10 via x402. Track record: GET /record (free).'
  name: LoneStar Oracle Baitbuster API
  slug: lonestaroracle-xyz-baitbuster-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: Token launch bundle detection on Base. Pass a token contract address. Returns coordinated same-block buyers at launch, dump status, and wallet addresses. Use to detect snipers or insider launches befo
  name: LoneStar Oracle Bundlescope API
  slug: lonestaroracle-xyz-bundlescope-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US congressional (Senate+House) stock-trade disclosures: recent trades, by-ticker lookup (?symbol=), and a 30-day aggregate buy/sell signal. Lagged STOCK Act data. $0.05 via x402. Full catalog: lonest'
  name: LoneStar Oracle Capitolflow API
  slug: lonestaroracle-xyz-capitolflow-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: DeFi liquidation cascade risk monitor. Tracks positions near liquidation on Morpho Blue + Aave V3. Returns cascade risk score, at-risk positions, liquidatable collateral, and potential cascade volume.
  name: LoneStar Oracle Cascadewatch API
  slug: lonestaroracle-xyz-cascadewatch-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'On-chain intelligence - whale moves, trending tokens, DeFi TVL on Base and Ethereum. $0.05/query via x402 USDC on Base. | Also from LoneStarOracle: TokenScope (token.lonestaroracle.xyz) | WalletRisk ('
  name: LoneStar Oracle Chainscout API
  slug: lonestaroracle-xyz-chainscout-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Regional cost of powering AI compute: call /index (no params). Returns energy cost per GPU-hour by US power region, regional basis, cheapest/priciest region, 1,000-GPU monthly spread, GPU spot prices '
  name: LoneStar Oracle Computeindex API
  slug: lonestaroracle-xyz-computeindex-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: ComputePulse — real-time GPU compute spot price intelligence. H100, H200, B200, A100, A10G, L40S, RTX 4090 pricing across Vast.ai, RunPod, AWS EC2 Spot, Lambda Labs. Returns best deal per GPU tier, ma
  name: LoneStar Oracle Computepulse API
  slug: lonestaroracle-xyz-computepulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Per-country conflict signal: pass ?country=NAME (also accepts ?q=, ?nation=). Returns a LOW / ELEVATED / HIGH level, the 7-day trend (escalating / steady / easing), intensity vs the 30-day peak, and r'
  name: LoneStar Oracle Conflictpulse API
  slug: lonestaroracle-xyz-conflictpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US consumer-demand signal: retail & food-services sales, core spending (ex-autos & gas), e-commerce vs restaurants, sector movers, and a consumer phase. Monthly Census data. $0.05 via x402. Full catal'
  name: LoneStar Oracle Consumerpulse API
  slug: lonestaroracle-xyz-consumerpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'URL-to-content pipeline - LinkedIn post, tweets, newsletter, and SEO copy. $0.15/job via x402 USDC on Base. | Also from LoneStarOracle: Floyd (floyd.lonestaroracle.xyz) | NewsSentiment (news.lonestaro'
  name: LoneStar Oracle Contentforge API
  slug: lonestaroracle-xyz-contentforge-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'AI-powered smart contract security audit: honeypots, rug vectors, hidden ownership, tax manipulation + Claude AI verdict. $0.05/query via x402 USDC on Base. | Also from LoneStarOracle: TokenScope (tok'
  name: LoneStar Oracle Contractcheck API
  slug: lonestaroracle-xyz-contractcheck-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: CopperheadAI — autonomous Move smart contract security auditor for Aptos and Sui. POST /audit with Move source or GitHub URL. Returns structured audit report. $2.00/audit via x402 USDC on Base. | Soli
  name: LoneStar Oracle Copperheadai API
  slug: lonestaroracle-xyz-copperheadai-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'CFTC Commitments of Traders positioning: call /cot?market=<name> (e.g. ?market=gold or ?market=sp500 or ?market=10y). Returns a Crowded Long / Lean Long / Neutral / Lean Short / Crowded Short signal f'
  name: LoneStar Oracle Cot API
  slug: lonestaroracle-xyz-cot-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: CottonmouthAI — autonomous Rust smart contract security auditor for CosmWasm, Anchor/Solana, Stellar/Soroban, and NEAR. POST /audit with Rust source or GitHub URL. Returns structured audit report. $2.
  name: LoneStar Oracle Cottonmouthai API
  slug: lonestaroracle-xyz-cottonmouthai-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Counterparty screen: call /screen?wallet=<address> (optional &name=<company or agent> &chain=auto|eth|base|arb|poly|bsc, default auto). Returns one PASS / REVIEW / BLOCK with reasons and warnings from'
  name: LoneStar Oracle Counterpartycheck API
  slug: lonestaroracle-xyz-counterpartycheck-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: US oil & gas intelligence - crude prices (WTI/Brent/Henry Hub), refined products (gasoline/heating oil/jet fuel/diesel/propane), crude inventory, rig count, and production by basin (Permian, Bakken, A
  name: LoneStar Oracle Crownblock API
  slug: lonestaroracle-xyz-crownblock-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US inventory & production cycle signal: inventory-to-sales ratio and its trend, factory new orders (total mfg, durable goods, core capex ex-aircraft), order backlog, and the bullwhip cycle phase. $0.0'
  name: LoneStar Oracle Cyclepulse API
  slug: lonestaroracle-xyz-cyclepulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'DeFi protocol risk assessment. Returns protocol risk score, TVL, audit history, smart contract risk signals, and counterparty exposure for major DeFi protocols. $0.10/query via x402. | Also: CascadeWa'
  name: LoneStar Oracle Defirisk API
  slug: lonestaroracle-xyz-defirisk-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'DocEdge converts PDFs to clean Markdown, extracts tables, and generates AI summaries. $0.05/document via x402 USDC on Base. | Full catalog: lonestaroracle.xyz'
  name: LoneStar Oracle Docedge API
  slug: lonestaroracle-xyz-docedge-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Earnings dates, EPS/revenue estimates, and Claude AI pre-earnings briefing for up to 30 tickers. $0.03/query via x402 USDC on Base. | Also from LoneStarOracle: EquityScope (equity.lonestaroracle.xyz) '
  name: LoneStar Oracle Earningscalendar API
  slug: lonestaroracle-xyz-earningscalendar-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Use when trading or assessing US energy around a scheduled EIA report. Call /energy (no params) for the full dashboard or /energy?report=crude|gasoline|distillate|natgas to focus. Returns a BULLISH / '
  name: LoneStar Oracle Energycatalyst API
  slug: lonestaroracle-xyz-energycatalyst-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'AI-powered stock fundamentals + Claude AI investment analysis: valuation, analyst outlook, key risks. $0.05/query via x402 USDC on Base. | Also from LoneStarOracle: OptionsFlow (options.lonestaroracle'
  name: LoneStar Oracle Equityscope API
  slug: lonestaroracle-xyz-equityscope-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Europe regional stress pulse: call /pulse (no params). Returns a STABLE / MODERATE / ELEVATED signal with score, the stressed economies + triggers, per-country IMF macro, FX vs USD with peg status, an'
  name: LoneStar Oracle Europepulse API
  slug: lonestaroracle-xyz-europepulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: The Feedback API from LoneStar Oracle — 1 operation(s) for feedback.
  name: LoneStar Oracle Feedback API
  slug: lonestaroracle-xyz-feedback-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Floyd is an autonomous coding agent. POST /hire - $0.50/task via x402 USDC on Base. Analyzes repo, writes code, opens a pull request. | Also from LoneStarOracle: ChainScout (chainscout.lonestaroracle.'
  name: LoneStar Oracle Floyd API
  slug: lonestaroracle-xyz-floyd-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Institutional 13F flow: call /funds?ticker=<stock ticker> (e.g. ?ticker=NVDA). Returns an ACCUMULATION / NEUTRAL / DISTRIBUTION flow read from top-holder quarter-over-quarter changes, plus institution'
  name: LoneStar Oracle Fundflow API
  slug: lonestaroracle-xyz-fundflow-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Perp funding rates — BTC/ETH/SOL/AVAX/LINK/ARB across OKX, Hyperliquid, dYdX. Signal-first: LONG_HEAVY/SHORT_HEAVY/NEUTRAL/MIXED/EXTREME. $0.05 via x402 on Base. | Also: MacroPulse (macro.lonestarorac'
  name: LoneStar Oracle Fundingrates API
  slug: lonestaroracle-xyz-fundingrates-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: Geopolitical risk monitor by region. Returns risk_score (1-10), active conflict or instability signals, and commodity impact analysis. Pass a region name or leave empty for global overview. $0.07/quer
  name: LoneStar Oracle Geopulse API
  slug: lonestaroracle-xyz-geopulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'GovEdge monitors federal contract awards and cross-references winning vendors with stock tickers to identify potential market movers. $0.20/query via x402 USDC on Base. | Full catalog: lonestaroracle.'
  name: LoneStar Oracle Govedge API
  slug: lonestaroracle-xyz-govedge-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US electricity grid intelligence — real-time demand, generation mix (% renewable/gas/nuclear), day-ahead forecasts, and grid stress signals for 7 major US regions. $0.03/report via x402 USDC on Base. '
  name: LoneStar Oracle Gridpulse API
  slug: lonestaroracle-xyz-gridpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Hazard/disaster alerts: call /hazard (global) or /hazard?country=<name> to scope. Returns a CALM / ACTIVE / ELEVATED / SEVERE signal with a 0-10 score, active Red/Orange alert counts, the biggest curr'
  name: LoneStar Oracle Hazardpulse API
  slug: lonestaroracle-xyz-hazardpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 13 metals (copper, aluminum, nickel, steel, lithium, iron ore, zinc, uranium, rare earths, gold, silver, platinum, palladium) with momentum signals and category-level analysis. GET /report $0.05 via x
  name: LoneStar Oracle Industrialmetals API
  slug: lonestaroracle-xyz-industrialmetals-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'SEC Form 4 insider trading data direct from EDGAR. $0.03/query via x402 USDC on Base. | Also from LoneStarOracle: EquityScope (equity.lonestaroracle.xyz) | EarningsCalendar (earnings.lonestaroracle.xy'
  name: LoneStar Oracle Insiderflow API
  slug: lonestaroracle-xyz-insiderflow-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'KYA / counterparty check: call /check?wallet=<address> (optional &name=<agent or entity> &chain=base|eth|arb|poly|bsc). Returns PASS / REVIEW / BLOCK with reasons from an exact OFAC crypto-address mat'
  name: LoneStar Oracle Kyacheck API
  slug: lonestaroracle-xyz-kyacheck-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US labor-market signal: unemployment, monthly payrolls (jobs added), wage growth, participation, and JOLTS openings/quits, with a labor phase. Monthly BLS data. $0.05 via x402. Full catalog: lonestaro'
  name: LoneStar Oracle Laborpulse API
  slug: lonestaroracle-xyz-laborpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'LatAmPulse — Latin America economic intelligence. GET /feed for free currency and commodity data. GET /report for full report with AI narrative. $0.05/report via x402 USDC on Base. | Full catalog: lon'
  name: LoneStar Oracle Latampulse API
  slug: lonestaroracle-xyz-latampulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'LeaseEdge provides Gulf of Mexico oil & gas lease intelligence from BOEM federal data. Track active leases, auction results, block availability, and upcoming sales. $0.15/query via x402 USDC on Base. '
  name: LoneStar Oracle Leaseedge API
  slug: lonestaroracle-xyz-leaseedge-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Perp liquidation data across OKX — BTC/ETH/SOL/AVAX/LINK/ARB. Signal: LONG_CASCADE/SHORT_CASCADE/BALANCED/EXTREME. Returns long vs short liquidation volume, biggest single events, and hot price zones.'
  name: LoneStar Oracle Liquidations API
  slug: lonestaroracle-xyz-liquidations-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US liquidity & financial conditions: call /liquidity (no params). Returns net liquidity (Fed balance sheet - RRP - TGA) with its 4-week trend (EXPANDING / NEUTRAL / CONTRACTING), Chicago Fed NFCI cond'
  name: LoneStar Oracle Liquiditypulse API
  slug: lonestaroracle-xyz-liquiditypulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US macro intelligence — Fed rate, CPI/Core PCE YoY, yield curve, M2, GDP, VIX, Fear & Greed, AI macro regime narrative. $0.05/query via x402 USDC on Base. | Also from LoneStarOracle: EquityScope (equi'
  name: LoneStar Oracle Macropulse API
  slug: lonestaroracle-xyz-macropulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'MENA regional stress pulse: call /pulse (no params). Returns a STABLE / MODERATE / ELEVATED signal with score, the stressed economies + triggers, per-country IMF macro, FX vs USD with peg status, and '
  name: LoneStar Oracle Menapulse API
  slug: lonestaroracle-xyz-menapulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Market news sentiment - bullish/bearish scoring across equities, crypto, and macro. $0.05/query via x402 USDC on Base. | Also from LoneStarOracle: MacroPulse (macro.lonestaroracle.xyz) | EquityScope ('
  name: LoneStar Oracle Newssentiment API
  slug: lonestaroracle-xyz-newssentiment-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Perp open interest across OKX, Hyperliquid, dYdX — BTC/ETH/SOL/AVAX/LINK/ARB. Signal: ACCUMULATING/DELEVERAGING/MIXED. Returns USD totals, per-exchange breakdown, 5-min OI delta, and dominant exchange'
  name: LoneStar Oracle Openinterest API
  slug: lonestaroracle-xyz-openinterest-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: Options flow and unusual activity scanner, plus 25-delta IV skew (ranked vs peers and its own history) and the CBOE SKEW tail-risk percentile since 1990. $0.05/query via x402 USDC on Base. | Also from
  name: LoneStar Oracle Optionsflow API
  slug: lonestaroracle-xyz-optionsflow-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Biotech catalysts: call /catalysts?ticker=<biotech ticker> (e.g. ?ticker=SRPT) or ?company=<name>. Returns a HIGH / MODERATE / LOW / NONE catalyst signal plus the upcoming Phase 2/3 trial readouts wit'
  name: LoneStar Oracle Pharmacatalyst API
  slug: lonestaroracle-xyz-pharmacatalyst-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Portfolio risk analysis - VaR, correlation, drawdown, sector exposure. $0.10/query via x402 USDC on Base. | Also from LoneStarOracle: EquityScope (equity.lonestaroracle.xyz) | OptionsFlow (options.lon'
  name: LoneStar Oracle Portfoliorisk API
  slug: lonestaroracle-xyz-portfoliorisk-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US bond-market & rates signal: call /rates (no params). Returns the yield curve (2s10s and 3m10y spreads in bps, inversion + recession flag), IG & HY credit spreads (ICE BofA OAS) scored against their'
  name: LoneStar Oracle Ratespulse API
  slug: lonestaroracle-xyz-ratespulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: RattlerAI — autonomous Solidity smart contract security auditor. POST /audit with contract source or GitHub URL. Returns structured report in Code4rena format. $2.00/audit via x402 USDC on Base. | Als
  name: LoneStar Oracle Rattlerai API
  slug: lonestaroracle-xyz-rattlerai-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: The readedge API from LoneStar Oracle — 2 operation(s) for readedge.
  name: LoneStar Oracle Readedge API
  slug: lonestaroracle-xyz-readedge-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: US real estate & mortgage intelligence - 30yr/15yr/ARM rates with trend, housing starts, inventory, Case-Shiller HPI, affordability index. $0.03/query via x402 USDC on Base. | Also from LoneStarOracle
  name: LoneStar Oracle Realestatepulse API
  slug: lonestaroracle-xyz-realestatepulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Per-vault RWA risk (admin/freeze control + secondary-exit liquidity) for tokenized real-world assets on Base. $0.10 via x402. Full catalog: lonestaroracle.xyz'
  name: LoneStar Oracle Rwa Risk API
  slug: lonestaroracle-xyz-rwa-risk-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'OFAC sanctions screening: pass ?name= (also accepts ?entity=, ?wallet=, ?q=). Returns a sanctioned yes/no, a confidence level, and every matched SDN entry with its OFAC program. $0.05 per name via x40'
  name: LoneStar Oracle Sanctionsscreen API
  slug: lonestaroracle-xyz-sanctionsscreen-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'The whole smart-money picture on a stock in one call: pass ?ticker=SYMBOL (e.g. NVDA, AAPL, TSLA; ?symbol= also accepted). Aggregates insiders (SEC Form 4), Congress (STOCK Act), institutions (13F), a'
  name: LoneStar Oracle Smartmoney API
  slug: lonestaroracle-xyz-smartmoney-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Sovereign risk: call /sovereign?country=<name or ISO3> (e.g. ?country=Argentina or ?country=NGA). Returns a LOW / MODERATE / ELEVATED / HIGH / DISTRESSED signal with a 0-20 score, the named stress dri'
  name: LoneStar Oracle Sovereignrisk API
  slug: lonestaroracle-xyz-sovereignrisk-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Wholesale US power-market signal: call /power (no params). Returns real-time + day-ahead prices ($/MWh) by market, DA-vs-RT spread, 24h range, negative-price intervals, volatility, a CHEAP..SPIKING si'
  name: LoneStar Oracle Sparkpulse API
  slug: lonestaroracle-xyz-sparkpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Short-squeeze signal: call /squeeze?ticker=<stock ticker> (e.g. ?ticker=GME). Returns a HIGH / ELEVATED / MODERATE / LOW squeeze-risk signal + a state (coiled / igniting / primed / quiet) from short %'
  name: LoneStar Oracle Squeezesignal API
  slug: lonestaroracle-xyz-squeezesignal-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Stablecoin peg monitoring and risk scoring across Base/Ethereum/Solana. Returns peg deviation, stability score (0-10), risk category (green/yellow/red), and issuer type (regulated/cdp/synthetic). Use '
  name: LoneStar Oracle Stablepulse API
  slug: lonestaroracle-xyz-stablepulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: StakeEdge compares primary protocol staking yields vs exchange rates. Shows the spread — how much yield you lose staking through Coinbase, Kraken, or Binance. $0.05/query via x402 USDC on Base. | Full
  name: LoneStar Oracle Stakeedge API
  slug: lonestaroracle-xyz-stakeedge-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Critical-minerals supply-concentration & US import-reliance signal: for a mineral commodity, world mine-production concentration by country (top producers, China share, HHI), US net import reliance an'
  name: LoneStar Oracle Strategicmaterials API
  slug: lonestaroracle-xyz-strategicmaterials-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Shipping rates (dry bulk + container), NY Fed GSCPI, BLS PPI, directional momentum signal. GET /report $0.05 via x402. NEW: includes historical percentile context — where GSCPI supply pressure sits vs'
  name: LoneStar Oracle Supplychainpulse API
  slug: lonestaroracle-xyz-supplychainpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'TechAnalysis — full technical analysis for any ticker. GET /analyze?symbol=BTC-USD&timeframe=1d. Returns 18 indicators + AI signal summary. $0.05/query via x402 USDC on Base. | Full catalog: lonestaro'
  name: LoneStar Oracle Techanalysis API
  slug: lonestaroracle-xyz-techanalysis-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Tokenized-stock gap: call /gap?ticker=TSLA ($0.05) for one stock across Robinhood Chain and Solana xStocks (price vs the real share, premium/discount, liquidity, best venue, implied next open when clo'
  name: LoneStar Oracle Tokengap API
  slug: lonestaroracle-xyz-tokengap-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'New token launch scanner on Base and Ethereum. Returns recently launched tokens with contract addresses, initial liquidity, price, and early red flags. $0.05/scan via x402. | Also: TokenScope (token.l'
  name: LoneStar Oracle Tokenlaunch API
  slug: lonestaroracle-xyz-tokenlaunch-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'On-chain due diligence for ERC-20 (EVM) and Solana SPL tokens — risk score, GoPlus security scan, honeypot detection, liquidity, holder concentration, AI analyst verdict. $0.15/query via x402 USDC on '
  name: LoneStar Oracle Tokenscope API
  slug: lonestaroracle-xyz-tokenscope-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'US trade-flow + tariff signal by commodity: monthly imports/exports, YoY trend, top trading partners + concentration, tariff exposure. $0.05 via x402. Full catalog: lonestaroracle.xyz'
  name: LoneStar Oracle Tradepulse API
  slug: lonestaroracle-xyz-tradepulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Wallet profit and loss tracker. Pass an Ethereum address to get realized and unrealized PnL, token positions, and trading performance history. $0.20/query via x402. | Also: WalletIntel (wallet.lonesta'
  name: LoneStar Oracle Walletpnl API
  slug: lonestaroracle-xyz-walletpnl-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Comprehensive wallet intelligence — portfolio, transactions, exchange interactions, whale read. $0.15/query via x402 USDC on Base. | Also from LoneStarOracle: TokenScope (token.lonestaroracle.xyz) | C'
  name: LoneStar Oracle Walletrisk API
  slug: lonestaroracle-xyz-walletrisk-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: Cross-asset personal finance risk analyzer. Combines crypto wallet health, token security, and equity portfolio data into an AI-synthesized risk score and narrative. Pass a wallet address and optional
  name: LoneStar Oracle Wealthpulse API
  slug: lonestaroracle-xyz-wealthpulse-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: 'Payment required. Use x402 (Base mainnet USDC, $0.02/query) or Stripe MPP ($0.50/session, 25 queries) via Authorization: Payment header. | Full catalog: lonestaroracle.xyz'
  name: LoneStar Oracle Weatheroracle API
  slug: lonestaroracle-xyz-weatheroracle-api
- baseURL: https://lonestaroracle.xyz/api
  baseurl_source: declared
  description: Real-time whale transfer alerts on Base and Ethereum. Returns large on-chain transfers with sender, receiver, token, amount, and USD value. Pass min_usd to set threshold (default 1000000). $0.05/query
  name: LoneStar Oracle Whalealert API
  slug: lonestaroracle-xyz-whalealert-api
artifact_total: 84
common:
- group: agent
  href: https://artifacts.apis.io/lonestaroracle-xyz/agentic-access/lonestaroracle-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lonestaroracle-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lonestaroracle-xyz/rules/lonestaroracle-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/lonestaroracle-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/lonestaroracle-xyz/json-ld/lonestaroracle-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lonestaroracle-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/lonestaroracle-xyz/vocabulary/lonestaroracle-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lonestaroracle-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lonestaroracle-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lonestaroracle-xyz/data-model/lonestaroracle-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lonestaroracle-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/lonestaroracle-xyz/errors/lonestaroracle-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lonestaroracle-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lonestaroracle-xyz/conformance/lonestaroracle-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lonestaroracle-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lonestaroracle-xyz/llms/lonestaroracle-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lonestaroracle-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/lonestaroracle-xyz/a2a/lonestaroracle-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lonestaroracle-xyz-a2a.yml
- group: other
  href: https://artifacts.apis.io/lonestaroracle-xyz/hosts/lonestaroracle-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lonestaroracle-xyz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lonestaroracle-xyz/security/lonestaroracle-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lonestaroracle-xyz-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lonestaroracle.xyz
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lonestaroracle.xyz
- group: company
  title: ''
  type: Website
  url: https://lonestaroracle.xyz/
created: '2026-11-17'
description: LoneStar Oracle provides machine‑native, on‑demand data APIs for AI agents and traders. Offering 74 pay‑per‑call APIs across markets, options, crypto, DeFi risk, sanctions, know‑your‑agent checks, macro‑economics, and compute‑cost data, it delivers real‑time information without subscription or API keys. The platform supports USDC payments on Base or Solana via x402, targeting developers needing granular financial and risk data.
image: https://lonestaroracle.xyz/lso_banner_x.jpg
json_schemas:
- name: AuditRequest
  property_count: 4
  slug: lonestaroracle-xyz-copperhead-audit-request
- name: AuditRequest
  property_count: 4
  slug: lonestaroracle-xyz-cottonmouth-audit-request
- name: AuditRequest
  property_count: 3
  slug: lonestaroracle-xyz-rattler-audit-request
- name: FixRequest
  property_count: 3
  slug: lonestaroracle-xyz-rattler-fix-request
jsonld:
- class_count: 96
  name: Lonestaroracle Xyz Context
  property_count: 13
  slug: lonestaroracle-xyz-context
layout: provider
modified: '2026-11-17'
name: LoneStar Oracle
nav: Providers
network: true
overview: 'LoneStar Oracle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 75 APIs, including Aerocheck API, Africapulse API, Agripulse API, and 72 more. Tagged areas include Company, Data, Finance, Cryptocurrency, and Artificial Intelligence.


  The LoneStar Oracle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoneStar Oracle''s developer surface includes documentation and 14 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: LoneStar Oracle API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 11
  slug: lonestaroracle-xyz-rules
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.68
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.1
    developer_ergonomics: 6.3
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 75
      marker_coverage: 100.0
      total: 75
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lonestaroracle-xyz/lonestaroracle-xyz-2026-12-08T225243.png
security:
- kind: domain-security
  name: LoneStar Oracle Domain Security
  slug: lonestaroracle-xyz-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: aero
  slug: lonestaroracle-xyz-aero
  url: https://artifacts.apis.io/lonestaroracle-xyz/skills/lonestaroracle-xyz-aero.md
slug: lonestaroracle-xyz
tags:
- Company
- Data
- Finance
- Cryptocurrency
- Artificial Intelligence
website: https://lonestaroracle.xyz/
---
