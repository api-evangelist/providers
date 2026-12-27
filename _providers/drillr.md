---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: drillr Agentic Access
  operation_count: 29
  slug: drillr-agentic-access
  summary_line: 29 operations · 1 acting
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server (drillr-data) exposing the same financial data as ~10 agent-callable tools covering discovery, filings, signals and arbitrary SQL. Browser OAuth auth, no API key need
  name: drillr Data MCP Server
  slug: drillr-data-mcp-server
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Analyst consensus and individual rating events (US only)
  name: drillr Public Data API Analyst API
  phrasing_intents:
  - id: publicDataV2AnalystConsensus
    intent: Get the analyst rating consensus for a stock
    question: What is the analyst consensus for NVDA, broken down by rating tier?
  - id: publicDataV2AnalystRatings
    intent: List individual analyst rating changes
    question: Which firms upgraded or downgraded NVDA recently?
  phrasing_ops: 2
  slug: drillr-analyst-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Ticker resolution, natural-language company discovery and company profiles
  name: drillr Public Data API Company API
  phrasing_intents:
  - id: publicDataV2Tickers
    intent: Resolve a company name to a ticker
    question: How do I turn a company name into the ticker used by other endpoints?
  - id: publicDataV2CompanyDiscovery
    intent: Find companies from a plain-language description
    question: Which companies match a plain-language description like 'US companies that design GPUs for data centers'?
  - id: publicDataV2CompanyProfile
    intent: Get a company's profile and identifiers
    question: What basic profile and external identifiers does a company have?
  phrasing_ops: 3
  slug: drillr-company-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The machine-readable API contract itself
  name: drillr Public Data API Contract API
  phrasing_intents:
  - id: getPublicDataV2OpenApi
    intent: Download the public API contract
    question: Where is the machine-readable contract for the drillr public data API?
  phrasing_ops: 1
  slug: drillr-contract-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Earnings calendar and structured earnings-call summaries
  name: drillr Public Data API Earnings API
  phrasing_intents:
  - id: publicDataV2EarningsCalendar
    intent: Get the earnings calendar for a date range
    question: Which companies report earnings on a given day?
  - id: publicDataV2EarningsCallSummary
    intent: Get a structured summary of an earnings call
    question: What did management say in a company's earnings call?
  phrasing_ops: 2
  slug: drillr-earnings-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: 'Corporate events: financings, deals, executive changes, corporate actions, ownership (US only)'
  name: drillr Public Data API Events API
  phrasing_intents:
  - id: publicDataV2Events
    intent: Get a company's full event timeline
    question: What financing, deals, executive changes and dividends has a company had?
  - id: publicDataV2EventsFinancings
    intent: Get financing events with their terms
    question: What debt and equity issuances has a company made?
  - id: publicDataV2EventsDeals
    intent: Get deal and agreement events
    question: Has a company acquired another company or sold a division?
  - id: publicDataV2EventsExecutiveChanges
    intent: Get executive, director and auditor changes
    question: Who has joined or left a company's board of directors?
  - id: publicDataV2EventsCorporateActions
    intent: Get dividends, buybacks and stock splits
    question: What dividends and buybacks has a company announced?
  - id: publicDataV2EventsOwnership
    intent: Get major shareholder ownership changes
    question: Which shareholders have disclosed a stake change in a company?
  phrasing_ops: 6
  slug: drillr-events-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Executive roster and annual compensation (US only)
  name: drillr Public Data API Executives API
  phrasing_intents:
  - id: publicDataV2Executives
    intent: List a company's executive roster
    question: Who are the current executives at a company and which filing proves each appointment?
  - id: publicDataV2ExecutiveCompensation
    intent: List executives' annual compensation
    question: What did each executive earn in salary, bonus and stock awards last year?
  phrasing_ops: 2
  slug: drillr-executives-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Regulatory filing lists and full-text filing search (US, Japan, China)
  name: drillr Public Data API Filings API
  phrasing_intents:
  - id: publicDataV2Filings
    intent: List a company's retained filings
    question: What filings has a company retained over the last few years?
  - id: publicDataV2FilingSearch
    intent: Search a company's filings for text
    question: Can I search a company's filings for a word or phrase?
  phrasing_ops: 2
  slug: drillr-filings-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: The three financial statements and precomputed financial metrics
  name: drillr Public Data API Financials API
  phrasing_intents:
  - id: publicDataV2IncomeStatements
    intent: Get a company's income statement
    question: How much revenue and profit did a company make each quarter?
  - id: publicDataV2BalanceSheets
    intent: Get a company's balance sheet
    question: What does a company's assets and liabilities look like at the end of each reporting period?
  - id: publicDataV2CashFlowStatements
    intent: Get a company's cash flow statement
    question: How much cash did a company generate from operations versus investing?
  - id: publicDataV2FinancialMetricsSnapshot
    intent: Get a company's valuation and ratios
    question: What is a company's market cap and enterprise value right now?
  phrasing_ops: 4
  slug: drillr-financials-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Insider holdings and transactions, institutional holdings (US only)
  name: drillr Public Data API Ownership API
  phrasing_intents:
  - id: publicDataV2InsiderTrades
    intent: Get insider transactions and holdings
    question: What did company insiders buy or sell recently?
  - id: publicDataV2InstitutionalHoldings
    intent: Get institutional holdings
    question: Which institutions hold a given stock?
  phrasing_ops: 2
  slug: drillr-ownership-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Historical bars and latest closing-price snapshots (US)
  name: drillr Public Data API Prices API
  phrasing_intents:
  - id: publicDataV2PricesHistorical
    intent: Get daily, weekly or monthly price history
    question: Can I get a stock's daily bars for a date range?
  - id: publicDataV2PricesSnapshot
    intent: Get latest closing prices
    question: What was the closing price for each stock on its latest trading day?
  phrasing_ops: 2
  slug: drillr-prices-api
- baseURL: https://gateway.drillr.ai/api/v2
  baseurl_source: declared
  description: Industry inflections, enterprise AI adoption and cross-source news search
  name: drillr Public Data API Signal API
  phrasing_intents:
  - id: publicDataV2IndustryInflections
    intent: List industry inflection themes
    question: What industry-wide changes have companies reported in earnings calls?
  - id: publicDataV2EnterpriseAiAdoption
    intent: List enterprise AI adoption observations
    question: Which US companies are using AI in specific workflows, and how far along are they?
  - id: publicDataV2NewsSearch
    intent: Search news storylines and attributed claims
    question: Can I search news for a theme and get attributed claims?
  phrasing_ops: 3
  slug: drillr-signal-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/drillr/capabilities/drillr-capability-edges.yml
  title: drillr Business Capability Map
  type: CapabilityMap
  url: capabilities/drillr-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://drillr.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://drillr.ai/developer
- group: docs
  title: ''
  type: Documentation
  url: https://drillr.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://drillr.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://drillr.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://drillr.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://drillr.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drillr.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drillr.ai/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://drillr.ai/changelog
- group: agent
  href: https://artifacts.apis.io/drillr/llms/drillr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drillr-llms.txt
- group: auth
  href: https://artifacts.apis.io/drillr/authentication/drillr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drillr-authentication.yml
- group: agent
  href: https://artifacts.apis.io/drillr/well-known/drillr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drillr-well-known.yml
- group: design
  href: https://artifacts.apis.io/drillr/conformance/drillr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drillr-conformance.yml
- group: design
  href: https://artifacts.apis.io/drillr/errors/drillr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/drillr-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/drillr/rate-limits/drillr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drillr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drillr/plans/drillr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drillr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/drillr/conventions/drillr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drillr-conventions.yml
- group: design
  href: https://artifacts.apis.io/drillr/lifecycle/drillr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drillr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/drillr/changelog/drillr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/drillr-changelog.yml
- group: design
  href: https://artifacts.apis.io/drillr/data-model/drillr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drillr-data-model.yml
- group: build
  href: https://artifacts.apis.io/drillr/packages/drillr-packages.yml
  title: ''
  type: Packages
  url: packages/drillr-packages.yml
- group: build
  href: https://artifacts.apis.io/drillr/cli/drillr-cli.yml
  title: ''
  type: CLI
  url: cli/drillr-cli.yml
- group: other
  href: https://artifacts.apis.io/drillr/overlays/drillr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/drillr-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/drillr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/drillr/agentic-access/drillr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drillr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/drillr/security/drillr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drillr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/drillr/terms/drillr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/drillr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/drillr/privacy/drillr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/drillr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/drillr/eligibility/drillr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/drillr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/drillr/ai-preferences/drillr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/drillr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/drillr/data-license/drillr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/drillr-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://drillr.ai/.well-known/skills/index.json
created: '2026-09-13'
description: 'drillr is a financial data and research API for the US, China and Japan. It provides financial statements, full-text filing search, natural-language company discovery, and research signals extracted from filings, news and earnings calls. The same data is served two ways: a REST API for scripts and pipelines, and a hosted MCP server for AI agents, with every reported figure linking back to its source document.'
finops:
- has_sources: true
  method: derived
  name: drillr Finops
  primary_unit: 100 credits
  service_category: ''
  slug: drillr-finops
  template: false
layout: provider
mcp_servers:
- description: ''
  name: drillr MCP Server
  slug: data
modified: '2026-09-14'
name: drillr
nav: Providers
network: true
overview: 'drillr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Public Data API Analyst API, Public Data API Company API, Public Data API Contract API, and 9 more. Tagged areas include Financial Data, Stocks, SEC Filings, Fundamentals, and Earnings.


  The drillr catalog on APIs.io includes 1 Spectral governance ruleset.


  drillr''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, changelog, authentication, and 27 more developer resources.'
plans:
- name: drillr Plans Pricing
  plan_count: 7
  slug: drillr-plans-pricing
- name: drillr Price Estimates
  plan_count: 0
  slug: drillr-price-estimates
random_paper: 9
rate_limits:
- limit_count: 1
  name: drillr Rate Limits
  slug: drillr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: drillr API Rules
  rule_count: 75
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 10
  slug: drillr-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.52
  coverage:
    artifact_dirs: 39
    catalog_earned: 62.5
    catalog_earned_first_party: 20.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 67.3
    developer_ergonomics: 59.9
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/drillr/drillr-2026-10-11T103916.png
security:
- kind: authentication
  name: drillr Authentication
  slug: drillr-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: drillr Domain Security
  slug: drillr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: drillr-company-financials-lookup
  slug: drillr-company-financials-lookup
  url: https://artifacts.apis.io/drillr/skills/drillr-company-financials-lookup.md
- name: drillr-filing-research
  slug: drillr-filing-research
  url: https://artifacts.apis.io/drillr/skills/drillr-filing-research.md
slug: drillr
tags:
- Financial Data
- Stocks
- SEC Filings
- Fundamentals
- Earnings
- Ownership
- Corporate Events
- Analyst Ratings
- News Signals
- MCP
- Agent-Native
website: https://drillr.ai
---
