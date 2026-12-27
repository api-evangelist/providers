---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: StockMarketScan Agentic Access
  operation_count: 18
  slug: stockmarketscan-com-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: Liveness and database probes. Public, no auth.
  name: StockMarketScan Health API
  slug: stockmarketscan-com-health-api
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: NYSE and NASDAQ advance/decline and new-highs/new-lows data.
  name: StockMarketScan Market Breadth API
  slug: stockmarketscan-com-market-breadth-api
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: Daily aggregated options flow per symbol, per-symbol timelines, ranked daily flow records with subsequent price data, daily market-wide call/put statistics, and unusual contract activity. Pro tier.
  name: StockMarketScan Options Flow API
  slug: stockmarketscan-com-options-flow-api
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: Chart pattern detection per symbol or across screener cohorts.
  name: StockMarketScan Patterns API
  slug: stockmarketscan-com-patterns-api
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: 24 curated screeners with full table data, column metadata, and tier requirements.
  name: StockMarketScan Screeners API
  slug: stockmarketscan-com-screeners-api
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: Symbol and company-name search plus reverse screener lookup. Public with a per-IP limit; an API key lifts it.
  name: StockMarketScan Search API
  slug: stockmarketscan-com-search-api
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: Stock metadata and OHLCV candles for any supported symbol.
  name: StockMarketScan Stock Data API
  slug: stockmarketscan-com-stock-data-api
- baseURL: https://stockmarketscan.com/api/v1
  baseurl_source: declared
  description: AI-detected trending topics and cross-category connections. Pro tier.
  name: StockMarketScan Trends API
  slug: stockmarketscan-com-trends-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/stockmarketscan-com/capabilities/stockmarketscan-com-capability-edges.yml
  title: StockMarketScan Business Capability Map
  type: CapabilityMap
  url: capabilities/stockmarketscan-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stockmarketscan-com/agentic-access/stockmarketscan-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stockmarketscan-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stockmarketscan-com/rules/stockmarketscan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stockmarketscan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stockmarketscan-com/json-ld/stockmarketscan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stockmarketscan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stockmarketscan-com/vocabulary/stockmarketscan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stockmarketscan-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stockmarketscan-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stockmarketscan-com/data-model/stockmarketscan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stockmarketscan-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stockmarketscan-com/changelog/stockmarketscan-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stockmarketscan-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/stockmarketscan-com/errors/stockmarketscan-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stockmarketscan-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stockmarketscan-com/conformance/stockmarketscan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stockmarketscan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stockmarketscan-com/llms/stockmarketscan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stockmarketscan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stockmarketscan-com/well-known/stockmarketscan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stockmarketscan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stockmarketscan-com/hosts/stockmarketscan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stockmarketscan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stockmarketscan-com/vendors/stockmarketscan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stockmarketscan-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://stockmarketscan.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://stockmarketscan.com/blog
- group: auth
  href: https://artifacts.apis.io/stockmarketscan-com/authentication/stockmarketscan-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stockmarketscan-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stockmarketscan-com/security/stockmarketscan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockmarketscan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockmarketscan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stockmarketscan.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stockmarketscan.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stockmarketscan.com/privacy
created: '2026-11-26'
description: StockMarketScan provides professional stock screening tools, offering curated daily screeners covering technical analysis, momentum, fundamentals, dividends, unusual options activity, and options flow. The platform delivers real‑time market data refreshed every five minutes, with free and paid tiers for investors seeking better stock ideas faster.
json_schemas:
- name: MarketMomentumRow
  property_count: 10
  slug: stockmarketscan-com-market-momentum-row
- name: OptionsFlowDay
  property_count: 24
  slug: stockmarketscan-com-options-flow-day
- name: OptionsFlowRecord
  property_count: 37
  slug: stockmarketscan-com-options-flow-record
- name: ScreenerRow
  property_count: 0
  slug: stockmarketscan-com-screener-row
- name: SentimentDay
  property_count: 8
  slug: stockmarketscan-com-sentiment-day
- name: UnusualContract
  property_count: 18
  slug: stockmarketscan-com-unusual-contract
jsonld:
- class_count: 55
  name: Stockmarketscan Com Context
  property_count: 175
  slug: stockmarketscan-com-context
layout: provider
modified: '2026-11-26'
name: StockMarketScan
nav: Providers
network: true
overview: 'StockMarketScan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Health API, Market Breadth API, Options Flow API, and 5 more. Tagged areas include Finance, Stock Screening, Data, Analytics, and Investment.


  The StockMarketScan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StockMarketScan''s developer surface includes changelog, engineering blog, authentication, documentation, and 18 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: StockMarketScan API Rules
  rule_count: 72
  severity_counts:
    error: 62
    hint: 0
    info: 7
    warn: 3
  slug: stockmarketscan-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.13
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 25.0
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StockMarketScan Authentication
  slug: stockmarketscan-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: StockMarketScan Domain Security
  slug: stockmarketscan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: stockmarketscan-com-patterns-workflow
  slug: stockmarketscan-com-patterns-workflow
  url: https://artifacts.apis.io/stockmarketscan-com/skills/stockmarketscan-com-patterns-workflow.md
slug: stockmarketscan-com
tags:
- Finance
- Stock Screening
- Data
- Analytics
- Investment
website: https://stockmarketscan.com/
---
