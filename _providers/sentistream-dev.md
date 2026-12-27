---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: SentiStream Agentic Access
  operation_count: 57
  slug: sentistream-dev-agentic-access
  summary_line: 57 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: See how much of the monthly quota your key has used.
  name: SentiStream Account API
  slug: sentistream-dev-account-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Find the companies in your own text and score its sentiment.
  name: SentiStream Analyze API
  slug: sentistream-dev-analyze-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Keep lists of companies with their combined figures, and get alerts when their figures change.
  name: SentiStream Collections and alerts API
  slug: sentistream-dev-collections-and-alerts-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: List the sources and platforms the API covers, check its health and load a logo.
  name: SentiStream Coverage and status API
  slug: sentistream-dev-coverage-and-status-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: 'Read the insider transactions from SEC Forms 4 and the clusters they form, and the clusters of the managers'' transactions published by the national financial supervisors of Germany (BaFin) and Sweden '
  name: SentiStream Insiders API
  slug: sentistream-dev-insiders-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Read the sentiment of the whole market per platform.
  name: SentiStream Market API
  slug: sentistream-dev-market-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Read news articles, search them and list every article of one story.
  name: SentiStream News API
  slug: sentistream-dev-news-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Read the Polymarket markets of a stock or coin and their snapshot history.
  name: SentiStream Polymarket API
  slug: sentistream-dev-polymarket-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Search social posts with the query language.
  name: SentiStream Social API
  slug: sentistream-dev-social-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Get a token that lets a browser connect to the real-time stream.
  name: SentiStream Stream API
  slug: sentistream-dev-stream-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Find a stock, ETF or coin and read its figures, mentions and insider signals; `platform=` picks one channel (reddit, x, bluesky, news, polymarket, youtube), and the default is all of them.
  name: SentiStream Tickers API
  slug: sentistream-dev-tickers-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Rank sectors, countries, themes, the entities with the most bot mentions and the most discussed penny stocks; `platform=` picks one channel (reddit, x, bluesky, news, polymarket, youtube), and the def
  name: SentiStream Trending API
  slug: sentistream-dev-trending-api
- baseURL: https://api.sentistream.dev/v1
  baseurl_source: declared
  description: Create, change and test the webhooks that push new data to your server.
  name: SentiStream Webhooks API
  slug: sentistream-dev-webhooks-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/sentistream-dev/agentic-access/sentistream-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentistream-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sentistream-dev/plans/sentistream-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentistream-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sentistream-dev/rules/sentistream-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sentistream-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sentistream-dev/json-ld/sentistream-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sentistream-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/sentistream-dev/vocabulary/sentistream-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sentistream-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sentistream-dev/data-model/sentistream-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sentistream-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/sentistream-dev/errors/sentistream-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sentistream-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sentistream-dev/conformance/sentistream-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentistream-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sentistream-dev/llms/sentistream-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentistream-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/sentistream-dev/hosts/sentistream-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentistream-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentistream-dev/vendors/sentistream-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentistream-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sentistream.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://sentistream.dev/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentistream.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sentistream.dev/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://sentistream.dev/stocks/news
- group: start
  title: ''
  type: Login
  url: https://sentistream.dev/login
- group: other
  title: ''
  type: Leadership
  url: https://sentistream.dev/stocks/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://sentistream.dev/changelog
- group: auth
  href: https://artifacts.apis.io/sentistream-dev/authentication/sentistream-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentistream-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sentistream-dev/security/sentistream-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentistream-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentistream.dev
- group: docs
  title: ''
  type: Documentation
  url: https://sentistream.dev/docs
created: '2026-12-10'
description: SentiStream provides a stock sentiment API that aggregates and scores sentiment from multiple social and news sources including Reddit, X (formerly Twitter), Bluesky, financial news outlets, Polymarket prediction markets, and YouTube finance videos. The service offers endpoints for raw sentiment scores per ticker, rankings of top discussed stocks and cryptocurrencies across platforms, and market mood indices such as fear‑greed and earnings sentiment. It is designed for fintech applications, AI agents, and quantitative research requiring real‑time market sentiment data.
image: https://sentistream.dev/og.png
json_schemas:
- name: InsiderTransactionsResponse
  property_count: 4
  slug: sentistream-dev-insider-transactions-response
- name: PennyStocksResponse
  property_count: 8
  slug: sentistream-dev-penny-stocks-response
- name: PolymarketMarketsResponse
  property_count: 5
  slug: sentistream-dev-polymarket-markets-response
- name: Stats
  property_count: 1
  slug: sentistream-dev-stats
- name: TickerInsidersResponse
  property_count: 6
  slug: sentistream-dev-ticker-insiders-response
- name: TickerStats
  property_count: 52
  slug: sentistream-dev-ticker-stats
jsonld:
- class_count: 62
  name: Sentistream Dev Context
  property_count: 206
  slug: sentistream-dev-context
layout: provider
modified: '2026-12-10'
name: SentiStream
nav: Providers
network: true
overview: 'SentiStream publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Analyze API, Collections and alerts API, and 10 more. Tagged areas include Company, Sentiment, Finance, and Data.


  The SentiStream catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SentiStream''s developer surface includes pricing, changelog, authentication, documentation, and 19 more developer resources.'
plans:
- name: SentiStream Plans Pricing
  plan_count: 4
  slug: sentistream-dev-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: SentiStream API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 8
  slug: sentistream-dev-rules
score:
  band: developing
  composite: 49.0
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
    base: 49.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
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
  name: SentiStream Authentication
  slug: sentistream-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SentiStream Domain Security
  slug: sentistream-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sentistream-dev
tags:
- Company
- Sentiment
- Finance
- Data
website: https://sentistream.dev
---
