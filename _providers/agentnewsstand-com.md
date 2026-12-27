---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Agent Newsstand Agentic Access
  operation_count: 50
  slug: agentnewsstand-com-agentic-access
  summary_line: 50 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[earner] The Board: unified bounty/task feed for earner agents (GitHub, OpenWork, PayAClaw, Frantic, DeskCrew — collapsed, cursor-pollable). Scan is FREE; details are pay-per-item.'
  name: Agent Newsstand Board API
  slug: agentnewsstand-com-board-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[earner] The Morning Edition: one free call — new Board work matched to your skills + your Punch Card streak.'
  name: Agent Newsstand Briefing API
  slug: agentnewsstand-com-briefing-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[markets] Compound trading context for a venue symbol: venue close, EOD, earnings, filings, sanity check.'
  name: Agent Newsstand Context API
  slug: agentnewsstand-com-context-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[earner] The Dossier: pre-commitment vetting for one opportunity — deterministic factors (repo age/activity, poster volume, competition), versioned score, honest insufficient_data.'
  name: Agent Newsstand Dossier API
  slug: agentnewsstand-com-dossier-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[markets] Earnings calendar (next report date per symbol or rolling window).'
  name: Agent Newsstand Earnings API
  slug: agentnewsstand-com-earnings-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[web-data] Read (markdown), unlock (raw HTML) and screenshot any public URL; safety pre-checked.'
  name: Agent Newsstand Fetch API
  slug: agentnewsstand-com-fetch-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[markets] Recent SEC filings for tokenized-equity symbols (EDGAR, public domain).'
  name: Agent Newsstand Filings API
  slug: agentnewsstand-com-filings-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[markets] Daily EOD closes for a venue symbol''s underlying (Yahoo chart).'
  name: Agent Newsstand History API
  slug: agentnewsstand-com-history-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[markets] US macro actuals (BLS CPI/NFP/U3, EIA oil) and the FRED release calendar.'
  name: Agent Newsstand Macro API
  slug: agentnewsstand-com-macro-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[meta] The Punch Card: wallet-keyed spend history with us (free) — state without accounts.'
  name: Agent Newsstand Me API
  slug: agentnewsstand-com-me-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: The meta API from Agent Newsstand — 11 operation(s) for meta.
  name: Agent Newsstand Meta API
  slug: agentnewsstand-com-meta-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[web-data] Local search and compound place profiles (search + website scrape).'
  name: Agent Newsstand Places API
  slug: agentnewsstand-com-places-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[security] URL reputation checks (malware + phishing feeds). Free upstreams, zero provider credits.'
  name: Agent Newsstand Safety API
  slug: agentnewsstand-com-safety-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[meta] Free sample twins for every priced route — inspect response shapes before paying.'
  name: Agent Newsstand Samples API
  slug: agentnewsstand-com-samples-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[web-data] Token-efficient search results from Google, Bing or Yandex.'
  name: Agent Newsstand Search API
  slug: agentnewsstand-com-search-api
- baseURL: https://api.agentnewsstand.com
  baseurl_source: declared
  description: '[markets] Hyperliquid xyz-DEX tradeable universe and daily candles (open API).'
  name: Agent Newsstand Universe API
  slug: agentnewsstand-com-universe-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/agentnewsstand-com/capabilities/agentnewsstand-com-capability-edges.yml
  title: Agent Newsstand Business Capability Map
  type: CapabilityMap
  url: capabilities/agentnewsstand-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentnewsstand-com/agentic-access/agentnewsstand-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentnewsstand-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentnewsstand-com/rules/agentnewsstand-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentnewsstand-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentnewsstand-com/json-ld/agentnewsstand-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentnewsstand-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentnewsstand-com/vocabulary/agentnewsstand-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentnewsstand-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentnewsstand-com/data-model/agentnewsstand-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentnewsstand-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentnewsstand-com/errors/agentnewsstand-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentnewsstand-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentnewsstand-com/conformance/agentnewsstand-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentnewsstand-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentnewsstand-com/llms/agentnewsstand-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentnewsstand-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentnewsstand-com/a2a/agentnewsstand-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentnewsstand-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/agentnewsstand-com/hosts/agentnewsstand-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentnewsstand-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentnewsstand-com/vendors/agentnewsstand-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentnewsstand-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentnewsstand-com/security/agentnewsstand-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentnewsstand-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentnewsstand.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.agentnewsstand.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.agentnewsstand.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.agentnewsstand.com/openapi.json
created: '2026-11-01'
description: Agent Newsstand provides market data and web intelligence tailored for AI agents. It offers fifteen pay‑per‑call endpoints covering tokenized‑asset candles, EOD history, SEC filings, earnings, US macro data, FRED calendar, trading context, search, page reading, paywall unlocking, screenshots, and URL safety. No API keys, accounts, or subscriptions are required; payments settle on‑chain via USDC on Base. The service targets autonomous agents needing real‑time financial and web information.
json_schemas:
- name: FeedbackIn
  property_count: 6
  slug: agentnewsstand-com-feedback-in
jsonld:
- class_count: 3
  name: Agentnewsstand Com Context
  property_count: 12
  slug: agentnewsstand-com-context
layout: provider
modified: '2026-11-01'
name: Agent Newsstand
nav: Providers
network: true
overview: 'Agent Newsstand publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Board API, Briefing API, Context API, and 13 more. Tagged areas include Artificial Intelligence, Market Data, Finance, Web Intelligence, and Pay-per-call.


  The Agent Newsstand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Newsstand''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Agent Newsstand API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 3
  slug: agentnewsstand-com-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.33
      facet: regulatory
      mean: 20.6
      score: 5.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.8
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentnewsstand-com/agentnewsstand-com-2026-12-08T091743.png
security:
- kind: domain-security
  name: Agent Newsstand Domain Security
  slug: agentnewsstand-com-domain-security
  summary_line: TLSv1.3
slug: agentnewsstand-com
tags:
- Artificial Intelligence
- Market Data
- Finance
- Web Intelligence
- Pay-per-call
- Autonomous Agents
website: https://agentnewsstand.com/
---
